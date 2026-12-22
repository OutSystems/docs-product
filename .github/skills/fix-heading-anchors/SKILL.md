---
name: fix-heading-anchors
description: Checks the links with an anchor in the Markdown files of a pull request when it moves from draft to ready for review. Treats a link to a missing anchor as an error and fixes it by adding an anchor to the matching heading without changing the heading text, or asks the user whether to remove the link when no heading matches. In new files, adds anchors only to headings that a link targets. Use when a pull request is about to move from draft to ready for review, when asked to "check anchors", "fix heading anchors", "fix broken anchor links", or "add anchors". Don't use while drafting.
---

# Fix heading anchors

This skill checks links that point to a heading and adds `{#anchor}` identifiers only where a link needs one. The rules are defined in `.github/doc-styles/markdown.md` in the **Anchors** section. Read that section before you start. If the section and this skill disagree, the style guide wins.

## When to use

* A pull request moves from draft to ready for review.
* The user asks you to check anchors, fix broken anchor links, or add an anchor to a linked heading.

## When not to use

* You are drafting or editing content. Don't add anchors while you draft.
* The file is under `translated/`. The build generates it from the English version.
* The file isn't content: `README.md`, `CONTRIBUTING.md`, `CLAUDE.md`, and files under `.claude/` and `.github/`.
* The file is an auto-generated reference page that defines its own identifiers with `<a name="...">` tags.

## Rules

* Never change heading text, heading levels, or the order of sections to fix a link.
* Never add an anchor to a heading that no link targets.
* Never add an anchor to the Heading 1.
* Use lowercase letters, numbers, and hyphens only, with a single hyphen between words.
* Use at most three words in a new anchor, unless the anchor must match an existing link target exactly (refer to Step 4).
* Use each anchor once in the file.
* Leave every existing anchor exactly as it is, even if it doesn't follow these rules. Don't rename it, fix it, normalize it, or point it out in your report. This includes uppercase letters, camelCase, more than three words, and an anchor on the Heading 1. Reporting uppercase and duplicate anchors belongs to `/doc-review`, not to this skill.

## Step 1: Find the files to check

1. List the Markdown files that the pull request adds or changes, from the diff against the base branch. Skip files that the "When not to use" section excludes.
1. Mark each file as **new** (added by the pull request) or **existing** (changed by the pull request, but already in the base branch).

## Step 2: Collect the links with an anchor

1. Skip the front matter and the content of fenced code blocks.
1. For each file from Step 1, list every link that has a `#fragment`:
    * Same file: `](#fragment)`.
    * Other file: `](path/file.md#fragment)`.
1. For new files, also search the rest of the repository for links that point to the new file with a `#fragment`. Include reusable fragments and `toc.yml` if it references anchors.
1. Don't search for links that use the redirect URL `tk/redirect?g=GUID`. It points to the page and has no anchor fragment.
1. Don't edit files under `translated/`.

## Step 3: Resolve each link

For each link, read the target file and list its headings. A fragment resolves when it matches one of the following:

* An explicit `{#anchor}` on a heading.
* The identifier that the publishing tool generates from a heading that has no explicit anchor. Lowercase the whole heading, remove punctuation, and replace spaces with hyphens. When several headings in a file have the same text, the second heading gets the suffix `-1`, the third gets `-2`, and each later heading counts up from there. Before you rely on this rule, check one link in the repository that targets a heading without an explicit anchor.

Apply these exceptions before you handle the link by file type:

* **A link to the Heading 1:** The link resolves through the generated identifier and needs no anchor. Leave it as it is, in new and existing files.
* **A link to the generated identifier of a heading that has an explicit anchor:** Treat the link as **needs review**. Don't rewrite it and don't count it as an error, because it might still work. List it in the report with the heading and its explicit anchor, and let the author decide.

Handle each remaining link by the type of the target file:

* **Target in a new file:** If the link resolves, go to Step 5 to add the anchor to that heading, because you add anchors in new files for linked headings only. If it doesn't resolve, treat it as an error and go to Step 4.
* **Target in an existing file:** If the link resolves, leave it as it is. If it doesn't resolve, treat it as an error and go to Step 4.

## Step 4: Fix a link to a missing anchor

