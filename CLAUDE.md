# Claude Code guidance

This file provides guidance to Claude Code (claude.ai/code) when working in this repository.

This `CLAUDE.md` is shared across multiple documentation repositories in this workspace. Repo-specific details (content roots, frontmatter schema, build toolchain, and workflow names) can vary. When unsure, check the repo's source-of-truth configuration files (for example, `.github/`, `toc.yml`, and `config.yml`) and follow existing patterns in nearby content.

## Repository overview

These repositories are OutSystems documentation-first codebases. Most changes are Markdown content, images, and configuration for building, validating, and publishing documentation. Some repositories also include scripts and tooling that support those workflows.

## Repository structure

Look for the files and folders that define content roots, navigation, and validations. Common patterns include:

* `README.md`: project-specific instructions (if present)
* `toc.yml`: table of contents / navigation (if present)
* `config.yml` (or equivalent): build configuration such as input/output folders (if present)
* `src/` (or equivalent): Markdown source content (if present)
* `src/shared/` (or equivalent): reusable content fragments included into other docs (if present)
* `images/` subfolders: screenshots and diagrams referenced by pages (if present)
* `.github/workflows/`: CI validations and build steps
* `.github/doc-styles/` and `.github/copilot-instructions.md`: writing and formatting rules
* `styles/`: Vale linting styles (if present)
* `scripts/`: custom lint rules or helpers (if present)

## Frontmatter format

Many Markdown pages start with YAML frontmatter. The exact required fields and allowed values are enforced by CI and can vary by repository.

Treat the schema as authoritative (commonly `.github/workflows/frontmatter.json`, if present) and copy frontmatter from a similar page in the same repo/section.

When editing or creating pages:

* Copy frontmatter from a similar page.
* Don't invent enum values. Reuse values already used in the repo or listed in the schema.
* If the frontmatter contains a unique identifier (for example, `guid`), leave the new value empty when creating a new page and don't reuse an existing one.

## Style guide (source of truth)

Whenever you create, edit, rewrite, summarize, or review a content page, however the request is phrased and including small edits, follow the rules in the files below. `.claude/rules/doc-style-auto.md` says which files to read for which kind of change. Don't edit `translated/` content, which is generated from the English version.

* `.github/doc-styles/formatting.md`: Markdown conventions, emphasis, UI elements, placeholders, admonitions
* `.github/doc-styles/tone.md`: voice, language, capitalization, product names
* `.github/doc-styles/structure.md`: headings, paragraphs, lists, procedures, document types
* `.github/doc-styles/content.md`: grammar, clarity, and general content-quality rules
* `.github/doc-styles/markdown.md`: Markdown syntax mechanics (headings, heading anchors, emphasis, lists, tables, links, images)
* `.github/doc-styles/procedure-rules.md`: rules specific to procedure (task-based) topics
* `.github/doc-styles/process-rules.md`: rules specific to process (multi-task, end-to-end) topics
* `.github/doc-styles/word-lists.md`: approved product names and terminology
* `.github/doc-styles/working-with-files.md`: file and folder naming conventions, and table of contents placement
* `.github/doc-styles/visual-assets.md`: Mermaid diagram rules, color palette, visual audit workflow (only when working on diagrams or visual assets)

`.github/copilot-instructions.md` is the index of these files; treat it as authoritative if the two ever disagree, since new style files are added there first.

Key rules:

