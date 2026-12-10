---
name: process-swimlane-diagram
description: >-
  Creates a swimlane process diagram as SVG and PNG, with roles as horizontal
  lanes, phases as numbered columns, and task cards connected by orthogonal
  arrows that don't cross. Follows the OutSystems documentation visual style.

  Use when a process has at least two roles or tools that hand work to each
  other across at least two phases, for example an end-to-end setup that an
  administrator, a developer, and a platform service each take part in. Also
  use when a content developer asks to "draw a process diagram", "make a
  swimlane", "show who does what in each phase", or "create a process overview
  image", or when a Mermaid flowchart can't show roles and phases together.
  For a flow with a single role or no phases, use /create-diagram instead.
allowed-tools: Read,Write,Edit,Bash(python3:*),Bash(python:*)
---

# Process swimlane diagram

This skill produces a process diagram that shows who performs each task, in which tool, and in which phase. The output is an editable SVG for a designer and a 2x PNG for documentation. The layout is deterministic: a JSON spec places every lane, card, and arrow, and a script renders it.

## When to use this skill

Use this skill when a process involves more than one role or tool and the reader needs to see the handoffs between them. Mermaid flowcharts show the flow but can't align role lanes with phase columns, because the Mermaid layout engine places groups and nested groups on its own.

A process fits this skill when all of the following are true:

* Two or more roles, tools, or systems perform tasks, and the work passes between them.
* The process has two or more phases, stages, or steps that a reader needs to tell apart.
* The reader benefits from seeing who does what, for example in a multi-task process page that follows `process-rules.md`.

## When not to use this skill

Use another format in the following cases:

* The process has a single role or no phases. Use `/create-diagram` instead.
* The diagram must stay as editable Mermaid text in the page. Use `/create-diagram` instead.
* The diagram shows a message exchange between systems with no phases. Use a sequence diagram instead.

## Visual design

The diagram follows the style of the OutSystems documentation diagrams. A theme sets the colors, the font, and the style of the lane labels. The themes live in the `themes` folder, and every theme color comes from the approved palette in the `validate-svgs` skill. Before it draws, `swimlane.py` checks that every theme color is in that palette.

The skill ships the following themes:

* **`classic`**: Grey cards, red numbered badges, grey arrows, and dark grey lane blocks with white text, in Inter. This is the default.
* **`docs-blue`**: Light blue cards with a blue outline, blue badges and arrows, and lane labels as left-aligned text beside a thin rule, in DM Sans. This theme matches the diagrams of the ODC documentation in Figma.

Every theme draws the following elements:

* **Phases**: Columns, each with a bold title at the top and, when the phase has a number, a numbered badge. Dashed vertical lines separate the phases.
* **Lanes**: Horizontal rows, one per role. The label names the role in bold and the tool below it, for example "Developer" and "ODC Studio". Thin light rules separate the lanes.
* **Task cards**: Rounded rectangles with a verb-first label of up to five words, for example "Publish the app".
* **Arrows**: Orthogonal lines that end in a filled arrowhead. Dashed arrows can show a dependency that isn't a direct handoff.
* **Captions**: Small grey text that names a path or a condition, for example "Knowledge base" or "After indexing finishes".

The SVG has no drop shadow and no frame. The designer applies the team's shadow effect style to the frame in Figma, so the shadow stays the same across all documentation images. To preview a diagram outside Figma with a light frame, add `--border` to the `swimlane.py` command.

Write labels in sentence case, and capitalize only the first word, acronyms, and product names.

## Workflow

Follow these steps to create a diagram.

