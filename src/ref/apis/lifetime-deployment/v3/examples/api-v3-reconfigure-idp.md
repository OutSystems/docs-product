---
summary: LifeTime API v3 reconfigures an OutSystems 11 (O11) identity provider by replacing and testing its configuration, then activating the provider.
locale: en-us
guid: 900c43c1-7a60-4348-9f54-74da1a5bdf68
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Authentication
  - Deploy
  - External Authentication
  - IdP
  - OIDC
  - REST
  - Testing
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
  - reconfigure-idp-api-v3
isautopublish: true
---

# Reconfigure an identity provider using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes the steps to reconfigure an identity provider using API calls:

1. Get the **identity provider** key.

1. Replace the **identity provider** configuration.

1. Test the new **configuration**.

1. Activate the **identity provider**, providing the **client secret**.

<div class="info" markdown="1">

The identity provider can't be active. To reconfigure an active identity provider, you need to deactivate it first, either by [reverting the infrastructure to built-in authentication](api-v3-revert-builtin-auth.md) or by [activating a different provider](api-v3-register-activate-idp.md).

</div>

## 1. Get the identity provider key

Get the key of the identity provider to reconfigure by [listing and filtering identity providers](api-v3-list-idps.md).

Take note of the key to use in the next step:

Identity provider key: **idp-7Hs2**

## 2. Replace the configuration

Call the API method that replaces the identity provider's stored configuration, identified by its key. This call doesn't take the client secret, and doesn't re-validate or re-apply the configuration:

Request: `PUT /lifetimeapi/rest/v3/identity-providers/idp-7Hs2/`

Request body:

```javascript
{
  "name": "Corporate Entra ID",
  "type": "OIDC",
  "configurationURL": "https://login.microsoftonline.com/<tenant>/v2.0/.well-known/openid-configuration",
  "clientId": "a1b2c3d4-...",
  "scopes": ["openid", "profile", "email", "offline_access"],
  "claims": {
    "usernameClaim": "preferred_username",
    "nameClaim": "name",
    "emailClaim": "email"
  }
}
```

The response body contains the updated configuration.

## 3. Test the new configuration

Call the API method that validates the identity provider's configuration:

Request: `POST /lifetimeapi/rest/v3/identity-providers/idp-7Hs2/test/`

The response confirms the new configuration is valid.

## 4. Activate the identity provider

Call the API method that activates the identity provider, providing the client secret:

Request: `POST /lifetimeapi/rest/v3/identity-providers/idp-7Hs2/activate/`

Request body:

```javascript
{
  "secret": "your-client-secret"
}
```

The identity provider is active with its new configuration.

## Related resources {#related-resources}

* [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#swagger--summary-tags)
