---
summary: This article details searching for applications by name, team, or type in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: 9a1f0f6e-0a90-4def-ae44-382429e54428
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Lifecycle
  - Pagination
  - REST
  - Sorting
  - Web services
audience:
  - Developer
  - Platform administrator
outsystems-tools:
  - lifetime
coverage-type:
  - remember
  - apply
topic:
  - search-applications-api-v3
isautopublish: true
---

# Search applications using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes how to search for **applications** whose name or team matches a given text, specifying a maximum of 50 rows to be returned in the response (default is 20). Call the API method that searches for applications whose name or team contains "Platform":

Request: `GET /lifetimeapi/rest/v3/applications/?nameOrTeamContains=Platform&limit=50`

Response body:

```javascript
{
  "results": [
    {
      "key": "app-001",
      "name": "PlatformDashboard",
      "kind": "WebResponsive",
      "team": "Platform"
    },
    {...}
  ],
  "page": {
    "limit": 50,
    "offset": 0,
    "totalResults": 3,
    "totalPages": 1
  }
}
```

In this example, the search returns the applications whose name or team contains **Platform**.

Combine `nameOrTeamContains` with the following parameters to further narrow the search or expand the response:

* `applicationType`: filter by application type, for example `WebResponsive` or `Mobile`.
* `applicationKeys`: filter by a comma-separated list of application keys.
* `environmentKeys`: filter by a comma-separated list of environment keys.
* `includeModules`: include the modules of each application in the response.
* `includeEnvStatus`: include the deployment status of each application in each environment in the response.
* `sort`: sort the results by name, for example `name` for ascending order or `-name` for descending order.

For further details, refer to [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#get-/applications/).
