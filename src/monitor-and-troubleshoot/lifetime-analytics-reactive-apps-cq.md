---
summary: Use runtime performance data from LifeTime Analytics in Code Quality to prioritize fixes and diagnose issues across Mobile and Reactive Web apps.
tags:
  - Mobile app
  - Monitoring
  - Performance
  - Plugins
  - Technical Debt
  - Troubleshooting
locale: en-us
guid: c9f5e3d2-7a4b-4c8e-1d2f-4a6b9c3d5e7f
app_type: mobile apps, reactive web apps
platform-version: o11
figma:
audience:
  - Developer
  - Architect
  - Platform administrator
outsystems-tools:
  - lifetime
  - code quality
coverage-type:
  - understand
  - apply
  - unblock
topic:
  - connect-performance-analytics-code-quality
  - troubleshoot-code-quality-performance-data
  - understand-code-quality-performance-differences
isautopublish: true
---

# Using performance analytics in Code Quality

<div class="info" markdown="1">

Applies only to Mobile and Reactive Web apps.

</div>

When you enable performance analytics for an environment in LifeTime, [Code Quality](manage-tech-debt/intro.md) can use the data from your Mobile and Reactive Web apps to enhance your findings report and help you prioritize findings that affect performance:

* Average runtime durations appear in findings and are linked to LifeTime Analytics for detailed analysis.

* High values are highlighted in red, and affected apps, modules, and patterns display an icon for easy identification.

For more information on how to enable performance analytics, refer to [Enable analytics for an environment](enable-analytics-for-an-environment.md).

## Prerequisites {#prerequisites}

Before you connect your performance data with Code Quality, ensure you meet the following requirements:

* LifeTime 11.35.0 or higher

    <div class="info" markdown="1">

    If you enabled the Technical Preview of performance analytics for Mobile and Reactive Web apps, available from LifeTime 11.31.0, your connection to Code Quality keeps working. You can upgrade to LifeTime 11.35.0 or higher at your own pace.

    </div>

* Platform Server 11.43.0 or higher in the environment where the apps you want to monitor are running

* Code Quality probes version 6.0.0 or higher published on the LifeTime and Code Analysis environments. Refer to [How does Code Quality work](manage-tech-debt/how-works.md) for details.

* Performance analytics is enabled for the target environment. Refer to [Enable analytics for an environment](enable-analytics-for-an-environment.md) for details.

* You have the following permissions:

    * The **Administrator role** in LifeTime, to enable Code Quality integration

    * **Open and Debug Applications** permission (or higher) to access runtime performance data in your findings. For more information, refer to [Open findings report](manage-tech-debt/how-works.md#open-findings).

## Set up the Code Quality integration {#setup}

If you are setting up Code Quality for the first time, you need to [register your infrastructure](#new). Otherwise, [update your existing registration](#existing) to enable Code Quality to use runtime performance data.

### New registration {#new}

To register your infrastructure, follow the steps in [Register and setup your infrastructure in Code Quality](manage-tech-debt/how-setup.md#register).

### Existing registration {#existing}

If you've already registered your infrastructure, follow these steps:

1. [Update your Code Quality probes](manage-tech-debt/how-update-probes.md) to version 6.0.0 or higher.

1. Go to **LifeTime** > **Plugins** > **Code Quality**.

1. Click **Configuration**.

1. Configure the **Runtime Performance** probe by selecting the environment to monitor as the **Target environment**.

    OutSystems recommends using the **production environment** as it contains metrics from user behavior which may surface issues that may not be visible in non-production environments.

1. Click **Save and update**.

After completing these steps it may take up to 12 hours for your runtime performance data to appear in Code Quality. This is because a synchronization needs to occur for data to be sent to the Code Quality SaaS.

## Understanding data differences {#data-differences}

When using runtime performance data from LifeTime Analytics in Code Quality, you may notice differences between the two systems. These differences are expected and reflect their different purposes and synchronization cycles.

* **Separate probe environments:** The **Runtime Performance** environment must be different from the **Code Analysis** environment. Fixing an issue in the Code Analysis environment doesn't immediately resolve it in the Runtime Performance environment. You won't see the issue in Code Quality anymore, even though it still exists in the Runtime Performance environment.

* **Values in Code Quality don't match LifeTime Analytics:** The average runtime duration shown on a finding might differ from LifeTime Analytics since LifeTime Analytics synchronizes application performance data every 15 minutes while Code Quality has its own synchronization cadence.

* **Some values on LifeTime Analytics do not show up in Code Quality:** Code Quality displays runtime performance data only when there is a relevant finding and runtime performance data from the past **7 days** is available in LifeTime Analytics. For broader insights on runtime performance across your infrastructure, refer to [Troubleshoot the performance of an application](troubleshoot-the-performance-of-an-application.md).

## Troubleshooting {#troubleshoot}

### You cannot choose the same environment for the code analysis probe and runtime performance probe {#same-environment}

This selection is not supported. Choose a different environment for the runtime performance probe.

### No environments are listed in the runtime performance probe dropdown {#no-environments}

Ensure there is at least one environment other than the one you chose for code analysis where you've enabled LifeTime Analytics.

### You have chosen an environment and allowed synchronization, but no data appears in Code Quality {#no-data-sync}

First, verify that you can [view the collected data in LifeTime Analytics](enable-analytics-for-an-environment.md#view-data). If data appears correctly, Code Quality needs a synchronization to occur before it can request runtime performance data. During this sync, LifeTime notifies the Code Quality SaaS that you've configured the runtime performance probe. After this notification, the Code Quality SaaS starts collecting runtime performance data from your probes.

The runtime performance probe only collects data from the past 7 days. Code Quality only shows runtime performance data when you have findings. For more information, refer to [Understanding data differences](#data-differences).

### No filters are applied when you select **Analyze Technical Debt** {#no-filters}

Code Quality doesn't apply the app or module filter if you haven't configured it or if you've excluded it from analysis.

* Make sure you're logged in to the correct infrastructure before selecting **Analyze Technical Debt**.

* Confirm you didn't exclude the app or module from analysis.

### The Code Quality probe does not seem to be synchronizing properly or has errors {#probe-errors}

Refer to [Code Quality troubleshooting](manage-tech-debt/troubleshoot.md) for additional troubleshooting steps and [Code Quality FAQs](manage-tech-debt/faq.md) for frequently asked questions.

## Related resources {#related}

* [How performance is measured for Mobile and Reactive Web apps](how-app-performance-is-measured-reactive.md)
