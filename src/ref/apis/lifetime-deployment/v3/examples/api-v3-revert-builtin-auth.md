---
summary: This article details reverting to built-in authentication in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: 308baa1b-6cfc-4f84-bb19-9eae454d4090
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Authentication
  - Deploy
  - External Authentication
  - IdP
  - Infrastructure
  - IT Users
  - REST
audience:
  - Developer
  - Platform administrator
  - Tech lead
outsystems-tools:
  - lifetime
coverage-type:
  - remember
  - apply
topic:
  - revert-builtin-auth-api-v3
isautopublish: true
---

# Revert to built-in authentication using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes how to revert your infrastructure to built-in authentication.

<div class="info" markdown="1">

Keep a [local administrator](../../../../../manage-platform-app-lifecycle/manage-it-teams/external-idp/external-idp-lifetime.md#adding-a-local-administrator) account so you can also revert through the LifeTime console if needed.

</div>

Call the API method that activates the identity provider, using the reserved key `builtin`:

Request: `POST /lifetimeapi/rest/v3/identity-providers/builtin/activate/`

If the operation is successful, your infrastructure authenticates IT users with the built-in mechanism, and any previously active identity provider is deactivated.

<div class="info" markdown="1">

Only one authentication mechanism is active at a time. Activating `builtin` deactivates the currently active identity provider. Refer to [Deactivating the external identity provider](../../../../../manage-platform-app-lifecycle/manage-it-teams/external-idp/external-idp-lifetime.md#deactivating-the-external-identity-provider) for further details.

</div>

For further details, refer to [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#swagger--summary-tags).
