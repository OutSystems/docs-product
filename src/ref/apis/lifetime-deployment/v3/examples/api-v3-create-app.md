---
summary: This article details creating an application directly, without an environment context, in OutSystems 11 (O11) using the LifeTime API v3.
locale: en-us
guid: 3162d2d9-1f76-4f62-a430-e5e6a0b90d14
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
  - create-application-api-v3
isautopublish: true
---

# Create an application using the LifeTime API v3

<div class="info" markdown="1">

The [LifeTime API v3](../../../auto/lifetime-deployment-api-v3.md) endpoints used in this example are in Beta.

</div>

This example describes the steps to create an application using API calls:

1. Get the **environment key** of the environment where you want to create the application.

1. Get the **team key** of the team that owns the application. For this, use the LifeTime API v2, as no LifeTime API v3 endpoint is available yet for teams.

1. Get the **template key** of the application template to use in that environment. For this, use the LifeTime API v2, as no LifeTime API v3 endpoint is available yet for templates.

1. Create the **application** using the keys obtained in the previous steps.

Check below for the example API call (request and response) for each step.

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

Take note of the key to use in the next steps:

Environment key: **env-dev-9f3a**

## 2. Get the team key

LifeTime API v3 has no Teams endpoint yet, so use the LifeTime API v2:

Request: `GET /lifetimeapi/rest/v2/teams/`

Response body:

```javascript
[
  {
    "Key": "team-platform-77c1",
    "Name": "Platform"
  }
  {
    "Key": "team-consoles-56d3",
    "Name": "Consoles"
  }
  {...}
]
```

Take note of the key to use in the next step:

Team key: **team-platform-77c1**

## 3. Get the template key

LifeTime API v3 has no Templates endpoint yet, so use the LifeTime API v2, scoped to the environment obtained in step 1:

Request: `GET /lifetimeapi/rest/v2/environments/env-dev-9f3a/templates/`

Response body:

```javascript
[
  {
    "Key": "tpl-reactiveweb-01",
    "Name": "Reactive Web"
  }
  {
    "Key": "tpl-mobile-01",
    "Name": "Mobile"
  }
  {...}
]
```

Take note of the key to use in the next step:

Template key: **tpl-reactiveweb-01**

## 4. Create the application

Call the API method that creates the new application, using the environment, template, and team keys obtained in the previous steps:

Request: `POST /lifetimeapi/rest/v3/applications/`

Request body:

```javascript
{
  "environmentKey": "env-dev-9f3a",
  "templateKey": "tpl-reactiveweb-01",
  "teamKey": "team-platform-77c1",
  "name": "NewDashboard",
  "description": "New analytics dashboard",
  "color": "#0066CC"
}
```

If the operation is successful, the response body contains the created application.

Response body:

```javascript
{
  "key": "app-010",
  "name": "NewDashboard",
  "kind": "WebResponsive",
  "team": "Platform"
}
```

If the operation isn't successful, the response body contains the error information. See the [method's reference](../../../auto/lifetime-deployment-api-v3.md#post-/applications/) for details on the possible errors.

## Related resources {#related-resources}

* [LifeTime API v3 reference](../../../auto/lifetime-deployment-api-v3.md#swagger--summary-tags)
