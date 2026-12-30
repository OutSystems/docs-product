---
summary: Learn what changes when you migrate applications, environments, and modules integrations from LifeTime API v2 to v3.
locale: en-us
guid: 72c23b0a-6025-4473-bb87-e54e0e89d585
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
tags:
  - Deploy
  - Pagination
  - Refactoring
  - REST
  - Testing
  - Web services
audience:
  - Developer
  - Platform administrator
  - Tech lead
  - Architect
outsystems-tools:
  - lifetime
coverage-type:
  - remember
  - apply
topic:
  - migrate-lifetime-api-v2-v3
isautopublish: true
---

# Migrate from LifeTime API v2 to v3

<div class="info" markdown="1">

The current endpoints of LifeTime API v3 are in Beta. Endpoint behavior, including request parameters and response formats, might change before General Availability (GA). For more information about Beta features, refer to [OutSystems product releases](https://success.outsystems.com/support/release_notes/outsystems_product_releases/#beta).

</div>

[LifeTime API v3](../../auto/lifetime-deployment-api-v3.md) covers the applications, environments, and modules domains. It runs alongside [LifeTime API v2](../../auto/lifetime-deployment-api-v2.final.md), which you should keep using for the domains that aren't available in v3 yet - teams, templates, users, roles, and deployments domain.

[Authentication](../rest-api-authentication.md) works the same way in both versions, thus you can use the same service accounts to authenticate v2 and v3 requests.

This page covers the main changes between the two API versions, and guides you through the migration of your existing v2 integrations to v3.

<div class="info" markdown="1">

This page is for developers and integration engineers migrating an existing LifeTime API v2 integration to v3. It assumes familiarity with the LifeTime API, its authentication method, and your current v2 implementation.

</div>

## Main differences from v2 {#differences}

The table below shows the main differences you must account for when migrating your LifeTime API v2 endpoints to v3. For endpoint-specific changes, refer to [Domain-specific changes](#domain-changes).

| What changed | LifeTime API v2 | LifeTime API v3 |
| :-: | :-: | :-: |
| Base URL | `<lifetime-domain>/lifetimeapi/rest/v2/` | `<lifetime-domain>/lifetimeapi/rest/v3/` |
| Pagination | Returns every result in one response | List endpoints return a paginated array (*) |
| Query parameters and response field naming | PascalCase (`IncludeModules`) | camelCase (`includeModules`) |
| Error response | No consistency across endpoints | All endpoints use a standardized error payload |

(*) Every list endpoint returns a paginated `results` array and a `page` object:

    ```javascript
    {
      "results": [ ... ],
      "page": {
        "limit": 20,
        "offset": 0,
        "nextPageOffset": 20,
        "totalResults": 150,
        "totalPages": 8
      }
    }
    ```

To read every page, request successive pages with `offset`, and stop when `nextPageOffset` is `null`. Alternatively, use `totalResults` or `totalPages` to size the loop.

## Domain-specific changes {#domain-changes}

### Applications {#applications}

The following table lists the main changes to **application** endpoints:

| v2 endpoint | v3 endpoint | Change | Notes |
| :-: | :-: | :-: | :-: |
| `GET /applications/` | `GET /applications/` | Refactored | Adds pagination and filtering; parameters are camelCase. |
| `POST /environments/{environmentKey}/applications/` | `POST /applications/` | Moved | Creates the application directly, `environmentKey` is optional in the request body; requires `teamKey`, `templateKey`, `name`, and `color`. (*) |
| `GET /applications/{applicationKey}/versions/` | `GET /applications/{applicationKey}/versions/` | Refactored | Adds pagination (`limit`, `offset`). |

<div class="info" markdown="1">

(*) You must obtain `teamKey` and `templateKey` using [LifeTime API v2](../../auto/lifetime-deployment-api-v2.final.md), as teams and templates are not yet available in LifeTime API v3.

</div>

### Environments {#environments}

The following table lists the main changes to **environment** endpoints:

| v2 endpoint | v3 endpoint | Change | Notes |
| :-: | :-: | :-: | :-: |
| `GET /environments/{environmentKey}/` | `GET /environments/{environmentKey}/` | Refactored | Response fields are camelCase. |
| `PUT /environments/{environmentKey}/maintenancemode` | `PATCH /environments/{environmentKey}/configurations/` | Restructured | Uses a JSON Patch request on the configurations resource instead of a dedicated endpoint. |

### Modules {#modules}

**Modules** are now a dedicated resource in v3 (`GET /modules/`), instead of being nested inside an application's environment status as in v2 (`ModuleStatusInEnvs`).

## Migration checklist {#migration-checklist}

Follow these steps to migrate your integration:

1. Identify every v2 call for applications, environments, and modules in your code.

1. Update query parameter names from PascalCase to camelCase.

1. Add pagination handling.

    Loop while `nextPageOffset` isn't `null`.

1. Update response parsing to read the `results` array and camelCase fields.

1. Move application creation to `POST /applications/`.

    Get `teamKey` and `templateKey` from LifeTime API v2 in the meantime.

1. Replace maintenance-mode calls with a JSON Patch request on `PATCH /environments/{environmentKey}/configurations/`.

1. Test the full flow in a non-production environment before switching your production integrations.

For worked examples, refer to [LifeTime API v3 examples](api-v3-use-cases.md).
