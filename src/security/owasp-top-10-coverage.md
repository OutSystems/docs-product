---
summary: OWASP Top 10:2025 coverage in OutSystems 11 (O11) maps default protections, configuration, and shared responsibility for all ten risks.
locale: en-us
guid: bae3e3ac-a76c-40b7-87d5-9a5445dbf831
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - owasp-top-10-lists
  - outsystems-security-approach
  - shared-responsibility-overview
audience:
  - Architect
  - Developer
  - Platform administrator
  - Tech lead
tags:
  - Authentication
  - Authorization
  - Data Integrity
  - Logging
  - OWASP
  - Roles
  - Security
outsystems-tools:
  - none
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-top-10-coverage.md in
docs-next (docs-next has no platform-agnostic content yet).
Resolve and delete these notes before publishing.

* All rows match their deep dives. They started from the O11 cells of the
  first-aid page and were corrected against the O11 docs.
* The ODC info box about immutable app revisions (A03) has no O11 source and
  isn't included.
* A02 responsibility: Fred confirmed "app and stage settings" (TK-24108 Q2).
  O11 has Environments, not stages, so this page says "app and environment
  settings". Confirm with the SME.
* No O11 self-managed shared responsibility page exists. The self-managed
  sentences link to the infrastructure setup and monitoring pages instead.
-->

# OWASP Top 10:2025 coverage in O11

The OWASP Top 10 lists the most critical security risks to web applications. Security teams use it as an awareness baseline when they assess a platform. It isn't a security standard or a certification.

This article is a surface-level overview of how OutSystems 11 (O11) addresses each of the ten categories in the OWASP Top 10:2025 report. Each category in the coverage matrix links to an article that describes the mechanisms behind it.

## Shared responsibility

In O11 in OutSystems Cloud, security is a shared responsibility. OutSystems operates and secures the components from the platform down to the infrastructure. You're responsible for your apps, their data, and the access and permissions of their users.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. You also monitor the whole stack: infrastructure, middleware, and platform.

