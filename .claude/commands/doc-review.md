---
description: Apply documentation styling rules when reviewing content
---

Apply ALL documentation styling rules from these files when reviewing:
@.github/doc-styles/formatting.md
@.github/doc-styles/tone.md
@.github/doc-styles/structure.md
@.github/doc-styles/content.md
@.github/doc-styles/markdown.md
@.github/doc-styles/procedure-rules.md
@.github/doc-styles/process-rules.md
@.github/doc-styles/word-lists.md
@.github/doc-styles/working-with-files.md

Heading anchors: also check every heading against the "Anchors" section of `markdown.md`. Report these anchor issues:

* Headings from level 2 to level 6 that have no anchor.
* Anchors with uppercase letters, including camelCase.
* Anchors that appear more than once in the file.
* Links that point to an anchor that no longer exists.

For uppercase and duplicate anchors, report the issue and suggest a compliant anchor. Don't change the anchor yourself, because renaming it breaks links to it. Mention that links to the old anchor need updating if the author renames it.

Don't report, fix, or comment on other existing anchors that don't follow the anchor rules. Examples are anchors longer than three words and an anchor on the Heading 1. Leave them as they are.

Then complete the user's review request below.

$ARGUMENTS
