---
summary: 'XSLT injection warning in OutSystems 11 (O11): use a literal stylesheet with Xsl_Transform to keep untrusted code off the server.'
helpids: 30820
locale: en-us
guid: bf5a1d34-67c6-48b2-a727-99843eca8033
topic:
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - OWASP
  - Security
  - Troubleshooting
audience:
  - Developer
outsystems-tools:
  - service studio
coverage-type:
  - unblock
isautopublish: true
---

# XSLT injection warning

Message
:   `Ensure the Xsl stylesheet passed to Xsl_Transform isn't built from user input or other untrusted data, since stylesheets can execute privileged actions, up to running code on the server.`

Cause
:   The **Xsl** input parameter of the **Xsl_Transform** action from the Xml extension might be unsafe. **Xsl_Transform** runs `msxsl:script` blocks found in the stylesheet on the server. If an attacker controls part of the stylesheet, they can run code on the server.

This warning is shown when at least one part of the **Xsl** expression is possibly unsafe on its own. Safe parts include the following:

* A hardcoded literal.
* A value converted to text with `IntegerToText()`, `LongIntegerToText()`, `DecimalToText()`, `BooleanToText()`, or `TimeToText()`.

Other [data conversion functions](<../../lang/auto/builtinfunction-data-conversion.md>) that return text, such as `DateToText()`, `DateTimeToText()`, and `IdentifierToText()`, trigger the warning.

The warning applies in any context, for example in a Server Action or a Client Action. No encode function exists for stylesheets, so a stylesheet that comes from a variable, a Site Property, a Resource, or an Entity always triggers the warning.

Recommendation
:   Write the stylesheet as a literal in the **Xsl** input parameter. If the transformation depends on dynamic data, pass that data in the **Xml** input parameter and read it from the stylesheet, instead of inserting it into the stylesheet.

Keep the following in mind
:

    * Only the **Xsl** input parameter triggers this warning. Values passed in the **Xml** input parameter don't.
    * Inserting a Text variable into a literal stylesheet triggers the warning. Inserting a value converted with `IntegerToText()` doesn't.
    * The warning is independent of the [unsafe client-side call warning](unsafe-client-side-call-warning.md). A Text variable passed as **Xsl** in a Client Action triggers both warnings.