For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md) and [Monitoring Responsibilities](../monitor-and-troubleshoot/intro.md#monitoring-responsibilities).

## How to read the coverage matrix

The coverage matrix has three columns for each OWASP category:

* **Covered by default**: Protection that applies to an app without any action from the developer.
* **You configure or apply**: Mechanisms that O11 provides and that you set up, use, or subscribe to.
* **Your responsibility**: What remains with you under the shared responsibility model.

The **Your responsibility** column applies the shared responsibility model to each category.

An entry without a label applies to OutSystems Cloud and to self-managed installations. The matrix uses the following labels for the other entries:

* **OutSystems Cloud**: The entry applies to O11 in OutSystems Cloud only.
* **Self-managed**: The entry applies to self-managed installations only.
* **Reactive Web Apps**, **Traditional Web Apps**, or **Mobile Apps**: The entry applies to that type of app only. A label can name more than one type.

## What changed from the 2021 list

The following table shows each 2025 category and how it changed from the 2021 list.

| 2025 rank | Category | Change from 2021 |
| --- | --- | --- |
| A01 | Broken Access Control | Unchanged at #1. |
| A02 | Security Misconfiguration | Up from #5. |
| A03 | Software Supply Chain Failures | Added in 2025. Extends Vulnerable and Outdated Components to how software is built, distributed, and updated. |
| A04 | Cryptographic Failures | Down from #2. |
| A05 | Injection | Down from #3. |
| A06 | Insecure Design | Down from #4. |
| A07 | Authentication Failures | Unchanged at #7. |
| A08 | Software or Data Integrity Failures | Unchanged at #8. |
| A09 | Security Logging and Alerting Failures | Unchanged at #9. |
| A10 | Mishandling of Exceptional Conditions | Added in 2025. Covers how apps respond to errors and unexpected states. |

## Coverage matrix

The following table lists, for each category in the OWASP Top 10:2025 report, what O11 covers by default, what you configure or apply, and what remains your responsibility. Each category links to the article for that category.

| Category | Covered by default | You configure or apply | Your responsibility |
| --- | --- | --- | --- |
| [Broken Access Control (A01)](owasp-a01-broken-access-control.md) | **Reactive Web Apps and Mobile Apps**: A cross-site request forgery (CSRF) token in the header of each server call. The token protects from CSRF. It doesn't decide what the user can access.<br/>**Traditional Web Apps**: A signed view state that the server checks on each submit or Ajax request. | End-user roles for screens, actions, and data, and role checks on the server.<br/>Code Quality findings for insecure access, such as screens open to anonymous users.<br/>The Open Redirect Warning in Service Studio. | Define a role model that matches your business rules. |
| [Security Misconfiguration (A02)](owasp-a02-security-misconfiguration.md) | **OutSystems Cloud**: An Application Load Balancer with web application firewall (WAF) capabilities in each environment.<br/>**OutSystems Cloud**: Infrastructure deployed from hardened images, with secure configuration standards. | A content security policy. In Reactive Web Apps, O11 adds `'unsafe-inline'` and `'unsafe-eval'` at runtime unless you turn them off.<br/>Secure cookies.<br/>**OutSystems Cloud**: Secure endpoints, which OutSystems enables through a support case.<br/>**OutSystems Cloud**: Your own WAF in front of your environments. | Keep the app and environment settings that you control aligned with your security requirements. |
| [Software Supply Chain Failures (A03)](owasp-a03-software-supply-chain-failures.md) | A vulnerability policy for OutSystems components and the Forge components that OutSystems supports.<br/>**OutSystems Cloud**: Updates of the operating system and application server about every 60 days. | Supported or Trusted Forge components, with your own security scans of Trusted components. | Install the fixes and upgrades that the policy delivers.<br/>Assess the components that OutSystems doesn't support before you use them. |
| [Cryptographic Failures (A04)](owasp-a04-cryptographic-failures.md) | HTTPS for Reactive Web Apps and Mobile Apps, and hashed credentials for built-in authentication.<br/>**Traditional Web Apps**: An encrypted view state.<br/>**OutSystems Cloud**: Encrypted communication between the application servers and the databases. | Secret site properties.<br/>**Traditional Web Apps**: Forced HTTPS and HTTP Strict Transport Security (HSTS).<br/>**OutSystems Cloud**: Database encryption at rest, with availability that depends on your subscription. | Protect the sensitive data that your custom logic and integrations handle. |
| [Injection (A05)](owasp-a05-injection.md) | SQL queries that run as prepared statements, unless you enable **Expand Inline**.<br/>Escaped content in expressions, unless you set **Escape Content** to **No**. | Injection warnings in Service Studio for SQL, HTML, JavaScript, and Lightweight Directory Access Protocol (LDAP) filters.<br/>Functions that encode and sanitize input when you build code dynamically. | Validate the input that you add to queries, HTML, or JavaScript. |
| [Insecure Design (A06)](owasp-a06-insecure-design.md) | Security Warnings in Service Studio.<br/>**OutSystems Cloud**: A dedicated virtual private cloud (VPC) for each Enterprise customer, with separate environments. | Code Quality analysis, after you register your infrastructure.<br/>Static application security testing (SAST) of the source code that O11 generates. | Design your apps for security, for example with threat modeling. |
| [Authentication Failures (A07)](owasp-a07-authentication-failures.md) | **Reactive Web Apps and Mobile Apps**: Validation of the authentication cookies on each server call.<br/>Brute force protection for apps that use the Users provider, and for IT users in Service Center and LifeTime. | Brute force limits and session duration.<br/>End-user authentication with LDAP, SAML 2.0, Microsoft Entra, or Okta.<br/>IT user authentication with an external IdP through OpenID Connect (OIDC), which applies policies such as multi-factor authentication (MFA).<br/>**Self-managed**: Active Directory for end users. | Apply your organization's authentication policies through an external IdP. |
| [Software or Data Integrity Failures (A08)](owasp-a08-software-data-integrity-failures.md) | **Reactive Web Apps and Mobile Apps**: Tamper checks on authentication cookies.<br/>**Traditional Web Apps**: An encrypted view state, signed with the `osVisitor` cookie. | **Traditional Web Apps**: A view state bound to the user session.<br/>**Reactive Web Apps and Traditional Web Apps**: A content security policy that restricts the app to code from approved sources.<br/>**Mobile Apps**: AppShield detects modified app bundles, with an AppShield license. | Verify the code and data that your apps get from external sources. |
| [Security Logging and Alerting Failures (A09)](owasp-a09-security-logging-alerting-failures.md) | Service Center logs of errors, screen requests, and integration calls.<br/>LifeTime audit logs of IT user activity, kept for 365 days by default.<br/>**OutSystems Cloud**: Monitoring of the servers, networking, and main platform services by OutSystems. | **OutSystems Cloud**: Security monitoring of your infrastructure in a security information and event management (SIEM) system, with a Sentry subscription.<br/>**OutSystems Cloud**: Streaming logs to your performance monitoring tool, with a log streaming subscription.<br/>Exception logging with the **Log Error** property.<br/>Log redaction for consumed REST APIs. | Set up alerts and monitor your apps in your SIEM or application performance monitoring (APM) tool. |
| [Mishandling of Exceptional Conditions (A10)](owasp-a10-mishandling-exceptional-conditions.md) | Rollback of uncommitted changes in the OutSystems database when an exception isn't handled, and a default Global Exception Handler.<br/>HTTP status code 500 for unhandled exceptions in exposed REST APIs. | Exception handlers in actions, UI flows, and modules.<br/>The **Abort Transaction** property in server-side logic and in Traditional Web Apps, and the **Log Error** property.<br/>Exceptions for error responses from consumed REST APIs. | Handle errors in your logic, and control the messages that users see. |

## Related resources

For more information about how OutSystems secures O11, refer to [Security and compliance](intro.md).
