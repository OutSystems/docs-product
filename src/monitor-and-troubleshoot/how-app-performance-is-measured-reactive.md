---
summary: OutSystems 11 (O11) performance analytics explains SPA screen timing, parallel requests, server errors, and automatic request sampling in LifeTime.
tags:
  - Architecture
  - Mobile app
  - Monitoring
  - Performance
  - Screens
locale: en-us
guid: a7f3c1d0-5e2b-4a6f-8b9c-2d5e7a1f3c9b
app_type: reactive web apps, mobile apps
platform-version: o11
figma:
audience:
  - Architect
  - Developer
  - Front-end developer
  - Tech lead
outsystems-tools:
  - lifetime
coverage-type:
  - understand
topic:
  - adjust-request-sampling
  - app-performance-analytics-o11
  - enable-performance-analytics
isautopublish: true
---

# How performance is measured for Mobile and Reactive Web apps

<div class="info" markdown="1">

Applies only to Mobile and Reactive Web apps. See also [how performance is measured for Traditional Web apps](how-application-performance-is-measured.md).

</div>

[LifeTime Analytics](troubleshoot-the-performance-of-an-application.md) collects performance data about the apps running in your environments. This page explains how it measures that data for Mobile and Reactive Web apps.

Reactive and Mobile apps use a single-page application (SPA) architecture, which affects how performance analytics measures and interprets your app's performance:

* **Screen navigation:** Screens update dynamically in the browser (without loading a new page as Traditional Web apps do). Performance is measured from `OnInitialize`, when the screen starts loading, to `OnReady`, when the screen is ready for interaction.

* **Parallel server requests:** When a screen loads, multiple requests (such as aggregates and data actions) run simultaneously. Screen load time is determined by the longest-running request, not the sum of all requests.

* **Error rate measures server-side failures only:** Metrics only capture server-side activity, not client-side exceptions. If error rate is 0% but users report failures, your app is likely handling errors client-side.

* **Head-sampling is automatic:** Performance analytics automatically samples 20% of requests by default to maintain system performance. You can adjust the sampling rate if needed. For more information, refer to [Request sampling](#sampling).

To start collecting this data, refer to [Enable analytics for an environment](enable-analytics-for-an-environment.md).

## Request sampling {#sampling}

By default, LifeTime Analytics uses head-sampling to collect 20% of requests, selected randomly across your Mobile or Reactive Web app requests. This sampling model is tied to LifeTime environment performance and helps mitigate the potential impact on overall data processing and storage performance.

### Adjust request sampling {#adjust-sampling}

You can adjust request sampling rate, if needed, considering your app's traffic volume. Low-volume apps may benefit from a higher sampling rate for more comprehensive data, while high-volume apps can use a lower rate to reduce storage and processing overhead.

You configure the sampling parameter per app. This enables you to fine-tune data collection to match your performance and storage requirements.

Follow these steps to change the request sampling rate for a Mobile or Reactive Web app:

1. Go to [Factory Configuration](../setup-infra-platform/setup/factory-config.md) on the environment where the app is running.

1. Access the app's **Frontend Module**.

1. Find the `PerformanceMonitoringReactiveSampleRate` parameter.

1. Modify the value to your desired sampling rate as a percentage.

1. Republish the app in the environment.
