---
summary: OWASP A06 in OutSystems 11 (O11) explains Security Warnings, environment isolation, Code Quality, SAST, and your secure design duties.
locale: en-us
guid: ef4392c2-9734-418f-bec1-76bd3c24526d
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - design-time-security-warnings-overview
  - setup-code-quality
  - security-by-design
audience:
  - Architect
  - Developer
  - Tech lead
tags:
  - Architecture
  - OWASP
  - Security
  - Testing
outsystems-tools:
  - service studio
  - code quality
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a06-insecure-design.md in docs-next.
Resolve and delete these notes before publishing.

* The environment isolation section is sourced from deploy-cloud.md, the same
  source as the hardened infrastructure section of A02. The ODC page has an
  equivalent stage isolation section.
* Non-blocking: no O11 doc describes secure-by-design principles for O11, so
  this page doesn't claim them.
* Non-blocking: material such as STRIDE threat modeling exists only in
  training, so this page doesn't describe a design method.
* Non-blocking: no doc states the license that Code Quality requires, so the
  page doesn't state it.
-->

# OWASP A06 insecure design in O11

Insecure design is a flaw in how an app is planned, not in how it's coded. A missing control or an unchecked assumption stays in the app even when the code is correct. The OWASP Top 10:2025 report lists this category at rank #6, down from #4.

This article covers A06 in OutSystems 11 (O11). It lists the warnings and isolation that apply by default, the analysis that you use for your apps, and the design work that remains yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Design protections that O11 applies by default {#covered-by-default}

The following protections apply without any setup. They flag known patterns and separate environments. They don't review the design of your apps.

### Design-time security warnings in Service Studio {#security-warnings}

Service Studio shows a Security Warning in the following cases:

* Client-side logic in your app can write changes to the database. Validate the data in a server action before you change the database, because a client-side validation isn't enough.
* A screen that the Anonymous role can access exposes a server action without authentication. The server action is a public endpoint that anyone with access to the screen can call.

This applies in OutSystems Cloud and in self-managed installations.

For more information, refer to [Security Warning](../ref/errors-and-warnings/warnings/security-warning.md).

### Isolation of environments in OutSystems Cloud {#environment-isolation}

OutSystems Cloud dedicates a Virtual Private Cloud (VPC) to each Enterprise customer, with dedicated virtual machines and database instances. OutSystems Cloud separates the environments of the product lifecycle, such as development, test, and production, on different virtual server instances. AWS Security Groups control the traffic between the environments and the internet.

For more information, refer to [Network security](../setup-infra-platform/setup/possible-setups/infra-architecture/deploy-cloud.md#network-security).

## Analysis that you use {#you-configure}

O11 provides the following analysis for your apps in OutSystems Cloud and in self-managed installations.

### Security findings in Code Quality {#code-quality-findings}

Code Quality analyzes your apps and reports findings for security patterns. Examples are exposed REST services that aren't secured and screen aggregates that expose system entities on anonymous screens. Each finding explains the impact and how to resolve it. Code Quality analyzes your apps after you register and set up your infrastructure in Code Quality.

The findings flag known code patterns. They don't evaluate whether the design of your app meets your security requirements.

For more information, refer to [Code analysis patterns](../monitor-and-troubleshoot/manage-tech-debt/code-patterns/ref-code-patterns.md#security) and [Register and set up your infrastructure in Code Quality](../monitor-and-troubleshoot/manage-tech-debt/how-setup.md#register).

### Static application security testing of generated code {#sast}

To run static application security testing (SAST), you analyze the source code that O11 generates for your apps. SAST tools report findings without the context of how OutSystems generates code. Review the findings to detect false positives.

For more information, refer to [Static application security testing](https://www.outsystems.com/tk/redirect?g=ed956c15-115d-4728-ad1a-1b9319ef4e8d).

## Design work that remains your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, design your apps for security, for example with threat modeling.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A04 cryptographic failures in O11](owasp-a04-cryptographic-failures.md)
* [OWASP A05 injection in O11](owasp-a05-injection.md)
