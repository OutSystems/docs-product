---
summary: Learn how to authenticate REST API calls using service accounts and tokens in OutSystems 11 (O11).
tags:
  - Authentication
  - Authorization
  - REST
  - Security
locale: en-us
guid: 1f0c3b37-45b9-4a4d-b640-016dac5f5d6b
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/eFWRZ0nZhm5J5ibmKMak49/Reference?type=design&node-id=609%3A509&mode=design&t=Ix2yojgoXorQvo4C-1
audience:
  - Platform administrator
  - Developer
  - Tech lead
outsystems-tools:
  - lifetime
  - platform server
coverage-type:
  - remember
  - apply
topic:
  - authenticate-lifetime-api
  - create-service-account
  - rotate-service-account-token
isautopublish: true
---

# REST API authentication

To invoke the REST methods of [LifeTime API](intro.md) you need a dedicated type of account, called a **service account**.

A service account is a dedicated account created in LifeTime used in machine-to-machine interactions with OutSystems. Service accounts follow the same permission model of regular user accounts, using roles and teams to define access privileges.

After creating a service account, LifeTime provides you with an **authentication token** string that you need to include in all REST API requests. Each authentication token contains all the required information to authenticate a specific service account.

You can use the same service accounts to authenticate [LifeTime API v2](../auto/lifetime-deployment-api-v2.final.md) and [LifeTime API v3](../auto/lifetime-deployment-api-v3.md) requests.

From LifeTime 11.16.0 and Platform Server 11.18.0 onwards, service accounts can also be used in [Performance Monitoring API](<../performancemonitoring-api.md>).

## Security considerations {#security}

All REST API method calls are audited and can be traced back to the service account through the authorization token in the request. The logs can be viewed in LifeTime in the activity log of the service account.

Take the following security considerations into account when using OutSystems REST APIs:

* Authentication tokens are not stored in the platform, and consumers must store the authentication tokens securely. If a third-party gets access to an authentication token, it will have access to your infrastructure.
* All communication between API consumers and the API server must be done over HTTPS.
* Service Account tokens are valid for a duration of 6, 12, or 24 months, after which they become invalid.

The following sections show how to manage service accounts and tokens and how to authenticate REST API calls.

## Creating a service account {#create}

To create a service account in LifeTime, do the following:

1. In the LifeTime management console of your infrastructure, open the **User Management** tab and select the **Service Accounts** sub-menu.

    ![Screenshot of the LifeTime Service Accounts management console highlighting the 'New Service Account' button.](images/service-accounts-lt.png "LifeTime Service Accounts Management Console")

1. Select **New Service Account**.

1. Enter the service account username and description, select the desired role, select the duration for the token, and click the **Create** button.

    <div class="info" markdown="1">

    To connect ODC to your O11 infrastructure (using LifeTime 11.29.0 or later), set **Service account consumer** to **ODC** and paste the ODC organization ID from the ODC Portal infrastructure configuration page. For more information, refer to [Extending with ODC](https://www.outsystems.com/tk/redirect?g=6d794961-6191-4e75-a22d-45b8f8b411e3).

    </div>

    After creating the service account, you are provided with the authentication token that you must include in each REST API method call to authenticate the request.

    ![Blurred image of an authentication token provided by LifeTime after creating a service account.](images/auth-token-lt.png "Authentication Token Display")

    **Note**: As a security measure, the authentication token is only shown once. If you lose the token, you must generate a new one. In LifeTime 11.29.0 and later, the previous token remains valid for 24 hours after a new one is generated, giving you time to update your integrations. In earlier versions, the previous token is immediately revoked. For this overlap to also apply to Performance Monitoring API calls, the target environment must be running Platform Server 11.41.3 or later — on earlier versions, the previous token is revoked immediately at the Platform Server level.

## Authenticating REST API calls {#authenticate}

To authenticate each REST API method call you will need to provide the authentication token of an active service account. The token should be included as an additional HTTP header of the REST API request, according to the following format:

    Authorization: Bearer <authentication_token>

## Revoking an authentication token {#revoke}

If you need to rotate or revoke a given authentication token, generate a new token for the corresponding service account as follows. In LifeTime 11.29.0 and later, the previous token is not immediately revoked — it remains valid for 24 hours to allow a smooth transition.

1. Navigate to **User Management** tab, and select the **Service Accounts** sub-menu.

1. Click the link corresponding to the service account whose token you want to revoke/deprecate.

1. Click the **Generate new Authentication Token** link.

    ![Screenshot showing the option to generate a new authentication token for a service account in LifeTime.](images/gen-new-auth-token-lt.png "Generate New Authentication Token")

1. Click **Continue** to confirm that you want to generate a new token. In **LifeTime 11.29.0 and later**, the previous token remains valid for **24 hours** after the new token is generated, allowing a overlap period for you to update your integrations. After 24 hours, the previous token is automatically revoked. In earlier versions, the previous token is revoked immediately. For this overlap to also apply to Performance Monitoring API calls, the target environment must be running **Platform Server 11.41.3 or later** — on earlier versions, the previous token is revoked immediately at the Platform Server level.

A new token is generated and displayed for the current service account. Take note of the generated token as it will not be shown again.