1. Collect the process from the source material: the phases, the roles and their tools, the tasks of each role in each phase, and the handoffs between tasks. Verify each task against the product documentation or the design, rather than inferring it.
1. Order the lanes so that every handoff goes between adjacent lanes. A shared service lane, such as the platform, usually goes in the middle, between the two human roles that hand work to it.
1. Sketch the grid. Give each phase enough columns for its longest chain of tasks. When two tasks in one lane need the same column, split the lane into sub-rows.
1. Write the JSON spec in the scratchpad or a temporary folder, not in the content repo. Start from `examples/semantic-search-process.json` and replace the phases, lanes, cards, captions, and edges. Set `theme` to the theme that matches the other diagrams in the documentation area.
1. Route each edge with `via` points so that it doesn't cross a card or another edge. Leave a gap of at least 20 px between a vertical edge and a phase divider, so the edge doesn't read as part of the divider.
1. Generate the SVG and render the PNG. Run both commands from this skill's folder, or use the full path to each script:

    ```sh
    python3 scripts/swimlane.py spec.json diagram-diag.svg
    python3 scripts/render.py diagram-diag.svg diagram-diag.png
    ```

    On Windows, use `python` instead of `python3` if `python3` isn't available.

    `swimlane.py` checks the spec before it draws. For each problem it prints a line that names the edge or card and says what to change, and it draws nothing until you fix them all. It also prints warnings for labels that are probably too wide for the card. If `render.py` fails, it prints the browser's last output. On Linux, as root, or in a container, add `--no-sandbox` to the `render.py` command.

1. Open the PNG and check it. Confirm that no edge crosses a card or another edge, that each label fits its card, and that each title is fully visible. Adjust the spec and render again until the image is clean.
1. Save the SVG, and the PNG if the page needs it, in the `images` folder next to the article. End the file name with `-diag`, for example `semantic-search-process-diag.svg`, and use lowercase letters and hyphens only. If the documentation area keeps its diagrams in Figma, finish the diagram there and export the PNG from Figma, as the "Hand off to a designer in Figma" section describes.
1. Write alt text that describes the flow phase by phase, naming the role and the tasks in each phase.
1. Run the `validate-svgs` skill on the SVG before opening the pull request.

## Spec format

The spec is a JSON object. All coordinates are in pixels at 1x, measured from the top left of the canvas. The following table describes each key.

| Key | Description |
| --- | --- |
| `width`, `height` | The canvas size. Keep `width` at 1650 or less, which is the diagram limit in `validate-svgs`. Leave 24 px or more on the right of the last card. |
| `card_width`, `card_height` | The size of every task card. The defaults are 150 and 60. |
| `lane_label_width` | The width of the dark role blocks on the left. The default is 150. Raise it for a long role or tool name. The blocks start at x=30, so no card can start left of `30 + lane_label_width`. |
| `theme` | The name of a theme in the `themes` folder, for example `"docs-blue"`. To change single tokens, use an object instead, for example `{"base": "docs-blue", "edge": "#686E76"}`. The default is `classic`. Each theme file lists its tokens. |
| `font` | The CSS font stack for all text. It overrides the font of the theme. |
| `phases` | A list of `{number, title, x}`. `x` is the left edge of the phase header. Align it with the first card of the phase. `number` is optional. Leave it out for columns that aren't steps in a sequence, such as build time and run time. |
| `dividers` | A list of x positions for the dashed lines between phases. |
| `lanes` | A list of `{label, tool, top, bottom}`, from top to bottom. `label` is a string, or a list of lines for a long name, for example `["Enterprise", "Context Graph"]`. Keep a product name in `label` rather than splitting it between `label` and `tool`. `tool` is optional. Leave about 4 px between one lane's `bottom` and the next lane's `top`. |
| `captions` | A list of `{x, y, text, anchor}`. `anchor` is `start` by default, or `middle`. |
| `cards` | A list of `{id, x, y, lines}`. `lines` holds one or two lines of label text. |
| `edges` | A list of `{from, from_side, to, to_side, via, dashed}`. Sides are `top`, `bottom`, `left`, or `right`. `via` lists the corner points of the route. Use `points` instead to give the full route. |

## Layout rules

The following rules prevent the most common layout problems:

* Keep a column grid inside each phase, with about 36 px between cards, so arrows have room for their arrowheads.
* Place a card under or over the card that hands work to it, so the handoff edge is a straight vertical line.
* Route a long edge through an empty sub-row or an empty column, never along a lane rule or a divider.
* When several edges join one card, bring them to a shared vertical line just before the card, then enter the card once.
* Label alternative paths with a caption above the first card of each path, instead of with a decision diamond.

