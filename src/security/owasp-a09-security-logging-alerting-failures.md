---
summary: OWASP A09 in OutSystems 11 (O11) explains Service Center and LifeTime logs, Sentry, log streaming, and your monitoring duties.
locale: en-us
guid: 8d014e20-602e-4ac7-b8da-1494d38b65bc
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - view-lifetime-audit-logs
  - log-streaming-overview-cloud
  - sentry-capabilities-o11
audience:
  - Architect
  - Developer
  - Platform administrator
  - Tech lead
tags:
  - Infrastructure
  - Logging
  - Monitoring
  - OWASP
  - Platform Server
  - Security
  - Site Properties
outsystems-tools:
  - service center
  - lifetime
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a09-security-logging-alerting-failures.md in docs-next.
Resolve and delete these notes before publishing.

* Non-blocking (TK-24108 Q3): no source names incident response as a customer
  duty, so the responsibility section stops at alerts and monitoring. The ODC
  page adds a Support Portal sentence that has no O11 source.
* Sentry for OutSystems 11 (security/sentry.md) was published after the
  first-aid page. It documents O11 Cloud security monitoring, which the CD
  listed as a gap. Check that the reviewer agrees with using it here.
-->

# OWASP A09 security logging and alerting failures in O11

Security logging and alerting failures delay the detection of an attack. Logs that nobody reviews, and events that trigger no alert, give an attacker time to stay in a system and reach more data. The OWASP Top 10:2025 report keeps this category at rank #9 and adds alerting to its name. Recording events isn't enough. Someone must receive an alert and act on it.

This article covers A09 in OutSystems 11 (O11). It lists the logging and monitoring that apply by default, the mechanisms you set up for alerting, and what remains yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Logs and monitoring that O11 applies by default {#covered-by-default}

The following logging applies in OutSystems Cloud and in self-managed installations without any setup. The infrastructure monitoring applies to OutSystems Cloud only.

### Environment logs in Service Center {#service-center-logs}

O11 logs the errors, screen requests, and integration calls of your apps. The error and screen request logs include the username of the end user. In Service Center, you review these logs for each environment. For example, you filter the errors by the `Login` source to find possible brute force attacks.

For more information, refer to [Log data reference](../monitor-and-troubleshoot/logging/reference.md) and [Check for Possible Brute Force Attacks](protection-against-brute-force-attacks.md#check-for-possible-brute-force-attacks).

### Audit logs of IT user activity in LifeTime {#lifetime-audit-logs}

LifeTime logs every task that IT users perform in the infrastructure, such as changes to roles. By default, LifeTime keeps the audit logs for 365 days. To change the retention, set the `TimeToKeepAuditsInDays` site property of the **LifeTimeAudit** module.

For more information, refer to [Monitor Usage with Audit Logs](../monitor-and-troubleshoot/monitor-usage-with-audit-logs.md).

### Infrastructure monitoring in OutSystems Cloud {#infrastructure-monitoring}

In OutSystems Cloud, OutSystems monitors the servers and networking, and the main platform services such as web servers, deployment controllers, and the database. In a self-managed installation, you monitor the whole stack: infrastructure, middleware, and platform.

For more information, refer to [Monitoring Responsibilities](../monitor-and-troubleshoot/intro.md#monitoring-responsibilities).

## Alerts and logs that you set up {#you-configure}

O11 provides the following mechanisms. Alerting depends on you setting up these mechanisms and the tools that receive the data.

### Security monitoring with Sentry for OutSystems 11 {#sentry}

Sentry is an add-on for OutSystems Cloud that requires a subscription. With Sentry, OutSystems collects and correlates the logs of your infrastructure in a security information and event management (SIEM) system. The SIEM system detects unauthorized changes, unauthorized access, and abnormal network activity. A dedicated security operations team monitors these events 24 hours a day, 7 days a week.

Sentry keeps the security and audit logs for 1 year. In the Customer Portal, the Sentry Monitoring dashboard shows the security and audit events of your infrastructure.

Sentry monitors your infrastructure. It doesn't replace the monitoring of your app logic.

For more information, refer to [Sentry for OutSystems 11](sentry.md).

### Log streaming to your APM tool {#log-streaming}

In OutSystems Cloud, with a log streaming subscription, you stream app and platform logs to your application performance monitoring (APM) tool for monitoring and alerting. O11 uses the OpenTelemetry standard and supports tools such as Datadog, Dynatrace, Elastic Cloud, New Relic, Splunk, and Amazon S3.

The APM tool must expose an ingestion endpoint that's reachable from the public internet.

For more information, refer to [Introduction to log streaming](../monitor-and-troubleshoot/log-streaming/intro.md).

### Exception logging in your app logic {#exception-logging}

When you handle an exception, the **Log Error** property of the Exception Handler element sets whether O11 logs the exception. You review the logged exceptions in Service Center, under **Monitoring** > **Errors**. This applies in OutSystems Cloud and in self-managed installations.

For more information, refer to [Exception Handler](../ref/lang/auto/class-exception-handler.md).

### Sensitive values removed from REST API logs {#log-redaction}

To keep sensitive values out of the logs, set the **Log Redaction** property of an input parameter of a consumed REST API to **Yes**. Examples of sensitive values are salary and health data. This applies in OutSystems Cloud and in self-managed installations.

For more information, refer to [Redacting information from REST API logs](../integration-with-systems/rest/consume-rest-apis/redact-info-from-logs.md).

## Alerts and monitoring that remain your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the monitoring of your apps. For this category, set up alerts and monitor your apps in your SIEM or APM tool. In OutSystems Cloud, you're responsible for monitoring app usage, external integrations, end user experience, and business outcomes.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A08 software or data integrity failures in O11](owasp-a08-software-data-integrity-failures.md)
* [OWASP A10 mishandling of exceptional conditions in O11](owasp-a10-mishandling-exceptional-conditions.md)
