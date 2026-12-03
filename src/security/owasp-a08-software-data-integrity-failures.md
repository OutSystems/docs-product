---
summary: OWASP A08 in OutSystems 11 (O11) explains cookie and view state integrity, CSP, AppShield, and your verification duties.
locale: en-us
guid: 2ce28d87-9ae8-446b-b223-75738c490ed2
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - authentication-cookie-login-state
  - configure-view-state-encryption
  - prevent-csrf-attacks
audience:
  - Architect
  - Developer
  - Front-end developer
  - Platform administrator
  - Tech lead
tags:
  - Data Integrity
  - Mobile app
  - Native App
  - OWASP
  - Security
  - Traditional Web
  - Web
outsystems-tools:
  - service center
  - lifetime
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a08-software-data-integrity-failures.md in docs-next.
Resolve and delete these notes before publishing.

* Non-blocking, not claimed: MABS over-the-air update checksums. The only
  source is the WAF page, which says the checksums decide whether an app is
  eligible for an update. It doesn't describe them as tamper protection.
* Non-blocking, not claimed (TK-24108 Q5): how O11 protects serialized
  session data. The only source repeats the 2021 text.
-->

# OWASP A08 software or data integrity failures in O11

Software or data integrity failures happen when an app trusts code or data that an attacker can change without detection. Examples include tampered tokens, updates without an integrity check, and a build that changes between test and production. The OWASP Top 10:2025 report keeps this category at rank #8.

This article covers A08 in OutSystems 11 (O11). It lists the protections that apply by default, the ones you configure, and the checks that remain yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Integrity protections that O11 applies by default {#covered-by-default}

The following protections apply in OutSystems Cloud and in self-managed installations without any action from you.

### Authentication cookies checked for tampering {#authentication-cookies}

When an end user signs in to a Reactive Web App or a Mobile App, the server sends two authentication cookies. On each server call, the server checks that the information in the cookies is authentic and wasn't forged. If someone tampered with the cookies, the request fails.

This check confirms who sent the request. It doesn't decide what the user can access.

For more information, refer to [Verifying Authentication Cookies](configure-authentication.md#verifying-authentication-cookies).

### Encrypted and signed view state in Traditional Web Apps {#view-state}

Traditional Web Apps keep the state of a page between requests in the view state, a hidden field in the page. The view state is encrypted by default. The view state is also signed with the `osVisitor` cookie, and the server matches the signature with that cookie on each submit or Ajax request.

For more information, refer to [Encrypt web apps view state](encrypt-viewstate.md) and [OutSystems built-in protection](https://www.outsystems.com/tk/redirect?g=888ae7de-2001-459d-894a-e0001aeba86f).

## Integrity mechanisms that you configure or apply {#you-configure}

O11 provides the following mechanisms in OutSystems Cloud and in self-managed installations. The protection depends on you configuring them.

### View state bound to the user session {#session-token-view-state}

In Traditional Web Apps, the **Use Session Token to Encrypt View State** option adds a session token to the encrypted view state. Each page is then valid only within the session of the same user. You set the option in the Factory Configuration Forge component.

The option breaks some scenarios for end users. For example, signing in to two apps in different browser tabs fails.

For more information, refer to [Use session token to encrypt view state](encrypt-viewstate.md#use-session-token-to-encrypt-view-state).

### Content security policy for web apps {#csp}

A content security policy (CSP) limits the sources that a browser can load scripts and other content from. For this category, a CSP restricts your web app to code from approved sources, which reduces the risk of running tampered or untrusted scripts.

In LifeTime or Service Center, you set a CSP for each environment and override it for each app.

For more information, refer to [Apply Content Security Policy](apply-content-security-policy.md).

### Tamper detection for mobile apps with AppShield {#appshield}

AppShield is a licensed Forge plugin that hardens native Android and iOS apps and works with the Mobile Apps Build Service (MABS). Its repackaging detection checks whether someone modified the app bundle or signed it with a different keystore. When it detects either, AppShield blocks the app from running.

If you re-sign the app with a different certificate after MABS builds it, the app crashes on startup. Google Play App Signing is one example. To prevent the crash, add the certificate that re-signs the app to the accepted signing certificates of AppShield. AppShield accepts the certificate of the keystore that you provide to MABS automatically.

To use AppShield, you must have an AppShield license.

For more information, refer to [Repackaging detection](app-shield/protection-features-description.md#repackaging-detection) and [Whitelist signing certificates](app-shield/intro.md#whitelist-signing-certificates).

## Integrity checks that remain your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, verify the code and data that your apps get from external sources.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A02 security misconfiguration in O11](owasp-a02-security-misconfiguration.md)
* [OWASP A03 software supply chain failures in O11](owasp-a03-software-supply-chain-failures.md)
* [OWASP A09 security logging and alerting failures in O11](owasp-a09-security-logging-alerting-failures.md)
