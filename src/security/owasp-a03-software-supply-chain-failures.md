---
summary: OWASP A03 in OutSystems 11 (O11) explains the vulnerability policy, OutSystems Cloud updates, Forge curation, and your component duties.
locale: en-us
guid: 40a748ed-c3fc-4011-ac14-7114b4e614ee
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - vulnerability-management
  - cloud-maintenance-schedule
  - forge-project-support
audience:
  - Architect
  - Developer
  - Platform administrator
  - Tech lead
tags:
  - Forge
  - Infrastructure
  - OWASP
  - Platform Server
  - Security
outsystems-tools:
  - forge
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a03-software-supply-chain-failures.md in docs-next.
Resolve and delete these notes before publishing.

* The ODC page covers the pipeline admission control, daily registry scans,
  automatic patching, and library updates of ODC. No O11 doc describes
  equivalents, so this page doesn't include them.
* The responsibility statement is the one Fred confirmed in TK-24108 Q2. The
  ODC page uses a different statement.
-->

# OWASP A03 software supply chain failures in O11

Software supply chain failures happen when the components, tools, or pipelines that build and deliver software are vulnerable or compromised. Examples include a vulnerable library, a tampered build pipeline, and a malicious update. The OWASP Top 10:2025 report adds this category at rank #3. It extends the 2021 category Vulnerable and Outdated Components to how software is built, distributed, and updated.

This article covers A03 in OutSystems 11 (O11). It lists the protections that apply by default, the ones you configure, and the checks that remain yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Supply chain protections that O11 applies by default {#covered-by-default}

The following protections come from OutSystems and apply by default. The vulnerability policy applies in OutSystems Cloud and in self-managed installations. A fix protects your apps only after you install it. The infrastructure updates apply to OutSystems Cloud only.

### Vulnerability policy {#vulnerability-policy}

The OutSystems vulnerability policy covers OutSystems components, such as Platform Server, LifeTime, Service Studio, and the Mobile Apps Build Service (MABS). It also covers the Forge components that OutSystems supports. OutSystems rates the severity of each vulnerability with the Common Vulnerability Scoring System (CVSS).

The OutSystems Product Security Incident Response Team (PSIRT) investigates the reports. It covers each product until the product reaches the end of mainstream support. A fix can require a later version of a product under active support.

For more information, refer to [Vulnerabilities](https://www.outsystems.com/tk/redirect?g=bc76e550-bfca-40a6-ad24-7fe3db432331).

### Infrastructure updates in OutSystems Cloud {#cloud-updates}

In OutSystems Cloud, OutSystems installs updates of the operating system and application server about every 60 days. When a platform vendor reports a vulnerability, OutSystems Cloud support reassesses the risk. For a critical vulnerability, it presents a mitigation plan within 7 days. AWS schedules the security patches of the database, and OutSystems notifies you.

For more information, refer to [Maintenance and upgrades](../setup-infra-platform/setup/possible-setups/infra-architecture/deploy-cloud.md#maintenance-and-upgrades).

## Supply chain mechanisms that you configure or apply {#you-configure}

O11 provides the following mechanism in OutSystems Cloud and in self-managed installations. The protection depends on you using it.

### Supported and Trusted Forge components {#forge-components}

Forge labels components as OutSystems Supported or Trusted:

* **OutSystems Supported**: OutSystems develops, maintains, and supports the component. If you change an open Supported component, OutSystems no longer supports it.
* **Trusted**: The OutSystems Curation Team reviewed the component once. The review checked functionality, security, documentation, and code quality. The Community supports the component. Its dependencies are trusted or supported by OutSystems.

OutSystems isn't responsible for fixing vulnerabilities in components that aren't Supported. Before you use a Trusted component, run your own static application security testing (SAST) or other security scans.

For more information, refer to [Curating projects](https://www.outsystems.com/tk/redirect?g=d6049875-7b13-4af6-b907-fa767a1e7104) and [Trusted asset requirements](https://www.outsystems.com/tk/redirect?g=a5774b9a-751e-4df6-889a-9f54f363ac40).

## Supply chain checks that remain your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, install the fixes and upgrades that the vulnerability policy delivers. Also assess the components that OutSystems doesn't support before you use them.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A02 security misconfiguration in O11](owasp-a02-security-misconfiguration.md)
* [OWASP A08 software or data integrity failures in O11](owasp-a08-software-data-integrity-failures.md)
