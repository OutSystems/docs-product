---
summary: 'Unsafe client-side call warning in OutSystems 11 (O11): call unsafe actions, such as Xsl_Transform, from a Server Action instead.'
helpids: 30821
locale: en-us
guid: cb1486fb-1061-472f-9b11-3018831a50bc
topic:
app_type: mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Extensions
  - Front-End
  - Logic
  - Security
  - Troubleshooting
audience:
  - Front-end developer
  - Developer
outsystems-tools:
  - service studio
coverage-type:
  - unblock
isautopublish: true
---

# Unsafe client-side call warning

Message
:   `Calling Xsl_Transform from the client side is inherently insecure, because end users can call it with unauthorized modifications. Call Xsl_Transform from a Server Action and build its inputs on the server.`

Cause
:   A Client Action or other client-side logic calls a built-in or system Action that is unsafe to run with inputs that an end user controls. Client-side code runs in the browser, so an attacker can modify it, and every input of the call, including literal values, is under the attacker's control.

:   The warning is shown on the **Run Server Action** node, whatever values the call uses for its inputs. It applies only to the **Xsl_Transform** action from the Xml extension. The warning shows the name of the action that triggers it.

Recommendation
:   Create a Server Action that calls the action, and call this Server Action from the client-side logic. Build the inputs of the action inside the Server Action, and don't pass them from the client. Validate any data that the client sends before you use it. For more information about client-side risks, refer to [Client-side security](../../../security/ext-rd-reactive-security-best-practices/ext-rd-reactive-security-best-practices.md#client-side-security).

Keep the following in mind
:

    * Moving the call into a Server Action removes this warning, but doesn't make the call safe. Service Studio checks only where the call is, not what the call receives.
    * You must review how the Server Action that contains the call gets its inputs, and build them inside that Server Action. If that Server Action passes through values that the client-side logic sends, an attacker still controls them
    * For the **Xsl_Transform** action, the [XSLT injection warning](xslt-injection-warning.md) is independent of this warning and can also apply.
