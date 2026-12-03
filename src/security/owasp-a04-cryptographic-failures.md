---
summary: OWASP A04 in OutSystems 11 (O11) explains HTTPS, hashed credentials, encryption at rest, secret site properties, and your data duties.
locale: en-us
guid: a801f182-1e6b-4710-b814-a698a305a6e7
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - configure-https-security
  - encrypt-sensitive-data
  - envelope-encryption
audience:
  - Architect
  - Developer
  - Platform administrator
  - Tech lead
tags:
  - Mobile app
  - OWASP
  - Security
  - Settings
  - Site Properties
  - Traditional Web
  - Web
outsystems-tools:
  - lifetime
  - service center
  - service studio
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a04-cryptographic-failures.md in docs-next.
Resolve and delete these notes before publishing.

* Doc owner, non-blocking: deploy-cloud.md says database encryption at rest
  has been active by default since July 2021. data-security-rest.md says to
  check whether your subscription includes it, and to request it otherwise.
  This page follows data-security-rest.md (TK-24108 Q7) and doesn't claim a
  default.
* Non-blocking: data-security-rest.md also says that Transparent Data
  Encryption is available for self-managed environments. The page doesn't
  describe it, because no O11 doc explains how to set it up.
-->

# OWASP A04 cryptographic failures in O11

Cryptographic failures expose sensitive data. Examples are traffic sent without encryption, data stored in plain text, and keys kept where others can read them. The OWASP Top 10:2025 report lists this category at rank #4, down from #2.

This article covers A04 in OutSystems 11 (O11). It lists the encryption that applies by default, the mechanisms you set up, and the data protection that remains yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Encryption that O11 applies by default {#covered-by-default}

The following encryption applies without any setup. The communication between application servers and databases is encrypted by default in OutSystems Cloud only. The other mechanisms apply in OutSystems Cloud and in self-managed installations.

### HTTPS for Reactive Web Apps and Mobile Apps {#https}

Reactive Web Apps and Mobile Apps serve all requests over HTTPS, including the requests to the server part of the app. You don't configure HTTPS for these apps. This includes Mobile Apps distributed as native builds or as Progressive Web Apps (PWAs).

For more information, refer to [HTTPS security in Mobile Apps and Reactive Web Apps](enforce-https-security.md#https-security-in-mobile-apps-and-reactive-web-apps).

### Hashed credentials for built-in authentication {#hashed-credentials}

With the built-in authentication method, O11 doesn't store the credentials of end users. It stores only the result of a cryptographic hash function computed from the credentials. At login, O11 computes the hash again and compares the results.

For more information, refer to [End users authentication](../user-management/end-user-manage/end-user-authentication/intro.md).

### Encrypted view state in Traditional Web Apps {#view-state}

The view state of Traditional Web Apps is encrypted by default.

For more information, refer to [Encrypt web apps view state](encrypt-viewstate.md).

### Encrypted database connections in OutSystems Cloud {#database-connections}

In OutSystems Cloud, the communication between the application servers and the databases is encrypted by default.

For more information, refer to [Deploy an infrastructure on OutSystems Cloud](../setup-infra-platform/setup/possible-setups/infra-architecture/deploy-cloud.md#built-in-infrastructure-security).

## Protection that you set up {#you-configure}

O11 provides the following mechanisms. The protection depends on you setting them up.

### Forced HTTPS and HSTS for Traditional Web Apps {#traditional-web-https}

For Traditional Web Apps, you choose at design time which screens and integrations are available over HTTP or HTTPS. In LifeTime or Service Center, you override that choice with the following settings:

* **HTTP Strict Transport Security (HSTS)**: For an environment, redirects all HTTP page requests to HTTPS.
* **Force HTTPS for screens in Web Applications**: For an environment or an app, redirects all HTTP page requests to HTTPS.
* **Force HTTPS for exposed integrations in Web Applications**: For an environment or an app, serves exposed SOAP and REST integrations only over HTTPS.

These settings work only if a valid SSL certificate is installed in the environment. This applies in OutSystems Cloud and in self-managed installations.

For more information, refer to [HTTPS security in Traditional Web Apps](enforce-https-security.md#https-security-in-traditional-web-apps).

### Secret site properties {#secret-site-properties}

To store sensitive values such as passwords or access tokens, set the **Is secret** property of a site property to **True**. O11 encrypts the value before it stores it. If you change a site property from secret to non-secret, or back, O11 clears the value, and you set it again. This applies in OutSystems Cloud and in self-managed installations.

Secret site properties require LifeTime 11.20.1, Platform Server 11.25.0, and Service Studio 11.54.35. Encryption increases the length of the value, which counts toward the limit of 2000 characters.

For more information, refer to [Secret site property](../ref/lang/auto/class-site-property.md#secret-site-property).

### Database encryption at rest in OutSystems Cloud {#database-encryption}

In OutSystems Cloud, OutSystems encrypts database servers at rest with the AES-256 algorithm, including their automated backups and snapshots. OutSystems manages a dedicated encryption key for each database server in AWS Key Management Service (KMS). The availability of database encryption depends on your subscription.
Encryption at rest protects the storage of the database server. OutSystems support teams can still access your business data through a support ticket process. To protect sensitive business data, encrypt it in your app with a risk-based approach.

For more information, refer to [Securing data at rest on OutSystems Cloud databases](data-security-rest/data-security-rest.md#securing-data-at-rest-on-outsystems-cloud-databases).

## Data protection that remains your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, protect the sensitive data that your custom logic and integrations handle.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47) and [Securing application data](data-security-rest/data-security-rest.md#securing-application-data).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A05 injection in O11](owasp-a05-injection.md)
* [OWASP A06 insecure design in O11](owasp-a06-insecure-design.md)
