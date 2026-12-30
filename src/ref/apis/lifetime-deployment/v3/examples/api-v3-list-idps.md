---
summary: This article details listing and filtering identity providers in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: 9a3d14e9-3a14-4edf-b929-69ae147a4e11
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Deploy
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
  - list-idps-api-v3
isautopublish: true
---

# List and filter identity providers using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes how to list the **identity providers** configured in your infrastructure. Call the API method that lists identity providers whose name contains "Corporate" and whose type is `OIDC`:

Request: `GET /lifetimeapi/rest/v3/identity-providers/?nameContains=Corporate&type=OIDC`

Response body:

```javascript
{
  "results": [
    {
      "key": "idp-7Hs2",
      "name": "Corporate Entra ID",
      "type": "OIDC",
      "isActive": true
    }
  ],
  "page": {
    "limit": 20,
    "offset": 0,
    "nextPageOffset": null,
    "totalResults": 1,
    "totalPages": 1
  }
}
```

For further details, refer to [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#get-/identity-providers/).

## Related resources {#related-resources}

* [Configuring LifeTime authentication](../../../../../manage-platform-app-lifecycle/manage-it-teams/external-idp/external-idp-lifetime.md)
