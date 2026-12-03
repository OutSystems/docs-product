---
summary: OWASP A02 in OutSystems 11 (O11) explains the Cloud WAF, hardened infrastructure, CSP, secure cookies, secure endpoints, and your duties.
locale: en-us
guid: 71106a00-8f21-4097-bb20-0df43035efe7
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - configure-csp-o11
  - secure-custom-cookies
  - host-header-mismatch
  - waf-overview
audience:
  - Architect
  - Developer
  - Platform administrator
  - Tech lead
tags:
  - Infrastructure
  - OWASP
  - Security
  - Settings
  - Traditional Web
  - Web
outsystems-tools:
  - lifetime
  - service center
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a02-security-misconfiguration.md in docs-next.
Resolve and delete these notes before publishing.

* The WAF description uses the wording of the O11 WAF doc. The page doesn't
  claim that the WAF is a first layer of defense, because customers can add
  their own WAF in front of it. The page doesn't claim which OWASP risks the
  WAF blocks (TK-24108 Q1).
* The hardened infrastructure section is sourced from deploy-cloud.md. SME
  question Q7 said no product doc covered O11 Cloud infrastructure controls,
  but this page does. Check that the reviewer agrees with using it.
* TK-24108 Q7 asked whether the Enforce Unsafe Inline Reactive and Enforce
  Unsafe Eval Reactive checkboxes are on by default, and the version. The CSP
  page answers both: checked by default, Platform Server 11.28.0 and Factory
  Configuration 11.2.1.
* Responsibility: Fred confirmed "app and stage settings" (TK-24108 Q2). O11
  has environments, not stages, so this page says "app and environment
  settings". Confirm with the SME.
-->

# OWASP A02 security misconfiguration in O11

Security misconfiguration happens when settings, defaults, or hardening leave an app or its infrastructure more exposed than necessary. Examples include insecure defaults, unneeded features left on, and missing security headers. The OWASP Top 10:2025 report moves this category up from rank #5 to rank #2.

This article covers A02 in OutSystems 11 (O11). It lists the protections that apply by default, the ones you configure, and the settings that remain yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Configuration protections that O11 applies by default {#covered-by-default}

The following protections apply in OutSystems Cloud only, without any action from you. In a self-managed installation, you operate the infrastructure.

### Web application firewall in each environment {#waf}

Each OutSystems Cloud environment has an Application Load Balancer with web application firewall (WAF) capabilities that protect your apps from a wide range of attack types. The OutSystems Cloud team reviews and manages some of these protections. The same WAF policies apply to all customers.

For more information, refer to [Implementing a WAF for your applications on OutSystems Cloud](implementing-waf/waf-outsystems.md).

### Hardened infrastructure {#hardened-infrastructure}

OutSystems deploys the OutSystems Cloud infrastructure from infrastructure as code. The deployment uses hardened images and an up-to-date operating system and database management system. OutSystems applies secure configuration standards to the network, the operating system, the database, and the application servers.

This hardening applies to the infrastructure components that OutSystems operates.

For more information, refer to [Deploy an infrastructure on OutSystems Cloud](../setup-infra-platform/setup/possible-setups/infra-architecture/deploy-cloud.md#setting-up-your-outsystems-cloud).

## Configuration mechanisms that you configure or apply {#you-configure}

O11 provides the following mechanisms. The protection depends on you configuring them.

### Content security policy {#csp}

A content security policy (CSP) controls the sources that a browser can load scripts, images, frames, and other content from. You set a CSP for each environment and override it for each app, in LifeTime or in Service Center. This applies in OutSystems Cloud and in self-managed installations. In a self-managed installation with LifeTime, set the CSP directives only in LifeTime. Setting them also in the web server, such as IIS, duplicates the directives.

In Reactive Web Apps, O11 adds `'unsafe-inline'` and `'unsafe-eval'` to the policy at runtime by default. These values reduce the protection from cross-site scripting (XSS) attacks. To remove them, clear the **Enforce Unsafe Inline Reactive** and **Enforce Unsafe Eval Reactive** checkboxes in the Factory Configuration Forge component. This option requires Platform Server 11.28.0 or later and Factory Configuration 11.2.1 or later.

For more information, refer to [Apply Content Security Policy](apply-content-security-policy.md).

### Secure cookies {#secure-cookies}

The **Secure Cookies** option adds the `Secure` attribute to all the cookies that the platform generates, including session cookies. Browsers then send these cookies only over HTTPS. You enable the option for each environment in LifeTime or in Service Center. This applies in OutSystems Cloud and in self-managed installations.

To prevent session issues, also enforce HTTPS for all screens with HTTP Strict Transport Security (HSTS) or **Force HTTPS for Screens in Web Applications**.

The option covers the cookies that the platform generates. For the cookies that your logic creates, set the `CookieSecure` parameter of the `SetCookie` server action to `True`.

For more information, refer to [Enable secure session cookies and set application cookies as secure](secure-cookies-enable-secure-session.md).

### Secure endpoints in OutSystems Cloud {#secure-endpoints}

In OutSystems Cloud, secure endpoints validate the host header of each incoming request. The environment declines requests to endpoints that aren't on your list of allowed endpoints. OutSystems Support enables the feature through a support case, and then you manage the list in LifeTime. Secure endpoints require LifeTime 11.21.1 or later.

Before you enable secure endpoints, list all the hostnames that reach your environment. Requests to a hostname that isn't on the list fail.

For more information, refer to [Configuring secure endpoints](host-header-protection.md).

### Your own WAF in OutSystems Cloud {#own-waf}

In OutSystems Cloud, you can add your own WAF in front of your environments. Your WAF adds rules that you tailor to your apps, such as blocking geographic locations, and adds security monitoring and alerting.

If your WAF serves mobile apps that MABS builds, configure it to leave the static files of the apps unchanged. Changes to those files break the over-the-air updates of the apps.

For more information, refer to [Implementing a WAF for your applications on OutSystems Cloud](implementing-waf/waf-outsystems.md#mobile-apps-integrity-protection).

## Configuration work that remains your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, keep the app and environment settings that you control aligned with your security requirements.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A01 broken access control in O11](owasp-a01-broken-access-control.md)
* [OWASP A03 software supply chain failures in O11](owasp-a03-software-supply-chain-failures.md)
* [OWASP A08 software or data integrity failures in O11](owasp-a08-software-data-integrity-failures.md)
