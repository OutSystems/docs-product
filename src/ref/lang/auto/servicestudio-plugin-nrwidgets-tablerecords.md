---
helpids: 30198
summary: OutSystems 11 (O11) introduces the Table Widget for Reactive Web Apps, featuring automatic pagination, sorting, and customizable columns.
locale: en-us
guid: 3cbb4a7d-817e-4709-b696-fae09de3d45d
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Accessibility
  - Events
  - Pagination
  - Sorting
  - Table
  - UI
  - Widgets
audience:
  - Front-end developer
  - Developer
outsystems-tools:
  - service studio
coverage-type:
  - remember
topic:
  - table-accessibility
  - table-widget-reference
isautopublish: true
---

# Table

Use the Table Widget to display data in cells distributed in rows and columns. The tables created with Table Widget support automatic pagination, sorting, and dragging Attributes to add columns.

This widget is available in Reactive Web Apps.

## Properties

<table markdown="1">
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Mandatory</th>
<th>Default value</th>
<th>Observations</th>
</tr>
</thead>
<tbody>
<tr>
<td title="Name">Name</td>
<td>Identifies an element in the scope where it is defined, like a screen, action, or module.</td>
<td>Yes</td>
<td></td>
<td></td>
</tr>
<tr>
<td title="Source">Source</td>
<td>Specifies a list with records to populate the widget.</td>
<td>Yes</td>
<td></td>
<td></td>
</tr>
<tr>
<td title="ShowHeader">Show Header</td>
<td>Set as Yes to display the header row of the table.</td>
<td></td>
<td>Yes</td>
<td></td>
</tr>
<tr>
<td title="Style">Style Classes</td>
<td>Specifies one or more style classes to apply to the table. Separate multiple values with spaces.</td>
<td></td>
<td>"table"</td>
<td></td>
</tr>
<tr>
<td title="StyleHeader">Style Header</td>
<td>Specifies one or more style classes to apply to the table header. Separate multiple values with spaces.</td>
<td></td>
<td>"table-header"</td>
<td></td>
</tr>
<tr>
<td title="StyleRow">Style Row</td>
<td>Specifies one or more style classes to apply to the table row. Separate multiple values with spaces.</td>
<td></td>
<td>"table-row"</td>
<td></td>
</tr>
<tr >
<th colspan="5">Attributes</th>
</tr>
<tr>
<td title="Property">Property</td>
<td>Name of an attribute to add to the HTML translation for this element.</td>
<td></td>
<td></td>
<td>You can pick a property from the drop-down list or type a free text. The name of the property will not be validated by the platform.<br/><br/>Duplicated properties are not allowed. Spaces, " or ' are also not allowed.</td>
</tr>
<tr>
<td title="Value">Value</td>
<td>Value of the attribute.</td>
<td></td>
<td></td>
<td>You can type the value directly or write expressions using the Expression Editor.<br/><br/>If the Value is empty, the corresponding HTML tag is created as property="property". For example, the nowrap property does not require a value, therefore nowrap="nowrap" is added.</td>
</tr>
</tbody>
</table>

## Events

<table markdown="1">
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Mandatory</th>
<th>Observations</th>
</tr>
</thead>
<tbody>
<tr>
<td title="OnSort">On Sort</td>
<td>Screen action to be executed to sort the table.</td>
<td></td>
<td></td>
</tr>
<tr>
<td title="Transition">Transition</td>
<td>Transition effect applied when navigating to another screen.</td>
<td></td>
<td>By default defined at module level.</td>
</tr>
<tr>
<td title="EventName">Event</td>
<td>JavaScript or custom event to be handled.</td>
<td></td>
<td></td>
</tr>
<tr>
<td title="Handler">Handler</td>
<td>JavaScript event handler.</td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

## Runtime properties

<table markdown="1">
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Read Only</th>
<th>Type</th>
<th>Observations</th>
</tr>
</thead>
<tbody>
<tr>
<td>Id</td>
<td>Identifies the widget instance at runtime (HTML 'id' attribute). You can use it in JavaScript and Extended Properties.</td>
<td>Yes</td>
<td>Text</td>
<td></td>
</tr>
</tbody>
</table>

## Accessibility – WCAG 2.2 AA compliance {#accessibility}

From Platform Server 11.43.0, [enable built-in WCAG 2.2 AA compliance](../../../building-apps/ui/accessibility/intro.md#enable-widgets) to ensure this widget complies with WCAG 2.2 AA accessibility standards. See the usage details below. If you customize the widget, validate your implementation to confirm it still meets accessibility requirements.

### Add an accessible caption to the table

To meet WCAG 1.3.1 (Info and Relationships), you can supply an accessible caption for the Table. When present, the widget renders it as a `<caption>` element as the first child of the `<table>`, so screen readers announce it when the user navigates onto the table.

1. In **Service Studio**, in the **Widget Tree**, select the **Table** widget.
1. In the **Properties** pane, locate **Extended Properties** and add a new entry:

    * **Name**: `table-caption`
    * **Value**: the caption text (for example, `"Employees"`)

if you keep the WCAG 2.2 configuration disabled, or the value is empty or whitespace-only, no `<caption>` element is rendered.

### Override the default `role="grid"` with native table semantics

By default, the Table widget renders with `role="grid"`. Some screen readers (NVDA, JAWS) use different navigation modes for `role="grid"` versus a native `<table>`. To restore native table semantics for WCAG 4.1.2 (Name, Role, Value), set the following extended property.

1. In **Service Studio**, in the **Widget Tree**, select the **Table** widget.
1. In the **Properties** pane, locate **Extended Properties** and add a new entry:

    * **Name**: `table-role`
    * **Value**: `table` (case-sensitive) — the widget omits the `role` attribute, exposing native `<table>` semantics.

Use `grid` (or omit the extended property) to keep the default `role="grid"`. Any other value also falls back to `grid`. This property is honored only when the WCAG 2.2 configuration is enabled, so existing apps see no behavioral change.
