---
summary: OutSystems 11 (O11) unused screen action warning, identify unreferenced actions and remove unnecessary screen logic.
locale: en-us
guid: f5a9f990-3540-4ad7-8623-ca43a8cbf201
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Best Practices
  - Refactoring
  - Technical Debt
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - unblock
topic:
  - remove-unused-action
---

# Unused Action Warning

Message
:   `<Action> action is never used in <Screen>. Consider deleting it.`

Cause
:   You have a Screen Action that is not being used in a Screen.

Recommendation
:   Check whether the screen action is really necessary and if not, delete it from your screen.
