---
summary: Learn how to resolve the "Invalid Username or Password Error" in OutSystems 11 (O11) when exceeding 128 characters in REST API properties.
locale: en-us
guid: 7b4eaa43-6615-4829-8e22-b7df71e4f887
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Authentication
  - REST
  - Troubleshooting
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - unblock
topic:
  - fix-rest-auth-length
---

# Invalid Username or Password Error

The `Invalid (<property name>)` error is issued in the following situation:

* `(<property name>) cannot have more than 128 characters`

    `<property name>` is either the Username or the Password property in the Basic Authentication group of the REST API properties. These cannot be longer than 128 characters.

    Change the username or password or consider using other type of authentication.
