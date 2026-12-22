---
name: knowledge-needs-classification
description: >
  Use this skill whenever a user wants to propose knowledge needs for an
  existing piece of content — an article or documentation page — given by
  the path to a local markdown file, and map that content against the
  team's knowledge-needs.yaml register. Trigger when the user asks what
  knowledge needs a document covers, wants Claude to tag or index an
  article against the knowledge need register, provides a path to a
  markdown file and asks "what knowledge needs does this cover" or
  "propose knowledge needs for this page", or wants to add coverage
  entries derived from reading actual content rather than a submitted list
  of questions. For validating a list or table of questions the user
  already wrote, use the knowledge-need-validator skill instead — this
  skill's job starts from a file, not a list.
allowed-tools: Bash(gh api repos/OutSystems/tk-cicd/contents/knowledge-needs.yaml:*),Bash(gh repo view:*),Bash(git branch --show-current:*),Bash(gh api repos/OutSystems/tk-cicd --jq '.default_branch':*),Bash(gh api repos/OutSystems/tk-cicd/git/ref/heads/:*),Bash(gh api repos/OutSystems/tk-cicd/git/matching-refs/heads/add-knowledge-needs:*),Bash(gh api repos/OutSystems/tk-cicd/commits/add-knowledge-needs:*),Bash(gh pr list --repo OutSystems/tk-cicd --head add-knowledge-needs:*),Bash(diff:*),Bash(python3 .github/skills/knowledge-needs-classification/scripts/validate_register.py:*),Bash(python .github/skills/knowledge-needs-classification/scripts/validate_register.py:*),Bash(python3 .sync-tk-cicd/ai-skills/knowledge-needs-classification/scripts/validate_register.py:*),Bash(python3 .sync-tk-cicd/ai-skills/knowledge-needs-classification/scripts/search_register.py:*)
---

# Knowledge needs content classification

## Purpose

Read an existing piece of content, identify the knowledge needs (coverage
questions) it actually answers, check them against the team's
`knowledge-needs.yaml` register, and — once the user approves — add any
genuinely new ones to the register at a sensible placement.

**Input:** the path to a local markdown file — e.g. `src/some-section/some-
article.md` — pointing to an actual markdown source file on disk. A `.yaml`
content asset (some repos keep training assets as YAML) is also accepted:
wherever this skill says "frontmatter", a `.yaml` asset's top-level keys
play that role (its identifier key and `topic` are top-level keys), and
there is no `---` block to look for.

This skill does not accept a submitted list of questions to validate — for
that, use the `knowledge-need-validator` skill instead. This skill always
starts by reading real content.

## Locating the bundled scripts (`<skill-dir>`)

The helper scripts (`search_register.py`, `validate_register.py`) live in
`<skill-dir>/scripts/`. **Where `<skill-dir>` is depends on the repo, and the
folder `SKILL.md` was loaded from often does not contain `scripts/`**, so
never assume it. Resolve it once, before the first script call, and reuse
the result:

```bash
SKILL_DIR=$(for d in \
  .sync-tk-cicd/ai-skills/knowledge-needs-classification \
  .github/skills/knowledge-needs-classification \
  ai-skills/knowledge-needs-classification; do
  [ -f "$d/scripts/validate_register.py" ] && echo "$d" && break
done)
```