1. Find the headings that the link might target. Use the link text, the surrounding sentence, and the identifiers of the headings in the target file. Check whether the heading text changed in the pull request or in an earlier commit (`git log -p` on the target file), which is the usual cause.
1. Classify the link. A heading **matches** only when one of these is true:
    * The link fragment equals the generated identifier or the explicit anchor of the heading, apart from a typo of one or two characters.
    * The link text equals the heading text, ignoring case and punctuation.
    * The git history shows that the heading that the link targeted was renamed to this heading.

    Then use the result:
    * **One heading matches:** Refer to [Fix a link when one heading matches](#fix-a-link-when-one-heading-matches).
    * **Two or more headings match, or the same file name exists in two folders:** The link is **ambiguous**. Leave it and list it for review.
    * **No heading matches:** Refer to [Ask the user when no heading matches](#ask-the-user-when-no-heading-matches). A heading with only similar wording isn't a match. Name it as an option in the question instead.

### Fix a link when one heading matches

If one heading matches:

* If the link has a typo, correct the link to the explicit anchor of the heading, or to its generated identifier when the heading has no explicit anchor.
* Otherwise, add an anchor to the heading that is identical to the link target, for example `## Configure the proxy {#configure-proxy}` for a link to `#configure-proxy`. Don't change the heading text. Add the anchor as the link wrote it, so that all existing links keep working without edits, even if it's longer than three words.

### Ask the user when no heading matches

If no heading matches, don't guess. Ask the user whether to remove the link. Give the file, the line, the link, and the closest headings as options. Don't change the heading, and don't remove the link without an answer.

## Step 5: Add anchors to linked headings in new files

For each heading in a new file that a link targets and that has no explicit anchor, except the Heading 1:

1. Identify the words that carry the meaning of the heading, usually the action and the object or product.
1. Leave out the words that add no meaning, and keep the wording of the heading for the rest.
1. Write at most three of those words in lowercase, joined by single hyphens. For example, "Configure the container to use in XYZ" becomes `configure-container-xyz`.
1. Compare the result with every anchor already in the file. If it repeats, keep the first heading's anchor and replace one word in the later heading's anchor with a word that distinguishes it, such as a word from its parent heading. Add a number only when no distinguishing word exists.
1. Write the anchor at the end of the heading line, after one space: `## Configure the proxy {#configure-proxy}`.
1. Update each link that targets the heading to the new anchor, in the same pull request.

Don't add anchors to the other headings of the new file.

## Step 6: Verify

1. Confirm that every link with an anchor in the changed files now resolves.
1. Confirm that every anchor you added is unique in its file, lowercase, not on the Heading 1, and on a heading that a link targets.
1. Confirm that you changed no heading text and no existing anchor.
1. If `markdownlint` is available, run it on the changed files. The MD051 rule checks links to anchors in the same file.
1. Don't create same-page `[text](#anchor)` links in repositories where the Vale rule `OutSystems.NoAnchor` is enabled (some paths in `training-internal`). The rule applies to links, not to heading anchors.

## Step 7: Report

Report the following:

* Broken links found: file, line, and link.
* Anchors added: file, line, heading, and anchor.
* Links corrected: file, line, old link, and new link.
* Links left for review, with the reason, and links that need a user decision to be removed.
* Links that need review because they use the generated identifier of a heading that has an explicit anchor: file, line, link, heading, and explicit anchor.

Don't list existing anchors that don't follow the rules.

## Example

A pull request adds `proxy-setup.md` and edits `networking.md`. In `networking.md`, this link was valid before the edit:

```markdown
For more information, refer to [Proxy settings](proxy-setup.md#proxy-settings-in-service-studio).
```

Before the check, `proxy-setup.md` is a new file with no anchors:

```markdown
# Configure a proxy

## Before you begin

### Proxy settings in Service Studio

## Test the connection
```

After the check, only the linked heading has an anchor, and the link uses it:

```markdown
# Configure a proxy

## Before you begin

### Proxy settings in Service Studio {#proxy-settings-studio}

## Test the connection
```

In `networking.md`, the link now ends with `#proxy-settings-studio`. Now suppose `networking.md` already existed and linked to `#proxy-settings` in an existing page where the heading was renamed. The skill adds `{#proxy-settings}` to the renamed heading and leaves the heading text as it is. If no heading is close to `#proxy-settings`, the skill asks whether to remove the link.
