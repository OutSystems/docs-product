---
summary: OWASP A01 in OutSystems 11 (O11) explains CSRF protection, end-user roles, Code Quality findings, and your access control duties.
locale: en-us
guid: 1064a71c-bbcb-479d-b3dd-923d304fe835
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - prevent-csrf-attacks
  - client-side-role-checks-o11
  - fix-open-redirect-warning
audience:
  - Architect
  - Developer
  - Front-end developer
  - Tech lead
tags:
  - Authorization
  - Mobile app
  - OWASP
  - Roles
  - Security
  - Traditional Web
  - Web
outsystems-tools:
  - service studio
  - code quality
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a01-broken-access-control.md in docs-next.
Resolve and delete these notes before publishing.

* SSRF is left out until product documentation covers it (TK-24108 Q4, Nuno).
* The CSRF header name follows the O11 product doc configure-authentication.md
  (X-CSRF-Token). The support page csrf-attacks.md and the first-aid page say
  X-CSRFToken. Flag the mismatch to the owner of the support page.
* Non-blocking: no doc states the license or onboarding needed for the Code
  Quality findings in this category, so the page doesn't state it.
-->

# OWASP A01 broken access control in O11

Broken access control happens when users can act outside their intended permissions. Examples include opening a screen that you meant to restrict, reading another user's data, and calling server logic without a role check. The OWASP Top 10:2025 report keeps this category at rank #1.

This article covers A01 in OutSystems 11 (O11). It lists the protections that apply by default, the ones you configure, and the work that remains yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Access protections that O11 applies by default {#covered-by-default}

The following protections apply in OutSystems Cloud and in self-managed installations without any action from you.

### Token for cross-site request forgery protection {#csrf-token}

In Reactive Web Apps and Mobile Apps, each server call sends a cross-site request forgery (CSRF) token in the `X-CSRF-Token` request header. If the header is missing, the server processes the request as coming from an anonymous user.

The token protects from CSRF attacks. It doesn't decide what the user can access. The REST APIs that you expose don't include anti-CSRF tokens by default.

For more information, refer to [Verifying Authentication Cookies](configure-authentication.md#verifying-authentication-cookies) and [Protecting OutSystems apps from Cross Site Request Forgery attacks](https://www.outsystems.com/tk/redirect?g=888ae7de-2001-459d-894a-e0001aeba86f).

### Signed view state in Traditional Web Apps {#view-state-signature}

In Traditional Web Apps, the view state is signed with the `osVisitor` cookie. On each submit or Ajax request, the server matches the signature with that cookie. This check protects Traditional Web Apps from CSRF attacks.

For more information, refer to [OWASP A08 software or data integrity failures in O11](owasp-a08-software-data-integrity-failures.md#view-state).

## Access controls that you configure or apply {#you-configure}

O11 provides the following mechanisms in OutSystems Cloud and in self-managed installations. The protection depends on you adding and configuring them.

### End-user roles {#end-user-roles}

You create end-user roles and use them to control access in your app in the following ways:

* **Screens**: In the **Roles** property of a screen, select the roles that can open the screen.
* **Screen elements and actions**: Check the role of the user with the `Check<ROLE_NAME>Role` action or function, where `ROLE_NAME` is the name of the role.
* **Data**: Use the same function in an expression on an aggregate filter, so that the aggregate returns data only to users with the role.

Client-side role checks in Reactive Web Apps and Mobile Apps are for UI decisions only, such as showing or hiding an element. Check the role of the user on the server before sensitive operations, such as saving data.

For more information, refer to [Validate End User Permissions in the Application](../user-management/user-roles/validate-permissions.md) and [Role Check](../ref/apis/javascript/modules/rolecheck.md).

### Code Quality findings for insecure access patterns {#code-quality}

Code Quality analyzes the code of your apps and reports security findings. The following findings relate to access control:

* A screen that the Anonymous role can access. Any user can open the screen, including users who aren't logged in.
* A screen that the Registered role can access. Any user who logged in to an app on the same Platform Server can open the screen.
* Insecure use of the `GetUserId` function in the client logic of Reactive Web Apps and Mobile Apps. A user can change the identity that the client passes to the server.

For more information, refer to [Code analysis patterns](../monitor-and-troubleshoot/manage-tech-debt/code-patterns/ref-code-patterns.md#security).

### Warning for open redirects {#open-redirect}

Service Studio shows the Open Redirect Warning when an input parameter of a redirect gets its value from end-user input. The value can contain a malicious URL that sends users to another site. To fix the warning, enclose the value in the `ReplaceURLDomain()` function of the HTTPRequestHandler extension, or redirect to a static URL.

For more information, refer to [Open Redirect Warning](../ref/errors-and-warnings/warnings/open-redirect-warning.md).

## Access control work that remains your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build and the access and permissions of their users. For this category, define a role model that matches your business rules.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A02 security misconfiguration in O11](owasp-a02-security-misconfiguration.md)