The following examples show the rules in practice:

* ✅ A card directly under the card that hands work to it, joined by a straight vertical edge.
* ❌ The same handoff drawn as a long edge with several bends because the receiving card sits far to one side.
* ✅ A long edge routed through an empty sub-row, with at least 20 px between it and any divider.
* ❌ A long edge that runs along a lane rule or a phase divider, so it reads as part of the line.
* ✅ Three edges that meet at one vertical line and then enter the card once.
* ❌ Three edges that each enter the same card side at a different point.
* ✅ A caption such as "After indexing finishes" above the first card of a path.
* ❌ A decision diamond to show which path applies.

## Layout limits

The script places every element where the spec says and doesn't arrange anything. The following limits apply:

* **Fixed card size:** Every card has the same width and height, and the text doesn't wrap. A card holds one or two lines of about 17 characters each at the default width. Write the line breaks yourself, and widen `card_width` for longer labels.
* **Lane label width:** The role blocks are 150 px wide unless you set `lane_label_width`. A long role name needs a wider block, and the cards then start further right.
* **Text fit:** `swimlane.py` estimates the width of each line and warns about lines that probably don't fit. The estimate is approximate, so always check the PNG.
* **Checked for you:** The script stops with a message when two cards overlap, when a card sits over the lane labels, when a card leaves less than 24 px before the right edge or falls outside the canvas, and when an edge names a card or a side that doesn't exist.
* **Not checked:** The script doesn't check whether an edge crosses a card or another edge, or whether a `via` route runs along a divider. Check these in the PNG.

## Requirements

The scripts need Python 3 and Google Chrome, Chromium, or Microsoft Edge, on macOS, Windows, or Linux. The render script loads Inter and DM Sans from Google Fonts, so rendering needs a network connection. Without it, the browser falls back to Helvetica Neue or Arial. The theme check reads the palette from the `validate-svgs` skill in the same skills folder. Without that skill, `swimlane.py` warns and draws without the check.

## Hand off to a designer in Figma

The SVG imports into Figma as editable layers. Each element sits in a named group, such as `card-publish`, `edge-3-publish-to-index`, or `lane-2-ODC-platform`, and the text stays live. Follow these steps to finish the diagram in Figma:

1. Upload the SVG to the Figma page for the documentation area, and name the frame after the image file, for example `semantic-search-process-diag`.
1. Apply the team's shadow effect style to the frame, for example **TK/Shadow** from the TK design library.
1. Figma imports text weights below 600 as Regular and 600 or above as Bold. If the other diagrams on the page use a Medium weight for titles and lane labels, select those text layers and set the weight to Medium.
1. Export the frame as a PNG with the same export settings as the other frames on the page, and save it in the `images` folder next to the article.
1. If the article's frontmatter has a `figma` field, set it to the URL of the Figma page or frame.

## Diagram guidance

The following practices keep a diagram accurate for human readers and for AI agents that read the page:

* **Pick the form by the question it answers.** Use a swimlane for handoffs between roles across phases. Use bars or a matrix to compare what is shared and what is separate across stages. Use a Markdown table for a dense overview that would make a busy image.
* **Give each color one meaning.** Use one hue and vary its value, for example a solid fill for shared and a light fill for separate. Don't reuse a color for two meanings in the same diagram.
* **Group with space before boxes.** Whitespace between groups shows structure without the extra lines of nested containers.
* **Draw only relationships that a source confirms.** A reader treats a missing arrow as a claim that no relationship exists. When a diagram shows a subset, say so in the sentence that introduces it, for example "the diagram shows only the documented context sources".
* **Repeat every fact in the text.** The diagram adds a view of the facts. Screen readers and AI agents read the text and the alt text, so each fact must also be there. Write alt text that follows the flow phase by phase.
* **Use full product names and public terms.** Write "Enterprise Context Graph" rather than an abbreviation, and replace internal identifiers, such as code-level action names, with a general description.
