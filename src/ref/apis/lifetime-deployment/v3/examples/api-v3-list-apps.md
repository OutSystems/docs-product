---
summary: This article details listing and paginating through applications in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: b7dd0f5c-0cf4-4da9-826a-5c2cbc4b6cb4
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - JavaScript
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
  - list-applications-api-v3
isautopublish: true
---

# List applications using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes how to list the **applications** in your infrastructure, using pagination to browse through the results. Call the API method that returns a paginated list of applications, sorted by name:

Request: `GET /lifetimeapi/rest/v3/applications/?limit=25&offset=0&sort=name`

Response body:

```javascript
{
  "results": [
    {
      "key": "app-001",
      "name": "Dashboard",
      "kind": "WebResponsive",
      "team": "Platform"
    },
    {...}
  ],
  "page": {
    "limit": 25,
    "offset": 0,
    "nextPageOffset": 25,
    "totalResults": 150,
    "totalPages": 6
  }
}
```

The applications are returned in the `results` list, and the `page` object describes the current page:

* `limit`: the maximum number of applications returned on this page.
* `offset`: the number of applications skipped before this page.
* `nextPageOffset`: the `offset` value to use to retrieve the next page. It's `null` on the last page.
* `totalResults`: the total number of applications that match the request.
* `totalPages`: the total number of pages available.

To retrieve all applications, repeat the request using `nextPageOffset` as the next `offset`, and stop when `nextPageOffset` is `null`. The following JavaScript example iterates through every page until `nextPageOffset` is `null`:

```javascript
const BASE_V3 = "https://mycompany.outsystems.dev/lifetimeapi/rest/v3";
const headers = { Authorization: `Bearer ${process.env.LT_TOKEN}` };

async function listAllApps() {
  let allApps = [];
  let offset = 0;
  while (offset !== null) {
    const response = await fetch(
      `${BASE_V3}/applications/?limit=50&offset=${offset}`,
      { headers }
    );
    const data = await response.json();
    allApps = allApps.concat(data.results);
    offset = data.page.nextPageOffset;
  }
  console.log("Total applications:", allApps.length);
}

listAllApps();
```

For further details, refer to [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#swagger--summary-tags).
