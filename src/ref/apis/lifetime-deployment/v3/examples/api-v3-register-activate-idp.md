---
summary: This article details registering and activating an external identity provider in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: 37b33779-d1bb-4160-9648-8f6aa6bfb26c
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Authentication
  - Deploy
  - External Authentication
  - IdP
  - Lifecycle
  - OIDC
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
  - register-activate-idp-api-v3
isautopublish: true
---

# Register and activate an identity provider using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes the steps to register and activate an external identity provider using API calls:

1. Register the **identity provider**.

1. Test the **configuration**.

1. Activate the **identity provider**, providing the **client secret**.

<div class="warning" markdown="1">

Activating an identity provider changes how users sign in to your infrastructure. Add a [local administrator](../../../../../manage-platform-app-lifecycle/manage-it-teams/external-idp/external-idp-lifetime.md#adding-a-local-administrator) before activating, so you retain access if the provider is misconfigured. Activating without a local administrator returns `403 Forbidden`.

</div>

## 1. Register the identity provider

Call the API method that creates an identity provider. This call takes the provider's configuration without the client secret. As with the [LifeTime console](../../../../../manage-platform-app-lifecycle/manage-it-teams/external-idp/external-idp-lifetime.md), the client secret is entered later, when you activate the provider.

Request: `POST /lifetimeapi/rest/v3/identity-providers/`

Request body:

```javascript
{
  "name": "Corporate Entra ID",
  "type": "OIDC",
  "configurationURL": "https://login.microsoftonline.com/<tenant>/v2.0/.well-known/openid-configuration",
  "clientId": "a1b2c3d4-...",
  "scopes": ["openid", "profile", "email"],
  "claims": {
    "usernameClaim": "preferred_username",
    "nameClaim": "name",
    "emailClaim": "email"
  }
}
```

The response body contains the created identity provider, including its generated key.

Response body:

```javascript
{
  "key": "idp-7Hs2",
  "name": "Corporate Entra ID",
  "type": "OIDC",
  "isActive": false
}
```

Take note of the key to use in the next steps:

Identity provider key: **idp-7Hs2**

## 2. Test the configuration

Call the API method that validates the identity provider's configuration. This call reaches the provider's discovery URL and checks the configuration, it doesn't change state and doesn't take a request body:

Request: `POST /lifetimeapi/rest/v3/identity-providers/idp-7Hs2/test/`

The response confirms the configuration is valid.

## 3. Activate the identity provider

Call the API method that activates the identity provider. This is the only call that takes the client secret, the secret isn't part of the provider's stored configuration and isn't returned by any other call:

Request: `POST /lifetimeapi/rest/v3/identity-providers/idp-7Hs2/activate/`

Request body:

```javascript
{
  "secret": "your-client-secret"
}
```

This identity provider becomes the active one for your infrastructure.

<div class="info" markdown="1">

Activating an identity provider doesn't clear existing users' local passwords. [Clear IT users' local passwords](../../../../../manage-platform-app-lifecycle/manage-it-teams/external-idp/external-idp-lifetime.md#clearing-built-in-password-credentials) after activation, so they authenticate only through the provider. **Keep the local administrator's password intact.**

You can clear passwords through the LifeTime console or the **User** endpoints of the [LifeTime API v2](../../../auto/lifetime-deployment-api-v2.final.md#swagger--summary-tags).

</div>

## Related resources {#related-resources}

* [Revert to built-in authentication using the LifeTime API v3](api-v3-revert-builtin-auth.md)

* [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#swagger--summary-tags)
