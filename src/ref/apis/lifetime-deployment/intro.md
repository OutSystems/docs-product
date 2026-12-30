---
summary: OutSystems 11 (O11) LifeTime API overview covers v2 and v3 capabilities, authentication, permissions, and migration from v2 to v3.
tags:
  - Authentication
  - Authorization
  - Deploy
  - IT Roles
  - IT Users
  - Lifecycle
  - REST
locale: en-us
guid: 5bf283cc-7025-4881-9493-fa316f755c16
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
  - understand
topic:
  - lifetime-api-overview
isautopublish: true
---

# LifeTime API

The LifeTime API is a REST API for managing applications, modules, environments, deployments, IT users, roles, and teams of your OutSystems infrastructure. It automates tasks you otherwise perform manually in the LifeTime console, such as deployments, environment management, and user administration.

To authenticate your API requests, follow the guidelines presented in [REST API authentication](rest-api-authentication.md).

Consider the following when using the LifeTime API:

* **Service Account permissions**: API operations are limited to the permissions associated with the [Service Account](rest-api-authentication.md#create) used to call them, as defined in LifeTime.

* **DB connection permissions**: For operations on DB connections, permissions are defined at the environment level. For more information, refer to [Allow Integrations With External Databases](https://success.outsystems.com/documentation/11/managing_outsystems_platform_and_application_lifecycle/manage_it_users/allow_integrations_with_external_databases/).

* **UI-only scenarios**: While the LifeTime UI and API deal with the same concepts, some scenarios might still be supported only through the UI, such as service accounts management.

The LifeTime API is available in the following versions:

* [LifeTime API v2](../auto/lifetime-deployment-api-v2.final.md): Current stable version. Covers applications, modules, environments, deployments, users, teams, roles, and deployment zones.
* [LifeTime API v3](../auto/lifetime-deployment-api-v3.md): New version that modernizes the API with pagination, filtering, and consistent response and error formats. Covers applications, environments, and modules, and adds identity providers management. Refer to [Migrate from LifeTime API v2 to v3](v3/migrate-v2-to-v3.md) for guidance on the migration.

    <div class="info" markdown="1">

    The current endpoints of LifeTime API v3 are in Beta. Endpoint behavior, including request parameters and response formats, might change before General Availability (GA). For more information about Beta features, refer to [OutSystems product releases](https://success.outsystems.com/support/release_notes/outsystems_product_releases/#beta).

    </div>

<div class="warning" markdown="1">

[LifeTime API v1](../auto/lifetime-deployment-api-v1.final.md) has been deprecated since February 2021 and was removed in LifeTime 11.26.0. Depending on your use case, use [LifeTime API v2](../auto/lifetime-deployment-api-v2.final.md) or [LifeTime API v3](../auto/lifetime-deployment-api-v3.md) instead.

</div>
