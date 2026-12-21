---
guid: 8e37e3c3-ac23-4827-aca8-edbb378a02d1
locale: en-us
app_type: traditional web apps
platform-version: o11
tags:
  - AI
  - Agentic
  - Entities
  - Programming Model
  - Refactoring
  - Roles
  - Traditional Web
audience:
  - Developer
  - Front-end developer
  - Tech lead
coverage-type:
  - understand
  - apply
  - evaluate
outsystems-tools:
  - service studio
topic:
  - convert-to-reactive
figma:
summary: How the conversion of Traditional Web Apps to Reactive Web Apps on OutSystems 11 (O11) works, and how to convert manually or with an AI agent.
isautopublish: true
---

# Convert OutSystems 11 Traditional Web to Reactive

Service Studio includes a conversion accelerator that automates transforming your Traditional modules into Reactive modules. The conversion recreates screens, web blocks, data structures, and logic, adapting them to Reactive patterns with minimal changes. This gives you more time to focus on details and improvements.

To convert a module, do the following:

1. Review the [decisions before the conversion](#before).

1. [Convert the module](#convert) manually or with an AI agent.

1. Follow the [next steps](#next-steps).

## How it works {#how-it-works}

Your original module remains untouched because the conversion works on a clone. When you publish the converted module, it's placed in Independent Modules. If you're converting multiple modules, Service Studio automatically adjusts references to point to the newly converted versions, as long as you convert producers before consumers.

<div class="info" markdown="1">

The conversion process adds information to the module description that references what Traditional module it was converted from.

For example, "Converted from HRPortal (aaaaaaa-bbbb-1111-c2c2-ddddddddddd). Remove this line when all consumers are converted."

This message allows conversions of consumers to automatically correct references to the Reactive version of the producer module. After you've completed the conversion of all modules, you can safely remove this message.

</div>

The conversion aims to match the original end-user experience as closely as possible. However, not all elements in the Traditional module are converted automatically. When this happens, unconverted elements are replaced with mock elements (actions with reminders or web blocks marked "to be fixed") so you know exactly what needs manual attention. For details on which elements convert and how, refer to [conversion mapping](conversion-mapping.md).

<div class="info" markdown="1">

If your migration strategy involves a significant UX redesign or architectural overhaul, consider building a new Reactive Web App from scratch rather than converting.

</div>

### OutSystemsReactiveMigration module {#migration-module}

**OutSystemsReactiveMigration** is a module that supports the conversion process. It contains the Reactive widgets, UI patterns, base themes, and code that replace their Traditional counterparts, ensuring converted applications behave correctly on the Reactive runtime. If the module isn't already in the environment, Service Studio prompts you to publish it when the conversion starts.

### Confirmation dialogs {#confirmation-dialogs}

During conversion, Service Studio may display dialogs asking for confirmation or direction in specific situations:

* **Convert to Reactive**: Confirms you want to begin the conversion.
* **OutSystemsReactiveMigration not found**: Prompts you to publish this required module if it's missing or outdated. This module is required for the conversion to move ahead. For more information, refer to the [OutSystemsReactiveMigration module section](#migration-module).
* **Producer module not converted**: Warns that Traditional producer modules haven't been converted yet. Refer to [Determine conversion order](convert-manually.md#dependencies).
* **Producer entities not converted**: Warns that entities are read-only or not public. Refer to [Entities](#entities) to understand the impact of proceeding.
* **Non-reusable Roles**: Warns that roles are not public. Refer to [Roles](#roles) to understand the impact of proceeding.

## Prerequisites {#prereq}

Before converting a Traditional Web module to Reactive, make sure you meet the following requirements:

* You have **Change and Deploy Applications** permission.

* You have **Add System Dependencies** permission if the **OutSystemsReactiveMigration** module isn't already in your environment or up to date.

Each conversion method has additional requirements. Refer to the prerequisites for [converting manually](convert-manually.md#prereq) and [converting with an AI agent](convert-with-ai-agent.md#prereq).

## Before the conversion {#before}

Before you start the conversion process with either method, there are some details about your app and modules you should consider.

### Decide which conversion type to use {#conversion-type}

Depending on the elements and dependencies in your module, consider converting it to a [service module](../reuse-and-refactor/convert-to-service.md) instead. This conversion type fits best if:

* The module has no interface elements.
* You can easily move the interface elements to another module.

### Entities {#entities}

You have two options for handling entities:

* **Keep entities in the Traditional module**: Make entities public with write access. The Reactive module consumes them from the original Traditional module, preserving your data.
* **Create new entities in the Reactive module**: If entities are read-only or not public, the conversion creates empty copies without your original data.

### Roles {#roles}

For the Reactive module to reference existing roles, those roles must be public. Otherwise, the conversion creates new copies of the roles in the Reactive module.

## Convert the module {#convert}

After you review these decisions, convert the module with one of the following methods:

* [Manual conversion](convert-manually.md): You run **Convert to Reactive** in Service Studio. Then you fix the errors, replace the mock elements, and validate security and behavior yourself.

* [AI-assisted conversion with OutSystems MCP](convert-with-ai-agent.md): An AI agent in your MCP host runs **Convert to Reactive** through the Service Studio MCP server and works through the same errors, warnings, and mock elements. The agent publishes the module and compares it with the Traditional app at runtime. You decide the items that need your input and sign off the result.

Both methods use the same conversion engine and leave the original module untouched.

## Next steps {#next-steps}

After you convert and test your modules, and when you no longer need the Traditional UI as a fallback, consider doing the following in your original Traditional module:

1. Remove the UI elements (screens, web blocks) from the original Traditional module.

1. Convert the Traditional module to a [service module](../reuse-and-refactor/convert-to-service.md) so it becomes a pure backend module.

Finally, plan your next improvements, considering how to take full advantage of Reactive module capabilities.

## Related resources {#related}

* [Best practices for reactive web security](../../security/ext-rd-reactive-security-best-practices/ext-rd-reactive-security-best-practices.md)

* [SEO for OutSystems Reactive Web apps vs Traditional Web apps](../seo/traditional-vs-reactive-seo.md)
