# Writing in Markdown

## Writing in Markdown

We write our documentation using the Markdown markup language. It's a lightweight language, based on plain text, that lets us focus on the content while still being able to add formatting, structure, images, and tables. You can use HTML in your Markdown topics, but only if you have to, for complex tables or complex layouts.

Content is king in Markdown. Pay attention to your content and the document structure, and not how the topic displays. If you're converting content from HTML or PDF, don't try to replicate all of the formatting, particularly complex tables and "decorative" elements.

Keep it simple. Use white space, to let the text "breathe." When in doubt, add blank lines between different document elements. For example, you can add lines between headings, paragraphs, tables, and images. There are a few exceptions mentioned throughout this chapter.

For more information about Markdown syntax, refer to [Daring Fireball](https://daringfireball.net/projects/markdown/syntax).

### Markdown files

When creating a new Markdown file, make sure you follow the structure and naming conventions described in [Working with files](./working-with-files.md).

### Basic formatting

Bold. Surround the words with ** (two asterisks), no spaces.

Italic. Surround the words with _ (underscores), no spaces. You rarely, if ever, need italic.

**Example:**

Markdown:

```markdown

Some **bold words** and some _italic words_.
```

**Result:**

Some **bold words** and some _italic words_.

### Headings

Headings are defined using one or more # (hash) characters placed in the first column of a given line. The number of # characters define the heading level.

General rules for headings:

* Use only one Heading 1 in a topic, because Heading 1 defines the topic title. Titles must only contain letters from the English alphabet, numbers, dashes, and periods.
* Don't skip heading levels. For example, don't use a Heading 3 right after a Heading 1, without a Heading 2 in-between.
* Always leave an empty line before and after a heading line.

**Example:**

A Markdown snippet with three headings:

```markdown

# Heading 1

This is content under Heading 1.

## Heading 2

This is content under Heading 2.

### Heading 3

This is content under Heading 3.
```

### The URL of the documentation pages

By default, the URL of the topic is defined by the topic title. The topic title is the first Heading 1 line in the file. If you change the title of a topic, _you also change the final URL of the topic_.

**Example:**

Here's a sample Markdown snippet, with a file header and title.

```markdown

---

summary: <page summary>
tags: <page tags>
---

# The title of the page

```

Once the page is published, these are the URL and title:

* Title: The title of the Page
* URL: /the_title_of_the_page

### Anchors

An anchor is a short, stable identifier on a heading that links use as their target. Without an explicit anchor, the publishing tool builds the identifier from the heading text, so changing the heading text breaks every link that points to it. An explicit anchor keeps links working when you reword a heading.

Don't add anchors while you draft. Most headings are never linked to, and an anchor nobody uses adds noise. Add an anchor only in these cases, and only when the pull request moves from draft to ready for review:

* **A new file has a link to one of its headings.** Add an anchor only to the headings that a link targets, in the same file or in any other file. Leave the other headings without an anchor.
* **A link in a new or an existing file points to an anchor that doesn't exist.** Treat the link as an error. If the link targets a heading that exists, fix the link by adding an anchor to that heading. Don't change the heading text. If no heading matches the link, ask the author whether to remove the link.

The `fix-heading-anchors` skill runs this check. Follow these rules when you add an anchor:

* Never add an anchor to the Heading 1. The Heading 1 defines the page title and URL. A link to the Heading 1 resolves through the generated identifier and needs no anchor.
* Use lowercase letters, numbers, and hyphens only. Separate words with a single hyphen. Don't use spaces, underscores, uppercase letters, or camelCase.
* Use at most three words in a new anchor. The exception is a link that targets an anchor that doesn't exist: add the anchor exactly as the link wrote it, even if it's longer than three words, so the link keeps working.
* Use each anchor once in a file. Anchors are compared within a single file.
* Make the anchor meaningful. A reader who sees only the anchor recognizes the heading it belongs to. The heading text and the anchor don't have to match word for word.
* Keep the anchor when you change the heading text. The anchor is a stable identifier, so rewording, correcting, or re-casing a heading never changes it and links to the heading keep working.

To choose an anchor for a heading, follow these steps:

1. Identify the words that carry the meaning of the heading, usually the action and the object or product.
1. Leave out the words that add no meaning, and keep the wording of the heading for the rest.
1. Write at most three of those words in lowercase, joined by single hyphens.
1. If the result is already an anchor in the file, keep the first heading's anchor and replace one word in the later heading's anchor with a word that distinguishes it, for example a word from its parent heading. Add a number only when no distinguishing word exists.

A Markdown snippet where only the heading that a link targets has an anchor:

```markdown
# AI models

## Overview

## Supported AI models

### Configure a model {#configure-model}
```

Another page links to the anchored heading with `[Configure a model](ai-models.md#configure-model)`.

The following table shows anchors to write and anchors to avoid when you add a new anchor:

| Heading | Write | Avoid | Reason |
| --- | --- | --- | --- |
| Configure the proxy for OutSystems | `{#configure-proxy-outsystems}` | `{#configureProxy}` | Uppercase letters. |
| Preview a build | `{#preview-build}` | `{#preview_build}` | Underscore. |
| Select the model to use | `{#select-model-use}` | `{#select-the-model-to-use}` | Longer than three words. |
| Configure the container to use in XYZ | `{#configure-container-xyz}` | `{#configure-the-container-to-use-in-xyz}` | Longer than three words. |

When a link targets the identifier that the publishing tool generated from a heading's text, and that identifier no longer exists, add an explicit anchor that matches the link target to the heading. Don't change the heading text and don't rewrite every link. Refer to the `fix-heading-anchors` skill for the steps.

Leave existing anchors as they are, even if they don't follow these rules. Don't rename or fix them when you write or edit a page. This applies to the case, the length, and any other part of an existing anchor, so that links to them keep working. When you review a page, report two kinds of existing anchors: anchors with uppercase letters (including camelCase) and anchors that appear more than once in the file. A duplicate anchor sends links to the wrong heading. Don't report any other existing anchor that breaks these rules, such as one longer than three words or one on the Heading 1. Don't edit the `translated/` folder, which the build generates from the English version. Auto-generated reference pages that define their own identifiers, such as pages that use `<a name="...">` tags, are an exception.

Check the links section for examples on how to link to an anchor on a subtopic.

### Links

Put links inline. If the URL contains spaces, replace them with %20.

Don't write bare links in the middle of a sentence, without any markup (for example, by just pasting a URL).

Use relative paths to specify the destination. To help you build this path, use the [Relative Path extension for VSCode](https://marketplace.visualstudio.com/items?itemName=jakob101.RelativePath) and always open the repository folder in the editor, not in individual Markdown files.

Every relative link, if its destination is present in the toc.yml file, is validated when it is published. If the final URL of a relative link cannot be determined, and that link won't work, you get a warning message.

**Examples:**

An example with a link to a file in the _same_ folder:

```markdown

For more information, refer to the [introduction](intro.md).
```

An example with a link to a file in a _different_ folder:

```markdown

Check out the [Integration Studio overview](../integration-studio/intro.md).
```

An example with links to a subtopic:

```markdown

# Sample links

A markdown links demo.

* This is an anchor to the [Subtopic](#subtopic).

## Subtopic  {#subtopic}

Some content.

```

An example where the URL and the text of the link are the same:

```markdown

See the URL: [https://example.com](https://example.com)
```

Another example, with external and internal links:

```markdown

# Sample links

A markdown links demo.

* This is an [external link](http://example.com/).
* This is an internal link [pointing to a file in an upper directory](../../sample/sample.md).
* This is an anchor to a [subtopic](#subtopic-long-name).
* This is an anchor to a [subtopic in another file](../../sample/sample.md#subtopic).

## Subtopic 1  {#subtopic-1}

Some content.

## Subtopic 2 with a really long name {#subtopic-long-name}

Some content.
```

### Links to other repositories

To link to articles in other repositories, do not use relative links. Instead, use the following format:

`https://www.outsystems.com/tk/redirect?g=GUID`

Replace `GUID` with the unique identifier of the target article.

**Example:**

To link to an article, use the following URL:

`https://www.outsystems.com/tk/redirect?g=e9f6f711-2df2-42a0-90c1-3b9bc8b3926b`

### Writing body text

Separate each paragraph from the previous and from the next element (another paragraph, a heading, a table, an image) with one empty line.

Each paragraph of the text should be contained in a single line. Don't add hard line breaks by pressing Enter mid-paragraph. Instead, set up your text editor to wrap long lines for display. For more information, refer to [settings for word wrap in Visual Studio Code](https://code.visualstudio.com/docs/getstarted/settings#_settings-editor).

To improve the readability of the Markdown file, add a line break at the end of a sentence. Note that this doesn't create a line break in the final rendered version of the topic.

To add a line break:

* In a sentence (equivalent to the `<br>` tag in HTML): add two spaces to the end of the line and press Enter.
* Inside a table cell: add %% (two percent characters) or `<br>` (the HTML tag). Note that the %% syntax isn't part of the standard Markdown and won't render correctly in GitHub preview.

### Images

Images in documentation should be in PNG (static images) or GIF (for animated images) format. In the image isn't decorative, supply the alternate text so the screen readers can read out the content.

Include an image in a topic using the following syntax:

```markdown

![a description of the image content](images/my-image.png)
```

WARNING: Setting the width like `my-image.png?width=<size>` is _deprecated_. Instead of forcing the image width, edit the image so it has the width you need.

**Example:**

A Markdown snippet:

```markdown

![alt text](images/my-image.png)
```

The resulting HTML:

```html

<img src="images/my-image.png" alt="alt text" />
```

### Lists: order, unordered, nested

_Unordered_. Start an unordered list by using an * (asterisk) character followed by a space. This creates the first list item.

_Ordered_. Start an ordered list by using "1." followed by a space. All list items of numbered lists should start with "1." as the correct numbering is rendered in the final document.

_Nested_. Lists within lists have their list items indented with four spaces, with additional four spaces for each sub-list level.

If your list items only have a few words, don't insert an empty line between the list items. This puts the text in the list item element, which doesn't add extra space between list items.

To get lists in code blocks check the section "Code block alternative syntax".

**Examples:**

A Markdown snippet with lists:

```markdown

* First item of a list.
* Second item.
    * First item of the sub-list.

1. First item of an ordered list.
1. Second item.
    1. First item of the sub-list.

* Short list item one
* Short list item two
* Short list item three

```

### Definition lists

Definition lists are composed of terms and definitions. Definition lists aren't directly supported in Markdown and they aren't rendered in the GitHub preview. We use an extension to have definition lists in our documentation.

Line breaks and additional paragraphs in a definition are handled just like line breaks and additional paragraphs that are part of list items.

This is the syntax:

```markdown

Definition term goes here
:   The definition itself starts in the next line after the term, starting with a ":" (colon) character, three spaces, and the definition text.

Second term here, after an empty line
:   Definition of the second term.
```

**Example:**

An example of a list definition you can create with our tools:

```markdown

MABS
:   Mobile Apps Build Service
```

### List breaks and paragraphs

If the list items have some text, add an empty line between list items. This adds more space between list items, since the list item text is rendered inside a `<p>` element.

Note that, if there are no empty lines between list items except for two list items, all the items will have extra space between them. The extra spacing is added as long as there's at least one empty line between list items.

To include a line break in a list item, use the "two spaces and end of line" method mentioned in "Writing body text".

As a convention, indent the line right after the break with 4 spaces to make it clearer that there's a line break in the line before.

To add a second paragraph to the same list item, add an empty line between paragraphs and indent the second paragraph with 4 spaces per list level. For example, if you're adding a second paragraph to a list item in the first level of a list (not an element in a sub-list of that list), indent it with 4 spaces.

**Examples:**

A Markdown snippet with breaks in paragraphs:

```markdown

* This line ends with two spaces to create a line break.  
    Even though the initial 4 spaces in this second line aren't mandatory, we use it as a convention to make it clearer that the previous line has a line break.

    Second paragraph of the first list item, indented with 4 spaces after an empty line.

    * Second-level list item (indented with 4 spaces).

        Second paragraph of the same list item, indented according to the level of the list item it belongs to (2nd level list, indenting with 4 + 4 spaces).

```

### Tables

Most tables should be written using GFM (GitHub Flavored Markdown) syntax, since table notation isn't part of the Markdown basic syntax.
You can use Markdown Table Generator to generate the basic structure of the table you want to include in your Markdown document.

GFM Markdown table syntax is straightforward and doesn't allow row or cell spanning or putting multi-line text in a cell. The first row is always the header, followed by an extra line with `-` (dashes) and optional `:` (colon) to force column alignment.

```markdown

| Tables   |      Are      |  Cool |
|----------|:-------------:|------:|
| col 1 is |  left-aligned | $1600 |
| col 2 is |    centered   |   $12 |
| col 3 is | right-aligned |    $1 |

```

To insert a new line inside a table cell, use a `<br/>` HTML tag.
For more complex situations involving row or column spans, use HTML tags. In this case, add a `markdown="1"` attribute to the table element so that the build tool also parses the text inside the `<table>` as Markdown-formatted content.

```html

<table markdown="1">
<tr>
<th>Heading 1</th>
<th>Heading 2</th>
</tr>
<tr>
<td>Text 1</td>
<td>**Text 2** with *italics.*</td>
</tr>
</table>
```

IMPORTANT: Don't indent `<tr>/<th>/<td>` elements with four spaces when formatting tables in Markdown, because you get a preformatted block. Use a two-space indent for the HTML elements inside the `<table>` element, or don't indent these elements at all.

### Lists inside table cells

To insert a list in a cell of Markdown table, format the list as one line of HTML.

**Examples:**

Unordered list:

````markdown

```
| First Header | Second Header                                   |
| ------------ | ----------------------------------------------- |
| Content Cell | <ul><li>Bullet one</li><li>Bullet two</li></ul> |
| Content Cell | Content Cell                                    |
```

````

Ordered list:

```markdown

| First Header | Second Header                                   |
| ------------ | ----------------------------------------------- |
| Content Cell | <ol><li>Bullet one</li><li>Bullet two</li></ol> |
| Content Cell | Content Cell                                    |

```

### Inline code and code blocks

To include inline code in the middle of a sentence, surround the code text with ``` (grave accent) characters.

To define a code block that spans one or more lines, use the code block syntax. Put three grave accent characters at the beginning and at the end of the block. Start your code blocks in the first column, with no indentation. Create any required indentation levels using four spaces. Don't use tabs for indentation. Only use straight quotes ("" or '') in the code sample.

Optionally, put the programming language name at the beginning, to get syntax highlighting in the final document. The supported languages are: css, csharp, html, java, javascript, sql, xml. Use javascript for JSON blocks.

**Examples:**

In this sentence there is `some code`.

Here is a block with JavaScript:

````markdown

```javascript
   // This is a sample JavaScript code snippet
   var index = 0;

   for (i=0; i<5; i++) {
       console.log('Am I being repetitive?');
   }
```

````

And the result is:

```javascript

// This is a sample JavaScript code snippet
var index = 0;

for (i=0; i<5; i++) {
    console.log('Am I being repetitive?');
}
```

### Code block alternative syntax

Indent the code text with at least four spaces more than the current indentation level and don't use the code block syntax (```). The alternative syntax for code blocks doesn't let you specify the language for syntax highlighting.

For example, in body text, indent any code with four spaces. Inside a level-1 list item, indent your code with eight spaces to obtain a code block formatting, since extra paragraphs for the list item are defined using four spaces. For list items in deeper levels, follow the same approach, adding four spaces to the required indentation for adding more paragraphs to the list item.

**Example:**

A Markdown snippet with the alternative block syntax:

```markdown

Check the following code sample:

    var myVariable = "world";
    console.log("Hello " + myVariable);

1. This is a list item containing a code block.

    This is the second paragraph of the item. Here's the code:

        var myVariable = "world";
        console.log("Hello " + myVariable);

```

### Warning and information sections

Use a HTML `<div>` element to insert a warning or information box, with a `markdown="1"` attribute so the build script parses its content as Markdown. Choose the class based on what the content is for:

* `class="warning"`: content describes a risk of data loss, a broken configuration, or an error if the reader skips it.
* `class="info"`: content is supplementary. It helps the reader but isn't critical to safely complete the task.

Add a blank newline after the opening `<div>` tag and before the corresponding closing tag so that the VS Code previewer parses the `<div>` content as Markdown.

Don't use **Note:**, **Important:**, **Warning:**, or similar bold text as a substitute for a warning or information box. Use the `<div>` element instead.

Don't repeat the box's type as a label inside its content, for example **Note:** inside a `class="info"` box. The class already identifies the type of callout, so repeating it in the text is redundant.

**Examples:**

Use a warning box for a risk:

```html
<div class="warning" markdown="1">

Deleting this Entity permanently erases all its data.

</div>
```

```html
<div class="warning" markdown="1">

Changing this REST API's base URL breaks every integration that calls it.

</div>
```

Use an info box for supplementary content:

```html
<div class="info" markdown="1">

The Icon widget's new look and feel requires Service Studio 11.8.7.

</div>
```

```html
<div class="info" markdown="1">

The upgrade process takes a few minutes for large apps.

</div>
```

Don't use bold text instead of a box:

**No:**

```markdown
**Note:** Save your changes before leaving the page.
```

**Yes:**

```html
<div class="info" markdown="1">

Save your changes before leaving the page.

</div>
```

Don't repeat the label inside a box:

**No:**

```html
<div class="info" markdown="1">

**Note:** Save your changes before leaving the page.

</div>
```

**Yes:**

```html
<div class="info" markdown="1">

Save your changes before leaving the page.

</div>
```
