#!/usr/bin/env node
// Stop hook: blocks the session from finishing while edited documentation pages
// haven't been reviewed by the independent "docs-style-reviewer" subagent.
//
// How it decides, from the session transcript:
//   1. Collect successful Edit/Write/MultiEdit calls on .md files.
//   2. Collect successful docs-style-reviewer calls and the prompt of each.
//   3. A content page is "reviewed" only if a later reviewer call named it in
//      its prompt (by repo-relative or absolute path). Reviewing one page
//      doesn't clear the others.
// Only files inside a git repo that has .github/doc-styles/ count, and
// non-content files (README, CLAUDE.md, .claude/, .github/, scripts/, tools/,
// translated/) are ignored, matching .claude/rules/doc-style-auto.md. So are
// tk-cicd's own sources (SHARED-CLAUDE.md, ai-skills/, content-templates/),
// since tk-cicd ships this hook and also has .github/doc-styles/.
//
// Safety valves so it can never trap a session:
//   * after MAX_BLOCKS blocks in a row without a review in between, it lets go;
//   * after MAX_REVIEWS reviews in one session, it stops enforcing.
// Any error inside the hook fails open (exit 0).

const crypto = require('crypto');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');

const REVIEWER = 'docs-style-reviewer';
const EDIT_TOOLS = new Set(['Edit', 'Write', 'MultiEdit']);
const AGENT_TOOLS = new Set(['Agent', 'Task']);
const MAX_BLOCKS = 3;
const MAX_REVIEWS = 6;
const EXCLUDED = [
  /(^|\/)(README|CONTRIBUTING|CLAUDE)\.md$/i,
  /(^|\/)\.claude\//,
  /(^|\/)\.github\//,
  /(^|\/)(scripts|tools)\//,
  /(^|\/)translated\//,
  /(^|\/)node_modules\//,
  // tk-cicd sources, matched from the repo root only. No dependent repo has
  // these paths.
  /^SHARED-CLAUDE\.md$/i,
  /^ai-skills\//,
  /^content-templates\//,
];

