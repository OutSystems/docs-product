---
name: fix-heading-anchors
description: Adds explicit heading anchors to the headings of a Markdown file that don't have one, and updates links that pointed to the identifier the publishing tool generated for those headings. Applies the anchor rules (every heading except the Heading 1, lowercase, hyphen-separated, at most three words in a new anchor, unique in the file) and leaves existing anchors as they are. Use when AI generates or edits a draft, when a file has headings without anchors, when asked to "add anchors", "fix heading anchors", or when a heading's text changes and its anchor must stay the same so links keep working.
---

# Fix heading anchors

This skill adds `{#anchor}` identifiers to headings that don't have one and keeps the links that point to those headings working. The rules are defined in `.github/doc-styles/markdown.md` in the **Anchors** section. Read that section before you start. If the section and this skill disagree, the style guide wins.

## When to use

* You create or edit a Markdown content page, including drafts that AI generates.
* A page has headings without anchors.
* A heading's text changes and its anchor must stay the same.

## When not to use

* The file is under `translated/`. The build generates it from the English version.
* The file isn't content: `README.md`, `CONTRIBUTING.md`, `CLAUDE.md`, and files under `.claude/` and `.github/`.
* The file is an auto-generated reference page that defines its own identifiers with `<a name="...">` tags.

## Anchor rules

* Add an anchor to every heading from level 2 to level 6 that doesn't have one.
* Never add an anchor to the Heading 1.
* Use lowercase letters, numbers, and hyphens only, with a single hyphen between words.
* Use at most three words in a new anchor.
* Make the anchor meaningful, so a reader who sees only the anchor recognizes the heading.
* Use each anchor once in the file.
* Leave every existing anchor exactly as it is, even if it doesn't follow these rules. Don't rename it, fix it, normalize it, or point it out in your report. This includes uppercase letters, camelCase, more than three words, and an anchor on the Heading 1.
* Keep the existing anchor when the heading text changes. Don't regenerate it from the new text, because links to it must keep working.

## Step 1: Read the file and list headings

1. Read the file in full.
1. Skip the front matter and the content of fenced code blocks.
1. List every heading with its level, text, line number, and existing anchor, if any.

## Step 2: Generate anchors for headings that don't have one

This step creates the new, curated anchor. It's a different procedure from the one in Step 3, which reconstructs the old generated identifier from the full heading text. A change to one doesn't apply to the other.

For each heading from level 2 to level 6 without an anchor, in document order:

1. Identify the words that carry the meaning of the heading, usually the action and the object or product. Ignore punctuation and code formatting.
1. Leave out the words that add no meaning, and keep the wording of the heading for the rest.
1. Write at most three of those words in lowercase, joined by single hyphens. For example, "Configure the container to use in XYZ" becomes `configure-container-xyz`.
1. Compare the result with every anchor already in the file, including existing anchors and the anchors you generated earlier. If it repeats, replace one word with a word that distinguishes the heading, such as a word from the parent heading. Add a number only when no distinguishing word exists.
1. Write the anchor at the end of the heading line, after one space: `## Configure the proxy {#configure-proxy}`.

Don't change the heading text, the heading level, the order of sections, or any existing anchor.

## Step 3: Fix inbound links

Do this only for headings that existed before your change and that you gave a new anchor. Skip it for headings in a brand-new file, because no links exist yet. Skip it for headings that already had an anchor, because their anchors don't change.

1. Work out the old target. This is the legacy identifier the publishing tool generated from the full heading text, not the curated anchor from Step 2. Don't shorten it or leave words out. Lowercase the whole heading, remove punctuation, and replace spaces with hyphens. Before you rely on it, check one link in the repository that targets a heading without an explicit anchor.
1. Search for links to the old target:
    * Same file: `](#old-id)`.
    * Same repository: `file-name.md#old-id` with any relative path before the file name.
    * Reusable fragments that include the file, and `toc.yml` if it references anchors.
1. Don't search for links that use the redirect URL `tk/redirect?g=GUID`. It points to the page and has no anchor fragment, so a new anchor doesn't affect it.
1. Replace `old-id` with the new anchor in each matching link. Leave the link text and the rest of the link unchanged.
1. Don't edit files under `translated/`.
1. If a link is ambiguous, for example the same file name exists in two folders, or two headings generate the same identifier, leave it and list it for review.

Search with the repository search tools or `grep`. Match the exact identifier with its leading `#` so that `#setup` doesn't match `#setup-guide`.

## Step 4: Verify

1. Confirm that every anchor you added is unique in the file, lowercase, and not on the Heading 1.
1. Confirm that you changed no existing anchor.
1. If `markdownlint` is available, run it on the changed files. The MD051 rule checks links to anchors in the same file.
1. Don't create same-page `[text](#anchor)` links in repositories where the Vale rule `OutSystems.NoAnchor` is enabled (some paths in `training-internal`). The rule applies to links, not to heading anchors.

## Step 5: Report

Report the following:

* Anchors added: file, line, heading, and anchor.
* Links updated: file, line, old link, and new link.
* Links left for review, with the reason.

Don't list existing anchors that don't follow the rules.

## Example

Before:

```markdown
# Configure a proxy

## Before you begin

### Proxy settings in Service Studio {#proxySettings}

## Test the connection
```

After:

```markdown
# Configure a proxy

## Before you begin {#before-begin}

### Proxy settings in Service Studio {#proxySettings}

## Test the connection {#test-connection}
```

The Heading 1 has no anchor. The anchor `{#proxySettings}` stays as it is, although it uses camelCase. A link in another page that pointed to the generated identifier `#before-you-begin` is updated to `#before-begin`.
