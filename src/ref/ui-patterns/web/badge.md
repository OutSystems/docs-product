---
tags:
  - CSS
  - Front-End
  - Layouts
  - Traditional Web
  - UI
  - UI Patterns
summary: Explore the layout, classes, and advanced customization of the Badge UI Pattern in OutSystems 11 (O11).
locale: en-us
guid: f677e159-79fd-4270-adad-fc16e1c49bf4
app_type: traditional web apps
platform-version: o11
figma: https://www.figma.com/file/eFWRZ0nZhm5J5ibmKMak49/Reference?node-id=615:383
audience:
  - Front-end developer
  - Developer
outsystems-tools:
  - service studio
coverage-type:
  - remember
topic:
  - badge-reference
---

# Badge Reference

<div class="info" markdown="1">

Applies only to Traditional Web Apps.

</div>

## Layout and classes

![Diagram showing the layout and classes of the Badge UI Pattern](images/badge-2-diag.png "Badge Layout Diagram")

## Advanced use case

### Use a transparent Badge pattern with a border

![Screenshot demonstrating the use of a transparent Badge pattern with a border](images/badge-5-ss.png "Transparent Badge with Border")

1. On the **Properties** tab, set the **Color** to transparent (`Entities.Color.Transparent`).

1. In the ExtendedClass property, set the text color and the border size of the badge.

    ![Screenshot showing how to set the text color and border size in the Badge's ExtendedClass property](images/badge-4-ss.png "Badge Properties Configuration")
