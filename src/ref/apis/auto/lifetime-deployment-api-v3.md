---
summary: OutSystems 11 (O11) LifeTime API v3 is a REST API for managing identity providers, applications, environments, and modules in your infrastructure.
tags:
  - Deploy
  - IdP
  - Lifecycle
  - Pagination
  - REST
  - Web services
locale: en-us
guid: 5d337066-09ef-4fa3-9c56-5a7b92a48619
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
audience:
  - Platform administrator
  - Developer
  - Tech lead
  - Architect
outsystems-tools:
  - lifetime
coverage-type:
  - remember
topic:
  - lifetime-api-v3-reference
isautopublish: true
---

# LifeTime API v3

<div class="info" markdown="1">

The current endpoints of LifeTime API v3 are in Beta. Endpoint behavior, including request parameters and response formats, might change before General Availability (GA). For more information about Beta features, refer to [OutSystems product releases](https://success.outsystems.com/support/release_notes/outsystems_product_releases/#beta).

</div>

LifeTime API v3 modernizes and adds new capabilities to the existing [LifeTime API v2](lifetime-deployment-api-v2.final.md). This REST API version adds pagination and filtering capabilities, and consistent output format and error payload, following OpenAPI 3 specification.

Available from **LifeTime version 11.37.0**, LifeTime API v3 includes:

* Modernized **application**, **environment**, and **module** endpoints
* New **identity providers** capability

Future releases will include the remaining domains covered by LifeTime API v2, and keep extending its functionality.

<div class="info" markdown="1">

[LifeTime API v2](lifetime-deployment-api-v2.final.md) remains available, so you can migrate to this new version at your own pace. Refer to [Migrate from LifeTime API v2 to v3](../lifetime-deployment/v3/migrate-v2-to-v3.md) for guidance on the migration.

</div>

Refer to [LifeTime API v3 examples](../lifetime-deployment/v3/api-v3-use-cases.md) to learn how to perform common tasks using the LifeTime API v3.

For general LifeTime API behavior, permissions, and authentication, refer to [LifeTime API](../lifetime-deployment/intro.md).

[Download here the Swagger file](resources/lifetime-api-v3.json) for the LifeTime API v3.

## Summary {#swagger--summary-tags}

The LifeTime API v3 is available through your LifeTime environment, with the API base URL determined by your LifeTime environment's domain. For instance, if your LifeTime address is `example-lt.example.com/lifetime`, then the LifeTime API v3 base URL is `example-lt.example.com/lifetimeapi/rest/v3`.

Base URL
:    `<lifetime-domain>/lifetimeapi/rest/v3`

Version
:    v3

Scheme
:   https

<style>
#b3-b4-b1-InjectHTMLWrapper {height: auto!important}
.image-zoom div div{height: auto!important}
</style>

<!-- TODO: Confirm the final version of the LifeTime API v3 swagger, lifetime-api-v3.json. -->
<rapi-doc spec-url = 'resources/lifetime-api-v3.json'  theme = 'light' nav-bg-color = '#fff' show-header = 'false'  show-info = 'false'  allow-authentication ='false'  allow-server-selection = 'false'  allow-api-list-style-selection ='false' render-style = 'view' layout = 'column' show-method-in-nav-bar = 'as-plain-text' use-path-in-nav-bar = 'true' allow-spec-file-download = 'true' show-side-nav = 'true' allow-try='false' regular-font = 'NotoSans' primary-color = '#242320' bg-color = '#fff' text-color = '#4D4D49' mono-font = 'monospace' allow-schema-description-expand-toggle = 'false' schema-style = 'tree' schema-description-expanded = 'true' default-schema-tab = 'schema'>
</rapi-doc>
