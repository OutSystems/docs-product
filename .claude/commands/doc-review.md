---
description: Apply documentation styling rules when reviewing content
---

# Doc review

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

Heading anchors: also check the anchors against the "Anchors" section of `markdown.md`. Report these anchor issues:

* Links that point to an anchor that doesn't exist. Report each one as an error. Suggest adding an anchor to the matching heading without changing the heading text, or ask whether to remove the link when no heading matches.
* Anchors with uppercase letters, including camelCase.
* Anchors that appear more than once in the file.

Don't report headings that have no anchor. Anchors are added only where a link needs one.

For uppercase and duplicate anchors, report the issue and suggest a compliant anchor. Don't change the anchor yourself, because renaming it breaks links to it. Mention that links to the old anchor need updating if the author renames it.

This review is the only place where uppercase and duplicate anchors are reported. The `fix-heading-anchors` skill leaves existing anchors alone and doesn't report them.

Don't report, fix, or comment on other existing anchors that don't follow the anchor rules. Examples are anchors longer than three words and an anchor on the Heading 1. Leave them as they are.

Then complete the user's review request below.

$ARGUMENTS