Then run `python3 "$SKILL_DIR/scripts/validate_register.py" <path>` (use
`python` if `python3` isn't available). Don't try one location and search
for the script after it fails.

## Not yet implemented (by explicit request)

One piece of the original design is deliberately **out of scope for this
version** — don't attempt it, and say so plainly if the user asks:

* **Above/below hierarchy check.** Checking sibling markdown files in parent
  or child folders (by file path, delimited by `/`) for knowledge needs
  already assigned there, to avoid re-proposing something a parent or child
  page already covers.

If asked to do this, explain it's planned but not built yet, rather than
attempting a partial or improvised version.

This skill does update the input file's own frontmatter, but only the
`topic` field, and only at the very end — see Step 9.

**The documentation style guides don't apply here.** The skill never
writes or rewrites the content itself: it only sets the `topic` list and
adds register entries, whose wording rules are in Step 7. Don't load the
repository's style guides (for example the files under `doc-styles/`) for
these edits, even when the repository's instructions say to apply them
whenever a content file is edited.

## Step 1 — Read the content

1. Read the markdown (or `.yaml`) file at the given path directly from disk.
   A `.yaml` asset is a recorded demo whose narration lives in a separate
   JSON transcript; the YAML itself mostly holds metadata and a list of
   steps. Find the transcript(s), read them, and use them as the primary
   source for what the content covers:
   * a `subtitles` field (older assets) → the JSON file it references;
   * otherwise (recorder-version 4 assets have no such field), each `steps`
     entry with `action: sikulix` and a `source` (for example
     `./demo.sikuli`) → the JSON file next to it named after the source plus
     `.json` (`./demo.sikuli.json`).

   Both kinds of JSON hold a `captions` list; use the `text` of its entries
   and ignore the other keys (such as `software`). If neither gives a file,
   classify from the YAML alone and say so when presenting the result.
   These JSON files, and every other file you read for context, are for
   observation only: never modify or delete them. The only files this skill
   writes are the input file's `topic` field and the register.
1. If the path doesn't exist or can't be read, stop and ask the user to
   provide the correct path — don't guess at a different path or proceed
   without the content.
1. Determine the applicable identifier key: `kp-guid` if the current
   repository name starts with `training`, otherwise `guid`. Get the
   repository name from the **remote** repository, not the local folder
   name — a worktree's folder often doesn't match the repo name. Prefer
   `gh repo view --json name --jq '.name'` when the `gh` tool is available;
   otherwise fall back to `git remote get-url origin` and take the last
   path segment, stripped of a trailing `.git`. If the file's frontmatter
   does not contain that identifier field, stop — files without an
   identifier don't need knowledge needs classification and are excluded
   from this skill.
1. Read the whole piece before drafting anything — don't propose knowledge
   needs section-by-section without having seen the full document first,
   since later sections can change how earlier ones should be scoped.
1. Note whether a `topic` field already exists in the file's frontmatter,
   and if so, its current values — this is used as a prior in Step 9.

## Step 2 — Fetch the register

**Source of truth:** `knowledge-needs.yaml` at the root of the current
repository.

**Register schema:** a nested taxonomy — category → topic → subtopic, each
with `name` and `id`, and an optional `description`:

```yaml
knowledge-needs:
- name: <category name>
  guid: <uuid>
  topics:
  - name: <topic name>
    id: <slug>
    description: <optional>
    subtopics:
    - name: <subtopic name>
      id: <slug>
      description: <optional>
```

**Don't read or parse the whole register to look things up.** It's tens of
thousands of lines. Search it with the bundled helper, with the
`<skill-dir>` resolved in "Locating the bundled scripts":
`python3 <skill-dir>/scripts/search_register.py [--file <path>] <keyword> [<keyword> ...]`
prints one line per matching entry — `id | category > topic > subtopic |
description` — where every keyword must appear in the id, path or
description (`--id <id>` matches one entry exactly; use `python` if
`python3` isn't available). Try a few distinct keywords from the content
rather than one broad one. If you do write your own code against the file,
note that a topic may have no `subtopics` key, or a null one, and that only
subtopics (or topics without any) carry ids. When editing the register,
change one entry at a time, anchoring on its `id:` line — entries that look
related are often far apart in the file, so an edit spanning two of them
fails to match.

**The nesting is exactly 3 levels — category > topic > subtopic — and a
subtopic is always a leaf.** A subtopic entry must never have a `subtopics`
key of its own; if a subtopic needs finer breakdown, either add more
subtopics as siblings under the same topic, or promote it to a topic in its
own right (with its own `subtopics`) — never nest a fourth level under an
existing subtopic. `validate-metadata.yml`'s schema check rejects a subtopic
that has its own `subtopics`, so this isn't just a style preference.

**How to fetch it:**

1. Read `knowledge-needs.yaml` from the root of the current repository.
1. If the file doesn't exist at the repo root, stop and tell the user the
   register couldn't be found, and ask whether to proceed without the
   register check or point to a different location for it. **Never silently
   skip this** — proceed only if the user says to.
1. Parse the file content as YAML and flatten every topic and subtopic into
   one comparable register entry each: identifier (subtopic `id`, or topic
   `id` if no subtopic), comparable text (`description` if present,
   otherwise `name`), and path (category → topic → subtopic) for display.

## Step 3 — Verify the local register is in sync with tk-cicd

The local copy read in Step 2 is a synced duplicate, not the source of
truth — before using it for matching, confirm it hasn't drifted from the
canonical copy.

**Unattended runs with a pre-synced canonical copy.** If
`.sync-tk-cicd/knowledge-needs.yaml` exists, an automated run has already
checked out `tk-cicd` and copied its register over the local one before this
skill started, and the session has no credentials to reach `tk-cicd`
itself. Don't call `gh api` and don't ask the user: run
`diff <local-path> .sync-tk-cicd/knowledge-needs.yaml`. No output means the
local copy is the canonical one; use it and go to Step 4. If they differ,
keep the local copy (the run may have edited it) and go to Step 4. In both
cases, treat `tk-cicd` as unreachable for the rest of this skill: the
approved additions go into the local file, and the harness opens the pull
request. Otherwise, follow the steps below.

1. Try fetching `knowledge-needs.yaml` from the `OutSystems/tk-cicd` GitHub
   repository into a scratch file (e.g. in the session's scratchpad
   directory), by running:
   `gh api repos/OutSystems/tk-cicd/contents/knowledge-needs.yaml --jq '.content' | base64 -d > <scratch-path>/tk-cicd-knowledge-needs.yaml`
   (use exactly this command shape — it's the one pre-approved in this
   skill's `allowed-tools`, so it runs without a permission prompt).
1. **If the command fails** (`OutSystems/tk-cicd` isn't reachable —
   missing credentials, no cross-repo access, network issue, etc.): tell
   the user plainly that `tk-cicd` couldn't be reached and the local copy
   will be used instead, then ask, via `AskUserQuestion`, whether to
   proceed on that basis. If the user declines, stop here. If they
   proceed, note for Step 8 that `tk-cicd` was unreachable this run, and
   continue to Step 4 with the local copy as loaded.
1. **If it succeeds**, compare it against the local copy read in Step 2
   with `diff <local-path> <scratch-path>/tk-cicd-knowledge-needs.yaml`.
   * **No output** → they match; proceed with the local copy already
     loaded.
   * **They differ** → stop and ask the user, via `AskUserQuestion`, how to
     proceed:
     * **Sync tk-cicd to local** — overwrite the local copy with the
       canonical `tk-cicd` content, then use that synced version for the
       rest of this skill.
     * **Use local version** — keep working with the local copy as-is,
       even though it differs from `tk-cicd`.
1. Never silently proceed past an unreachable `tk-cicd` or a local/`tk-cicd`
   mismatch without asking first.

## Step 4 — Chunk the content into meaningful sections

Break the document into chunks worth mapping to a knowledge need — a
**meaningful chunk** is a section of at least ~4–5 lines or ~500 characters
that is actually about something (not navigation, boilerplate, or a related-
links list).

**Ignore incidental mentions.** If a chunk references something in passing —
e.g. it mentions "Server Actions" once while explaining a different core
subject — that mention does not get its own knowledge need. Only chunks
where a concept, task, or setting is the _actual subject_ of that section
count as candidates.

## Step 5 — Match each chunk against the register first

For every meaningful chunk, check whether an existing register entry already
covers it (same comparison logic as knowledge-need-validator: same user
intent + accomplishment + condition, or a strict subset, counts as a match).

* **Existing entry fits** → reuse it. Don't propose a new knowledge need for
  that chunk — record it as `REUSE` with the matched entry's path and id.
  **Always show the matched entry's existing `description`** in the
  proposal table so the user can judge the match. If the matched entry has
  no `description` (most existing entries don't), say so explicitly — e.g.
  "(no description on file)" — rather than leaving that cell blank or
  omitting it, since a blank cell looks like a missing value rather than a
  deliberate absence.
* **No suitable existing entry** → draft a new knowledge need for that chunk:
  a compact **name** (target 3 words, hard cap 25 characters — extend past 3
  words only when needed to stay unambiguous) and a **description** (the
  full long-form knowledge need, in `[Wants to] + [accomplish what] +
  [condition]` form) that a second reader can rely on for scope. Every new
  knowledge need must have a description — never leave it out.

  **Name the subject, never the learning level.** The coverage type
  (remember, understand, apply, evaluate, unblock) is a property of each
  page and is set separately by the `coverage-type-classification` skill, so
  a name must not contain a coverage-type word: no `Understand …`,
  `Remember …`, `Apply …`, `Evaluate …`, `Unblock …`, `Troubleshoot …`,
  `Learn …`, `Look up …` or `Know …`. A need named "Understand agent skills"
  can't honestly be tagged by a page that teaches how to apply, evaluate or
  troubleshoot skills, so it locks the need to one coverage type. Write
  "Agent skills", not "Understand agent skills". A verb that names the task
  itself (`Configure …`, `Create …`, `Import …`) is fine.

  The rule covers the whole entry, not only the `name`. The `id` is derived
  from the name, so `agent-skills`, not `understand-agent-skills`. In the
  description, don't make a coverage-type word the verb: write "Wants to know
  what an agent skill is…", not "Wants to understand what an agent skill
  is…", and "knowing which fields carry over", not "understanding which
  fields carry over". A word that names the subject is fine ("agent
  evaluations", "guardrail behavior"). When you rename an entry that
  already exists in the register, change only the `name` and keep the `id`,
  because pages on other branches may already tag it. Rename the `id` only
  for an entry you are adding in the same change.

  **Troubleshooting is a coverage type, not a need of its own.** When a
  chunk only explains how to recover from, work around or diagnose problems
  with something the register already covers, `REUSE` that entry (or the
  entry for that subject's errors) and let the page carry `unblock`. Don't
  draft a "Recover from …" or "Troubleshoot …" need beside it. Draft a
  separate need only when the failure itself is what readers look up: a
  specific error message or code, or a symptom with its own fix.
* Run every new candidate through every rule of the `knowledge-need-validator`
  skill before including it — don't propose a candidate that would itself
  fail validation. Read that skill's `SKILL.md` for the current rules rather
  than relying on a list copied here, because the rules change. These habits
  avoid the failures that come up most often:
    * **No hard-coded volatile detail.** Name the category, not today's
    values: don't list product or tool names, form fields, component parts,
    supported sources or hosts, workflow names, limits, durations or
    figures. Write "any optional metadata", not "optional labels, license,
    compatibility, and metadata"; write "types of external sources", not
    "Azure AI Search, Amazon Kendra, or a custom data source". Those
    specifics belong in the content, where they can be kept current.
    * **Single content unit.** One task or one question per entry. If the
    description joins two tasks with "and" (import and export, verify and
    recover, a limit and how to handle it), write two entries.
    * **Register overlap.** Before drafting, run `search_register.py` with two
    or three keywords from the chunk against the existing entries, and
    compare your candidates with each other: two candidates from this run
    that ask the same thing are one entry.

## Step 6 — Cap the total by article length

Regardless of how many meaningful chunks or new candidates step 4–5
produced, cap the **total number of knowledge needs proposed for this piece
of content** (reuse + new combined):

* **Longer articles** (roughly 500+ words of body content, excluding nav,
  headers, and boilerplate): **at most 3**.
* **Shorter articles** (under ~500 words): **at most 1–2**.
* This is a hard ceiling, not a target. If more candidates survive step 5
  than the cap allows, consolidate related ones into a single broader (but
  still single-content-unit) knowledge need where possible, and otherwise
  keep the highest-value candidates — the ones most central to what the
  article is actually about — dropping peripheral ones. Say briefly what was
  dropped or merged so the user can override it.

## Step 7 — Decide placement for new entries

For every `NEW` candidate (not `REUSE`):

1. Check whether an existing category and topic already fit conceptually —
   reuse them. Only propose a brand-new category if nothing in the existing
   taxonomy (the categories, topics, and subtopics already in
   `knowledge-needs.yaml`) reasonably covers it.
1. If an existing topic fits but the specific question isn't covered yet, add
   it as a new subtopic under that topic — as a sibling of the topic's other
   subtopics, never nested under one of them. A subtopic is always a leaf
   (Step 2); if the closest conceptual fit is an existing _subtopic_ rather
   than a topic, that subtopic needs to become a topic of its own (moved up a
   level, with the new entry added as one of its subtopics) — don't nest the
   new entry under it as-is.
1. Generate the `id`: lowercase, hyphen-separated, derived from the name,
   unique across the entire flattened register — check for collisions before
   finalizing.
1. Preserve the file's existing formatting conventions (2-space indents, key
   order: `name`, `id`, `description`, `subtopics`).
1. Quote `name` and `description` values safely instead of always writing
   them as a plain (unquoted) YAML scalar. Use a plain scalar only when the
   value contains none of: a colon followed by whitespace (`:`), a
   leading/trailing quote or YAML indicator character (`"`, `'`, `-`, `#`,
   `&`, `*`, `!`, `|`, `>`, `%`, `@`, `` ` ``, `[`, `]`, `{`, `}`, `,`), or
   trailing whitespace. If any of these appear anywhere in the value, wrap
   the whole value in single quotes and double any literal single quotes
   inside it (`it's` → `it''s`). This matters most for descriptions that
   quote a literal error message or UI text containing a colon (for example
   `Parameter name: key`). An unquoted `:` inside a plain scalar is
   invalid YAML and breaks every tool that later parses the file, including
   the `metadata-refresh.yml` sync workflow's PR-body generation.

## Step 8 — Review gate: Add / Edit / Scrap and redo

Present the full proposed set (reuse + new) as one table:

```
## Proposed knowledge needs for [content title/file path]

| # | Status | Name | Description | Placement / matched entry |
|---|--------|------|--------------|-----------------------------|
| 1 | NEW   | Configure LLM judge | How do I configure an LLM as a judge...? | [Category] > [Topic] (new subtopic) |
| 2 | REUSE | Reset password      | *(existing entry's own description, or "no description on file" if it has none)* | [Category] > [Topic] > [Subtopic] (id: reset-password) |
```

Then call the `AskUserQuestion` tool with one question ("What should happen
with this proposed set?") offering exactly these three options, in this
order, so the user picks one instead of typing a reply:

* **Add** — add all NEW items to the register at the placements shown; REUSE
  items are left as-is (not added again)
* **Edit** — tell Claude which item #(s) to change (name, description, or
  placement)
* **Scrap and redo** — discard this proposal; Claude will re-read the
  content and produce a different set

Never write to the register before the user responds through this gate. If
the user answers with free text instead of picking one of the tool's
options (e.g. "Other" with their own wording), interpret it the same way as
the matching option above.

**Handling each response:**

* **Add** — finalize: if Step 3 already found `OutSystems/tk-cicd`
  unreachable this run (or a pre-synced `.sync-tk-cicd/` copy was used),
  skip straight to the unreachable handling below.
  Otherwise, fetch the current `knowledge-needs.yaml` from the
  `OutSystems/tk-cicd` GitHub repository — the canonical source — using the
  same `gh api repos/OutSystems/tk-cicd/contents/knowledge-needs.yaml`
  command as Step 3.
  Whichever copy you insert into below, validate it immediately after
  inserting and before saving, committing, or pushing it, by running the
  bundled validator against that file:
  `python3 <skill-dir>/scripts/validate_register.py <path>`
  (`<skill-dir>` is resolved in "Locating the bundled scripts" above). It checks that the file parses as YAML **and** that the
  register structure is valid — exactly 3 levels with subtopics as leaves,
  unique `id`s, required `name`s — and prints every problem it finds.
  **If it fails, fix the file yourself and re-run it; repeat until it exits
  0.** Don't ask the user and don't skip it. Typical causes:
    * _Does not parse_ — a `name` or `description` that needed the quoting
    rule from Step 7. Quote it and re-validate.
    * _Subtopic has its own `subtopics`_ — the new entries were nested under an
    existing subtopic. Re-apply Step 7.2: add them as siblings under the same
    topic, or promote that subtopic to a topic of its own (move it up a
    level and put the new entries under it).
    * _Duplicate or missing `id`_ — regenerate the `id` per Step 7.3.

  Fix by editing only the entries you added — never restructure or delete
  existing entries to make the validator pass beyond the promotion in Step
  7.2. If the file still fails after a few honest attempts, stop: don't save,
  commit, or push it, show the user the validator output and the proposed
  placement, and ask how to proceed. Never save, commit, or push a
  `knowledge-needs.yaml` that fails this validator.
    * **`tk-cicd` unreachable** — insert each approved `NEW` item at its
    placement directly into the **local** `knowledge-needs.yaml` (the file
    read in Step 2, at the repo root) instead, and save it. Tell the user
    plainly that `tk-cicd` couldn't be reached, so no pull request was
    opened there — the local copy now holds the approved additions
    instead. Skip the "open a pull request?" question below and go
    straight to Step 9.
    * **`tk-cicd` reachable** — never write to the local duplicate in the
    current repo; it's a synced copy, not the source of truth. Insert each
    `NEW` item at its approved placement into the `tk-cicd` copy, then ask,
    via `AskUserQuestion`, whether to open a pull request in
    `OutSystems/tk-cicd` with this change:
        * **Yes** — the branch name is
      `add-knowledge-needs/<current-repo-name>/<current-repo-branch-name>`. Get
      `<current-repo-name>` from the **remote** repository, not the local
      folder name — a worktree's folder often doesn't match the repo name —
      by running `gh repo view --json name --jq '.name'`. Get
      `<current-repo-branch-name>` from the current git branch (e.g.
      `git branch --show-current`). Example:
      `add-knowledge-needs/success-docs/tk-12345-add-section`.
      1. Get the default branch of `OutSystems/tk-cicd`:
         `gh api repos/OutSystems/tk-cicd --jq '.default_branch'` — don't
         assume it's `main`.
      1. Check whether the branch already exists:
         `gh api repos/OutSystems/tk-cicd/git/matching-refs/heads/<branch-name> --jq '.[].ref'`.
         Also check for an existing PR on it:
         `gh pr list --repo OutSystems/tk-cicd --head <branch-name> --state all --json number,title,state,url`.
      1. **Doesn't exist** → get the default branch's tip commit SHA
         (`gh api repos/OutSystems/tk-cicd/git/ref/heads/<default-branch> --jq '.object.sha'`),
         create the branch from it
         (`gh api repos/OutSystems/tk-cicd/git/refs -f ref="refs/heads/<branch-name>" -f sha="<sha>"`),
         commit the updated `knowledge-needs.yaml` to it, push, and open a PR
         with `gh pr create` describing what was added and why.
      1. **Already exists** → show the user the branch's latest commit
         (`gh api repos/OutSystems/tk-cicd/commits/<branch-name> --jq '{sha: .sha, message: .commit.message, author: .commit.author.name, date: .commit.author.date}'`)
         and any existing PR found above, then stop and ask, via
         `AskUserQuestion`, how to proceed:
         * **Override changes** — reset the branch to the default branch's
           tip and reapply only this change (force-push), discarding
           whatever was on it before.
         * **Combine changes** — check out the existing branch as-is, apply
           this change on top of what's already there, and push, keeping
           any prior work on the branch.
        * **No** — present the updated file content to the user as a deliverable
      instead, and state plainly that no PR was opened.
* **Edit** — apply only the specified change(s), then re-display the updated
  table for another Add / Edit / Scrap-and-redo round. Loop until the user
  Adds.
* **Scrap and redo** — discard the whole proposal. If the user gave a reason,
  apply it. If not, ask one brief question about what to change (different
  chunking, different scope, a different reading of the content) before
  re-reading and producing a genuinely different set — don't just resend the
  same list.

## Step 9 — Update the input file's frontmatter

Once Add has fully completed (regardless of whether a PR was opened or
declined), update the input file's own frontmatter (for a `.yaml` asset,
its top-level `topic` key). This is separate from, and happens after,
everything above.

1. Check the frontmatter of the file read in Step 1 for a `topic` field.
   This is the prior for the hysteresis in step 3 below — its existing
   value if present, or an empty set if the field is missing. A missing
   field means there's no prior to keep, not a reason to skip the update:
   this skill is frequently run specifically to populate `topic` on files
   that don't have it yet, so it must be able to create the field, not
   just edit an existing one.
1. Compute this run's raw topic id set: the `id` of every knowledge need
   identified for this file — REUSE and NEW combined. Use each entry's own
   identifier, same as the flattening in Step 2: a subtopic's `id` when
   the knowledge need is a subtopic-level entry, or the topic's `id` only
   when it has no subtopics.
1. Apply hysteresis against the prior before finalizing the list — the
   same asymmetric keep-vs-add logic the `coverage-type-classification`
   skill uses for its `coverage-type` field, so a borderline run doesn't
   flip the field back and forth:
   * **Keep** every prior id unless this run found positive evidence the
     content no longer covers it (for example, the section that justified
     it was removed or rewritten). Don't drop a prior id just because this
     run's chunking didn't happen to revisit it. (Vacuous when the field
     was missing — there's nothing to keep.)
   * **Drop** a prior id that doesn't exist in the register (Step 2's
     flattened list). A prior id this run re-identified as a `NEW` entry
     that passed validation and was added to the register is kept, since
     it now exists there. A dropped id was renamed,
     merged or removed there, so it can't be covered and would stay in the
     file as a value matching no register entry. When it was replaced by an
     id this run matched, the replacement takes its place; mention each
     dropped id in the Step 9 summary so the change is visible.
   * **Add** an id not already in the prior only when this run backs it
     with a solid `REUSE` match or a `NEW` candidate that passed full
     validation (Step 5) — the same bar Step 5 already applies, so no
     extra threshold is needed here.
   * Deduplicate the resulting set and sort it alphabetically.
1. Compare the resulting list to the prior as sets, ignoring order.
   * **Equivalent** → the frontmatter is already correct — either it
     already held exactly this set, or the field was missing and this run
     found nothing to add. Skip the write (don't create an empty `topic`
     field) and tell the user no update was needed.
   * **Different** → write the resulting list to the `topic` field in the
     file read in Step 1, creating the field if it didn't already exist,
     at the same local path, preserving the rest of the frontmatter and
     content unchanged.

The `topic` field must always be written as a YAML list, one item per line,
even when it holds a single value:

```yaml
topic:
  - reset-password
```

Never write `topic` as a single line with comma-separated values (for
example `topic: reset-password, configure-llm-judge`).

## Tone guidance

* Don't over-tag. A short, focused article legitimately may only need one
  knowledge need — resist the urge to invent more just to fill the cap.
* Always show why a chunk was matched to an existing entry or judged new,
  not just the verdict.
