---
summary: OutSystems 11 (O11) LifeTime API v2 enables management of applications, environments, deployments, and user roles.
tags:
  - Deploy
  - IT Roles
  - IT Teams
  - IT Users
  - Lifecycle
  - REST
  - Roles
locale: en-us
guid: 8ebd5215-2960-4071-8a9c-83fe39674ee0
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/design/eFWRZ0nZhm5J5ibmKMak49/Reference?node-id=609-507
audience:
  - Platform administrator
  - Developer
  - Tech lead
  - Architect
outsystems-tools:
  - lifetime
  - service center
coverage-type:
  - remember
topic:
  - lifetime-api-v2-reference
api-render: true
isautopublish: true
---

# LifeTime API v2

<div class="info" markdown="1">

See the new [LifeTime API v3](lifetime-deployment-api-v3.md), available from LifeTime version 11.37.0.

</div>

The LifeTime API v2 allows you to manage applications, modules, environments, deployments, users, teams, roles, and deployment zones of your OutSystems infrastructure.

Refer to [LifeTime API v2 examples](../lifetime-deployment/v2/api-use-cases.md) to learn how to perform common tasks using the LifeTime API v2.

For general LifeTime API behavior, permissions, and authentication, refer to [LifeTime API](../lifetime-deployment/intro.md).

You can download the Swagger file for the LifeTime API v2 from the download page of LifeTime Management Console binaries, available from LifeTime version 11.5.0. Follow these steps:

1. Go to the [Downloads area](https://www.outsystems.com/Downloads/search/LifeTime/11/).

1. Select your LifeTime version.

1. Download the Swagger file for LifeTime API v2.

![Screenshot of the LifeTime API v2 downloads page with links to download Swagger file](images/lifetime-api-v2-downloads-lt.png "LifeTime API v2 Downloads")

## Summary {#swagger--summary-tags}

The LifeTime API v2 is available through your LifeTime environment, with the API base URL determined by your LifeTime environment's domain. For instance, if your LifeTime address is `example-lt.example.com/lifetime`, then the LifeTime API v2 base URL is `example-lt.example.com/lifetimeapi/rest/v2`.

You can also find and test [LifeTime API v2 in Postman](https://www.postman.com/outsystems-official).

Base URL
:    `<lifetime-domain>/lifetimeapi/rest/v2`

Version
:    v2

Scheme
:   https

<style>
#b3-b4-b1-InjectHTMLWrapper {height: auto!important}
.image-zoom div div{height: auto!important}
</style>

<rapi-doc spec-url = 'resources/lifetime-api.json'  theme = 'light' nav-bg-color = '#fff' show-header = 'false'  show-info = 'false'  allow-authentication ='false'  allow-server-selection = 'false'  allow-api-list-style-selection ='false' render-style = 'view' layout = 'column' show-method-in-nav-bar = 'as-plain-text' use-path-in-nav-bar = 'true' allow-spec-file-download = 'true' show-side-nav = 'true' allow-try='false' regular-font = 'NotoSans' primary-color = '#242320' bg-color = '#fff' text-color = '#4D4D49' mono-font = 'monospace' allow-schema-description-expand-toggle = 'false' schema-style = 'tree' schema-description-expanded = 'true' default-schema-tab = 'schema'>
</rapi-doc>
