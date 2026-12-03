---
summary: OWASP A07 in OutSystems 11 (O11) explains cookie validation, brute force protection, external IdPs, and your authentication duties.
locale: en-us
guid: fb730f1b-3633-4805-b059-d9e3a70f88a6
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - app-brute-force-config
  - understand-authentication-cookie-model
  - it-users-external-idp-oidc-overview
audience:
  - Architect
  - Developer
  - Platform administrator
  - Tech lead
tags:
  - Authentication
  - End-user Authentication
  - External Authentication
  - IdP
  - OIDC
  - OWASP
  - Security
outsystems-tools:
  - service center
  - lifetime
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a07-authentication-failures.md in docs-next.
Resolve and delete these notes before publishing.

* Non-blocking: no O11 doc says that end users get multi-factor
  authentication (MFA) through an external IdP. Only the IT user OIDC page
  mentions MFA, so this page scopes MFA to IT users. The first-aid page says
  "External IdPs, including MFA through the IdP" without that scope.
* The ODC page covers a fixed password policy, refresh token rotation, and
  session fixation protection. No O11 doc describes equivalents, so this page
  doesn't include them.
* The end-user authentication page says "on-premises installations" for
  Active Directory. This page uses "self-managed installations", the term of
  the other O11 pages.
-->

# OWASP A07 authentication failures in O11

Authentication failures let attackers sign in as other users or take over their sessions. Examples are weak passwords, unlimited sign-in attempts, and session identifiers that don't change at sign-in. The OWASP Top 10:2025 report keeps this category at rank #7, with a shorter name than in 2021.

This article covers A07 in OutSystems 11 (O11). It lists the protections that apply by default, the settings you configure, and the authentication policies that remain yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Authentication protections that O11 applies by default {#covered-by-default}

The following protections apply in OutSystems Cloud and in self-managed installations without any setup.

### Validation of authentication cookies {#cookie-validation}

When an end user signs in to a Reactive Web App or a Mobile App, the server sends two authentication cookies. On each server call, the server checks that the cookies are present and authentic, and that the login hasn't expired. If someone tampered with the cookies, the request fails.

For more information, refer to [Verifying Authentication Cookies](configure-authentication.md#verifying-authentication-cookies).

### Brute force protection {#brute-force}

O11 blocks repeated failed login attempts with a two-step backoff:

* **User-level attack**: The user can't log in from the attacking IP address for a few minutes. The user can still log in from other IP addresses.
* **IP-level attack**: No user can log in from the attacking IP address for a few minutes.

If the attack continues, a second limit blocks the login for about an hour.

For end users, the protection applies to apps that use the Users provider or a provider cloned from Users. Apps with other user providers don't get it. For IT users, the protection applies to Service Center and LifeTime.

For more information, refer to [Protection against brute force attacks](protection-against-brute-force-attacks.md).

## Authentication settings that you configure {#you-configure}

You configure the following settings in OutSystems Cloud and in self-managed installations, unless a section states otherwise.

### Brute force limits and sessions {#limits-and-sessions}

You change the limits and delays of the brute force protection for end users in the site properties of the **Users** module, in Service Center. For IT users, you change them with the Factory Configuration Forge component, in all environments and in the LifeTime environment.

For each environment, you also set how long a session stays valid. The **Max Idle Time** setting sets the time between server calls after which the user signs in again.

For more information, refer to [Configure Brute Force Protection for Application Users](protection-against-brute-force-attacks.md#configure-brute-force-protection) and [Configure app authentication](configure-authentication.md).

### Authentication methods for end users {#end-user-authentication}

The built-in method stores only a hash of the credentials of end users. You can also authenticate end users with LDAP, SAML 2.0, Microsoft Entra, or Okta. With SAML 2.0, Microsoft Entra, or Okta, end users sign in with single sign-on (SSO) in the identity provider (IdP). Active Directory is available only in self-managed installations.

All end users in an environment use the same authentication method. To add a second method, implement your own user provider.

For more information, refer to [End users authentication](../user-management/end-user-manage/end-user-authentication/intro.md).

### External IdP for IT users {#it-user-idp}

You can authenticate IT users with an external IdP through OpenID Connect (OIDC), which you configure in LifeTime. IT users then sign in to Service Center, LifeTime, Service Studio, and Integration Studio with their company credentials. The IdP applies the policies of your organization, such as multi-factor authentication (MFA) and password complexity.

After you activate OIDC, you can add or change passwords only for local admin users.

For more information, refer to [IT Users Integration with External IdP via OpenId Connect](../manage-platform-app-lifecycle/manage-it-teams/external-idp/intro.md).

## Authentication policies that remain your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build and the access and permissions of their users. For this category, apply your organization's authentication policies through an external IdP.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A01 broken access control in O11](owasp-a01-broken-access-control.md)
* [OWASP A10 mishandling of exceptional conditions in O11](owasp-a10-mishandling-exceptional-conditions.md)