function main() {
  const input = JSON.parse(fs.readFileSync(0, 'utf8') || '{}');
  const transcript = input.transcript_path;
  if (!transcript || !fs.existsSync(transcript)) return;

  const edits = new Map(); // normalized path -> index of last successful edit
  const pending = new Map(); // tool_use id -> {kind, idx, file | text}
  const reviews = []; // {idx, text}: successful reviewer calls, prompt normalized
  let lastReview = -1;
  let reviewCount = 0;

  const lines = fs.readFileSync(transcript, 'utf8').split('\n');
  lines.forEach((line, idx) => {
    if (!line) return;
    let entry;
    try { entry = JSON.parse(line); } catch { return; }
    if (entry.isSidechain) return;
    const content = entry.message && entry.message.content;
    if (!Array.isArray(content)) return;
    for (const block of content) {
      if (block.type === 'tool_use') {
        const inp = block.input || {};
        if (EDIT_TOOLS.has(block.name) && typeof inp.file_path === 'string' && /\.md$/i.test(inp.file_path)) {
          pending.set(block.id, { kind: 'edit', idx, file: path.resolve(inp.file_path) });
        } else if (AGENT_TOOLS.has(block.name) && inp.subagent_type === REVIEWER) {
          pending.set(block.id, { kind: 'review', idx, text: normalize(String(inp.prompt || '')) });
        }
      } else if (block.type === 'tool_result' && pending.has(block.tool_use_id)) {
        const p = pending.get(block.tool_use_id);
        pending.delete(block.tool_use_id);
        if (block.is_error) continue;
        if (p.kind === 'edit') edits.set(p.file, p.idx);
        else {
          reviews.push({ idx: p.idx, text: p.text });
          lastReview = Math.max(lastReview, p.idx);
          reviewCount++;
        }
      }
    }
  });

  // Unreviewed content pages, grouped by repo root.
  const rootCache = new Map();
  const byRoot = new Map();
  for (const [file, idx] of edits) {
    if (!fs.existsSync(file)) continue;
    const dir = path.dirname(file);
    if (!rootCache.has(dir)) rootCache.set(dir, repoRoot(dir));
    const root = rootCache.get(dir);
    if (!root || !fs.existsSync(path.join(root, '.github', 'doc-styles'))) continue;
    const rel = path.relative(root, file).split(path.sep).join('/');
    if (rel.startsWith('..') || EXCLUDED.some((re) => re.test(rel))) continue;
    if (reviews.some((r) => r.idx > idx && namesFile(r.text, rel, file))) continue;
    if (!byRoot.has(root)) byRoot.set(root, []);
    byRoot.get(root).push(rel);
  }
  if (byRoot.size === 0) return;

  if (reviewCount >= MAX_REVIEWS) {
    return out({ systemMessage: `doc-style gate: ${reviewCount} reviews already ran this session, not enforcing further.` });
  }

  // Block counter, reset whenever a review happened since the last block.
  // Keyed by session, or by transcript path if the session id is missing, so
  // concurrent sessions never share a counter.
  const sessionKey = input.session_id
    ? String(input.session_id).replace(/[^A-Za-z0-9_-]/g, '')
    : crypto.createHash('sha1').update(transcript).digest('hex').slice(0, 16);
  const stateFile = path.join(os.tmpdir(), `claude-doc-style-gate-${sessionKey}.json`);
  let state = { reviewIdx: -1, blocks: 0 };
  try { state = JSON.parse(fs.readFileSync(stateFile, 'utf8')); } catch { /* first run */ }
  if (state.reviewIdx !== lastReview) state = { reviewIdx: lastReview, blocks: 0 };
  if (state.blocks >= MAX_BLOCKS) {
    return out({ systemMessage: 'doc-style gate: the independent style review was skipped after repeated reminders. Run it manually before committing.' });
  }
  state.blocks++;
  try { fs.writeFileSync(stateFile, JSON.stringify(state)); } catch { /* ignore */ }

  const listing = [...byRoot].map(([root, files]) =>
    `Repository root: ${root}\n` + files.map((f) => `  * ${f}`).join('\n')).join('\n');
  out({
    decision: 'block',
    reason:
      'Documentation pages were edited in this session and have not been reviewed by the independent style reviewer.\n' +
      `Before finishing, call the Agent tool with subagent_type "${REVIEWER}". In its prompt give ONLY the repository root and the file paths below. ` +
      'Do not summarize what you changed or why, and do not state that the edits comply: the reviewer must judge from the diff alone.\n' +
      'The reviewer fixes violations directly in the files. When it returns, relay its verdict and applied fixes to the user, and handle each open item: resolve it, or ask the user. ' +
      'Don\'t re-edit the reviewer\'s fixes to match your own preference. Re-read a file before editing it again, since the reviewer changed it.\n\n' + listing,
  });
}

function repoRoot(dir) {
  try {
    return path.resolve(execFileSync('git', ['-C', dir, 'rev-parse', '--show-toplevel'],
      { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim());
  } catch { return null; }
}

// Forward slashes and lowercase, so Windows and POSIX spellings of a path
// compare equal.
function normalize(s) { return s.replace(/\\/g, '/').toLowerCase(); }

// True if the reviewer prompt names the file by absolute path, or by
// repo-relative path as a whole token (so "a.md" doesn't match "src/a.md").
function namesFile(text, rel, abs) {
  if (text.includes(normalize(abs))) return true;
  const escaped = normalize(rel).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  return new RegExp(`(^|[^a-z0-9._/-])${escaped}($|[^a-z0-9._/-])`).test(text);
}

function out(obj) { process.stdout.write(JSON.stringify(obj)); }

try { main(); } catch { /* fail open */ }
