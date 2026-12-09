# Documentation style: always apply

Apply the documentation style guide whenever you create, edit, rewrite, summarize, or review a Markdown content page. This holds however the request is phrased ("fix this paragraph", "add a section", "update the steps") and whether or not the user ran `/doc-write` or `/doc-review`.

Small edits are covered too. A one-sentence or one-heading change is where style drifts most often, so don't skip the steps below because the change looks trivial.

## What counts as content

* Content pages and reusable fragments, wherever they live (`src/`, `src/shared/`, `online-training/`, `journeys/`, `boot-camps/`, `master-classes/`, and similar content roots).
* Not content, so this rule doesn't apply: `README.md`, `CONTRIBUTING.md`, `CLAUDE.md`, files under `.claude/` and `.github/`, scripts, tooling folders such as `tools/` and `scripts/`, and `translated/` content, which is generated automatically from the English version (edit the English source instead). If you are unsure, treat the file as content.

## Before your first edit in the task

Read the style files from `.github/doc-styles/` that apply. Don't work from memory. Read each file once per conversation.

| When | Read |
|---|---|
| Always | `formatting.md`, `tone.md`, `word-lists.md`, `content.md` |
| Creating a page, adding a section, or rewriting more than a few sentences | also `structure.md`, `content.md`, `markdown.md` |
| Adding a heading, or changing a heading's level | also `markdown.md` (the **Anchors** section) |
| The page has numbered steps (procedure) | also `procedure-rules.md` |
| The page covers a multi-task, end-to-end flow (process) | also `process-rules.md` |
| Creating, renaming, or moving files or images, or touching `toc.yml` | also `working-with-files.md` |
| Diagrams or other visual assets | also `visual-assets.md` |
| Reviewing | all of the above |

## Source your facts

Before you present a draft, check each factual claim against a primary source, such as the product, the repository README, or the specification. Planning documents and summaries aren't primary sources.

1. Don't state a claim that no source confirms. Leave it out, or ask.
1. Don't quote figures, dates, or release stages until the owner confirms them.
1. Internal sources, such as Confluence pages, Jira tickets, and planning documents, aren't always public. Before you use information from an internal source, check whether it's cleared for public disclosure. When you can't confirm that it is, don't include it in the draft. Flag it in your reply and let the user decide.
1. When a claim is your inference, say so in your reply.
1. In your final reply, name the sources you checked, the claims you couldn't verify, and the information you flagged as possibly not public.

## After your edits

1. Check the changed text against the key rules in `CLAUDE.md`.
2. Check the anchors only on headings you added or whose level you changed, not on every heading in the file. Apply the [Anchors section](../../.github/doc-styles/markdown.md#anchors) for the rules, and add missing anchors by following the `fix-heading-anchors` skill.
3. If `vale` or `markdownlint` is available, run it on the changed files and fix what it reports.
4. Call the `docs-style-reviewer` agent (`subagent_type: "docs-style-reviewer"`) once your edits are done. Pass only the repository root and the edited file paths. Don't pass a summary of your changes or a claim that they comply. The agent fixes violations directly in the files. Relay its verdict, then resolve each open item or ask the user. A Stop hook enforces this step, so a session can't finish with unreviewed content pages.
5. In your final reply, name the style files you applied. If you skipped any that the table above requires, say so and why.
