---
summary: This article details setting an environment's maintenance mode in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: 49f3b8c3-57e7-4ff8-8065-69823cf678dd
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Deploy
  - Lifecycle
  - REST
audience:
  - Developer
  - Platform administrator
outsystems-tools:
  - lifetime
coverage-type:
  - remember
  - apply
topic:
  - set-env-maintenance-mode-api-v3
isautopublish: true
---

# Set an environment's maintenance mode using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes the steps to set an [environment's maintenance mode](../../../../../manage-platform-app-lifecycle/maintenance-mode.md) using API calls:

1. Get the **environment key** of the environment whose maintenance mode you want to change.

1. Set the environment's **maintenance mode**.

## 1. Get the environment key

Call the API method that lists environments:

Request: `GET /lifetimeapi/rest/v3/environments/?limit=50`

Response body:

```javascript
{
  "results": [
    {
      "key": "env-dev-9f3a",
      "name": "Development",
      "environmentType": "Development"
    }
  ],
  "page": {
    "limit": 50,
    "offset": 0,
    "nextPageOffset": null,
    "totalResults": 1,
    "totalPages": 1
  }
}
```

Take note of the key to use in the next step:

Environment key: **env-dev-9f3a**

## 2. Set the maintenance mode

Call the API method that updates the environment configurations. This method covers several configurations, so identify the values to change in the `path` fields of the request body. In this case, set the `/maintenanceModeSetting/isMaintenanceModeEnabled` to `true` and use the `/maintenanceModeSetting/reason` to provide the reason, which is mandatory for the operation:

Request: `PATCH /lifetimeapi/rest/v3/environments/env-dev-9f3a/configurations/`

Request body:

```javascript
[
  {
    "op": "replace",
    "path": "/maintenanceModeSetting/isMaintenanceModeEnabled",
    "value": true
  },
  { 
    "op": "replace",
    "path": "/maintenanceModeSetting/reason", 
    "value": "Scheduled upgrade" 
  }
]
```

If the operation is successful, the response body contains the updated environment configurations.

<div class="info" markdown="1">

Besides maintenance mode, this method also lets you update [CSP directives](../../../../../security/apply-content-security-policy.md). For further details, refer to [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#patch-/environments/-EnvironmentKey-/configurations/).

</div>