* Always add an introductory sentence between a heading and a list.
* Use `*` for bullet lists (not `-`), indent nested lists by 4 spaces
* Ordered lists: prefix every item with `1.`
* ATX-style headings (`#`), sentence case, no skipping levels
* Anchors: add `{#anchor}` to the headings that lack one when you generate or edit a draft. The [Anchors section](.github/doc-styles/markdown.md#anchors) and the `fix-heading-anchors` skill define the rules
* Bold for UI elements and property names; `inline code` for user-typed values
* Do not use italic for emphasis (bold only); underscore `_` is the configured emphasis marker
* Use "refer to" (not "see") for cross-references
* Add a link only when the reader needs the target and a sentence can't replace it; link a target once per section, and avoid links inside numbered steps
* American English, present tense, active voice, contractions allowed
* Avoid modal verbs (can, may, should, etc.) when possible
* Use second person ("you") to address the reader.
* Avoid filler politeness ("please", "sorry") and time-based words ("new", "now", "currently")
* Use serial comma in lists of three or more items
* File/folder names: lowercase, hyphens only (no spaces or underscores)
* Image names include a source suffix: `-ss` (Service Studio), `-odcs` (ODC Studio), `-pl` (ODC Portal), `-lt` (LifeTime), `-sc` (Service Center), `-usr` (Users), `-fg` (Forge)
* Placeholders:
    * Uppercase with underscore delimiters, wrapped in backticks only: `PLACEHOLDER_NAME`
    * For a single placeholder, use: "Replace `PLACEHOLDER_NAME` with ..."
    * For two or more placeholders, follow the command with a list introduced by "Replace the following:", listed in order of appearance
    * Inside code fences, formatting (bold/italic) cannot be applied
    * Don't use possessive adjectives (MY_, YOUR_) in placeholders
    * Don't use x or xx as placeholders unless it's a standard convention (e.g. HTTP status codes)
    * Explain each placeholder the first time you use it
* No hard line breaks mid-paragraph. Use soft-wrap at 80 columns instead.

### Punctuation

Do not use em dashes (`—`) or en dashes (`–`) in prose. Em dashes break reading rhythm, render inconsistently, fragment under localization, and read as an LLM stylistic tic. Replace per use case:

* Parenthetical aside: use commas if the aside belongs in the sentence; split into a new sentence if it deserves its own space; delete if it does not earn the space.
* Appositive defining a noun: use commas.
* End-of-sentence amplification: new sentence.
* List preamble: colon.
* Range or span: "to" or a hyphen.
* Compound modifier: hyphen.
* Definition: choose the appropriate form based on context (refer to the definition options below).

For definitions, choose one of the following forms instead of an em dash:

* **Section**: use when the definition is substantial and likely to be referenced directly from another document.
* **Definition list**: use when you have multiple terms to define and they are grouped together, introduced by a lead-in sentence. Ensure your Markdown renderer supports definition list syntax before using it.
* **Colon** (`**Term**: definition`): use when you have only one term to define, or when the definition is very short (one or two words).
* **Sentence**: use when the term is already embedded in surrounding prose, or when definitions are interspersed with other content. Integrate the definition naturally rather than breaking the flow.

Avoid parentheses for hedged content. If the parenthetical matters, integrate it into the sentence; if it does not, remove it. Keep parentheses only for functional uses: acronym expansions on first mention (for example, "Progressive Web App (PWA)"), and Markdown link syntax `[text](url)`.

If a sentence resists rewriting without an em dash or a parenthetical hedge, the sentence is too long. Split it.

Callouts use HTML divs with blank lines inside:

```html
<div class="warning" markdown="1">

Warning text here.

</div>
```

Use `class="info"` for informational callouts.

Product names: follow capitalization and naming in `.github/doc-styles/tone.md`.

## Drafting content

Before drafting any content (whether revising an existing section, writing a new document, or proposing alternative text), always check the relevant `.github/doc-styles/` files and project memories first. Draft options that already comply with the style guide rather than proposing content that requires style corrections after the fact.

Workflow for all content work:

1. Identify which style guide files are relevant (for example, `formatting.md`, `tone.md`, `content.md`)
2. Check project memories for related rules
3. Draft options that already comply with those rules
4. Then propose to the user

This applies uniformly to all content work (small edits, section rewrites, and complete new documents), so there's no ambiguity about when to check the rules. Style compliance is always the baseline, never an afterthought.

## Linting

### Vale (prose linting)

Configuration is typically in `.vale.ini` (if present). Run locally with:

```
vale src/path/to/file.md
```

### Markdownlint

Configuration is typically in `.markdownlint.json` (if present). Custom rules may live in `scripts/` (if present). Key settings:

* `ul-style`: asterisk
* `ul-indent`: 4 spaces
* `ol-prefix`: "one" (all items use `1.`)
* `emphasis-style`: underscore
* `no-inline-html`: disabled (inline HTML is allowed for div, br, table elements and nested strong/b/a/sup/code within td/th)
* `line-length`: disabled
* `no-duplicate-heading`: siblings only

Rules that cause CI failure may be listed in `markdownlint_fail.json` (if present).

## CI workflows

Validations run on PRs via `.github/workflows/`. Workflow names and checks vary by repository, but commonly include:

* `validations.yml`: shared docs validation (markdownlint, vale, etc.)
* `validate-frontmatter.yml`: frontmatter schema validation against `.github/workflows/frontmatter.json`
* `validate-toc.yml`: TOC structure validation
* `build.yml`: documentation build
* `visual-assets-validate.yml` / `visual-assets-pr.yml`: image/diagram validation

## Starting work

* Before starting work, run `git fetch origin` and create the branch from `origin/main` (or update local `main` with `git pull --ff-only` first). A stale base causes avoidable rebase conflicts and can hide changes that already landed.
* Never commit directly to `main`.

## Pull requests

* Pull request titles must include the Jira ticket ID(s) relevant to the change. Valid Jira tickets ids contain the prefix `RDTKF-` or `TK-`, followed by a number (e.g. RDTKF-1234, TK-5678).
* Source the ticket ID(s) from, in order of preference:
    1. The conversation, if the user referenced ticket ID(s) when asking for the work (for example, "implement TK-25291"). Prefer this source since it can surface more than one ticket.
    2. The current branch name, if it contains a valid ticket ID (`rdtkf-\d+` or `tk-\d+`). Branch names are often in lowercase. Use the uppercase form in the pull request tiltle (i.e. `rdtkf-1234` becomes `RDTKF-1234` in the pull request title).
* A change can address more than one ticket. Include all relevant ticket IDs in the title, not just first one found.
* If no Jira ticket ID can be found from either source, ask the user for one before opening the PR.
* Format: Jira ticket ID(s) first, space-separated, followed by a space and the plain-text short summary of the pull request. No colon, brackets, or other punctuation around the ticket ID, since automations that parse the title can break on non-ASCII characters or unexpected punctuation.
    * Single ticket: `RDTKF-25291 Fix heading hierarchy in MABS versions page`
    * Multiple tickets: `RDTKF-25291 TK-1234 Fix heading hierarchy in MABS versions page`
* When you create a pull request, assign it to the current user (the GitHub account `gh` is authenticated as, for example `gh pr create --assignee "@me"`). If the pull request already exists, don't edit its assignees.

## Editor settings

* Indent with 4 spaces (configured in `.editorconfig`)
* UTF-8 encoding
* Insert final newline
* Soft-wrap at 80 columns (no hard line breaks in paragraphs)

## Shared files

This file (`SHARED-CLAUDE.md` in `tk-cicd`) and all skills (Claude Code slash
commands) are authored and maintained in the `tk-cicd` repository. This file is
synced out to other documentation repositories as their `CLAUDE.md`. Always
edit it in `tk-cicd` under the name `SHARED-CLAUDE.md`. If unsure where to make
the edit, ask the user.
