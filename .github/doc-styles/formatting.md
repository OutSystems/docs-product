# Documentation formatting rules

Use these rules when writing or reviewing documentation in this repository.

## Markdown and layout

* **Unordered lists**: Use `*` for bullets.
* **Nested unordered lists**: Indent by 4 spaces.
* **Ordered lists**: Prefix every item with `1.`.
* **Headings spacing**: Leave an empty line before and after a heading.
* **Headings and visuals**: Add at least one sentence between a heading and an image or table.
* **Code blocks**:
    * Use fenced code blocks (triple backticks).
    * Specify the language when it adds value (for example, `javascript`).

## Typographical emphasis

* **Bold**: Use for UI elements (labels, buttons, links) and occasional emphasis.
* _Italic_: Do not use italic.
* **Underline**: Do not use underline.

## UI elements, user input, and properties

* **UI labels**: Use **bold** (for example, **New Application** window, **Save** button).
* **User input**: Use `inline code` for text the user must type (for example, enter `display-flex`).
* **Property names**: Use **bold** (for example, **Name** property).
* **Typed values**: Use `inline code` (for example, enter `Yes`).
* **Selected values**: Use **bold** (for example, select **Yes**).
* **Keyboard shortcuts**: Use bold and sentence capitalization (for example, select **Ctrl+N**).

## Lists and punctuation

* **Parallel syntax**: Use the same grammatical structure for each item in a list when possible.
* **List punctuation**:
    * Start each item with a capital letter.
    * End each item with a period unless it is:
        * A single word.
        * Missing a verb.
        * Entirely code font.
        * Entirely link text.

## Version numbers

* **API and plugin versions**: Use a lowercase `v` (for example, `v1`, `v2`), not `V1`, `V2`.

## Links and cross-references

* **Write descriptive link text**: Use short, unique, descriptive phrases. Do not use "click here".
* **Introduce cross-references consistently**:
    * Use "For more information, refer to ...".
    * Use "For more information about ..., refer to ... ." when needed to clarify the purpose.
    * Use "about" (not "on").
    * Use "refer to" (not "see") for cross-references.

### Choose links selectively

Each link asks the reader to decide whether to leave the page. A section that sends the reader to another page for its main point also doesn't answer a question by itself when search or an AI tool returns that section alone. Add a link only when it passes the following checks:

* **The reader needs the target**: The reader needs the target page to complete the task or to understand the topic. Don't link a page only because the text mentions it.
* **The text can't replace the link**: When one or two sentences answer the question, write them on the page. State the fact first, and link only for the details.
* **The link is the only one to its target in the section**: Link to a target once in each section. Repeat a link in another section of the same page only when readers can land on that section directly, for example from search results or an anchor link.
* **The link goes to the answer**: When the answer is in one section of the target page, link to that section and use its heading as the link text.

Place each link where the reader decides what to do next:

* Link a prerequisite to the procedure that meets it.
* Link each phase of a process to its procedure once, not each task in the phase.
* End a concept section with a link to the procedure that configures what the section describes.
* Avoid links inside numbered steps. Add a link to a step only when the reader can't complete the step without the target.
* In a procedure or a process, put links to the task that the reader does next in a **Next steps** section.
* On any page, put links to background or external resources in a **Related resources** section.

When you rename a page or a heading, update the link text of the links that point to it, so the link text keeps matching the title. Keep the anchor of a heading when you change the heading text, so that links to the heading keep working. When you add an anchor to a heading that other pages already link to, search the repository for links to the old generated identifier and update them. Leave existing anchors as they are. For the anchor rules, refer to [Anchors](markdown.md#anchors).

These rules follow [Cross-references and linking](https://developers.google.com/style/cross-references) in the Google developer documentation style guide and [Search and writing](https://learn.microsoft.com/en-us/style-guide/search-writing) in the Microsoft Writing Style Guide.

## Placeholders

Format placeholders consistently:

* In Markdown, wrap inline placeholders in backticks only
  (`PLACEHOLDER_NAME`).
* If your placeholders are in a block of code, wrap the code block in a
  code fence (\`\`\`).
* Inside a code fence, you can't apply formatting like bold or italic.
* For a single placeholder explanation, use this format:
  `Replace \`PLACEHOLDER_NAME\` with a description of what the
  placeholder represents.`
* Example: `Replace \`BUILD_ID\` with the ID of the 'WORKING' build that
  you copied in the preceding step.`
* For two or more placeholders:
    * Follow the command line with a descriptive list of the placeholders
      used in the command line.
    * Introduce this list with `Replace the following:`.
    * List the placeholders in the order in which they appear in the command
      line.
    * Explain what each placeholder represents, even if the placeholder value
      is intuitive.
* Use uppercase characters with underscore delimiters (for example,
  `API_NAME`).

### Explain placeholders

When you use a placeholder in text or code, explain the placeholder the first
time you use it. It's not necessary to repeat the explanation in the document
unless doing so might benefit the reader, for example in circumstances such as
the following:

* Your document is lengthy.
* You've introduced several other placeholders in a long procedure.
* Your document isn't intended to be read from beginning to end.

## Warnings and info sections

Use HTML `<div>` elements with `class="warning"` or `class="info"`. Include `markdown="1"`.

```html
<div class="warning" markdown="1">

Include your warning text here.

</div>
```

## Images and screenshots

* Use standard Markdown image syntax: `![alt text](images/my-image.png)`.
* Do not use the `?width=` parameter (deprecated).
* Include screenshots only when needed to guide users through complex procedures.

## File, folder, and image naming

* **Files and folders**: Use lowercase, numbers, and hyphens only. Do not use spaces or underscores (for example, `my-new-topic.md`).
* **Images**:
    * Use lowercase, numbers, and hyphens.
    * Include a suffix identifying the source:
        * `ss` (Service Studio)
        * `odcs` (ODC Studio)
        * `lt` (LifeTime)
        * `sc` (Service Center)
        * `pl` (ODC Portal)
        * `usr` (Users)
        * `fg` (Forge)
