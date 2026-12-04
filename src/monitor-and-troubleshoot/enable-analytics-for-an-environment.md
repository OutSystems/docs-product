---
summary: Enable LifeTime Analytics for an environment in OutSystems 11 (O11) to monitor the performance of Reactive, Mobile, and Traditional Web apps.
tags:
  - Deploy
  - Mobile app
  - Monitoring
  - Performance
  - Platform Server
  - Traditional Web
  - Web
locale: en-us
guid: 7257acb7-f5f1-46a9-a047-ff5a439ae49c
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/rEgQrcpdEWiKIORddoVydX/Managing%20the%20Applications%20Lifecycle?node-id=267:124
audience:
  - Platform administrator
outsystems-tools:
  - lifetime
  - forge
topic:
  - analytics-data-retention-o11
  - enable-environment-analytics
coverage-type:
  - apply
  - understand
isautopublish: true
---

# Enable analytics for an environment

<div class="info" markdown="1">

Performance analytics is available for Mobile and Reactive Web apps from **LifeTime 11.35.0**.

</div>

OutSystems [collects analytics](troubleshoot-the-performance-of-an-application.md) about the end-user experience of all applications running in the Production environment, but you can also enable analytics in other environments. For example, enable it in the Quality Assurance environment to detect performance issues while key users test an app, before you deploy the app to Production.

This guide describes the prerequisites and steps to enable and configure analytics for an environment.

## Prerequisites {#prerequisites}

Before you enable analytics for an environment, verify that the following requirements are met:

* You have the **Administrator role** in your infrastructure.

* To monitor **Mobile and Reactive Web apps**, you must have:

    * LifeTime 11.35.0 or higher

        <div class="info" markdown="1">

        If you enabled the Technical Preview of performance analytics for Mobile and Reactive Web apps, available from LifeTime 11.31.0:

        * Performance analytics keeps working as is. You can upgrade to LifeTime 11.35.0 or higher at your own pace.

        * LifeTime keeps your current monitoring configuration for each environment.

        * After you upgrade to LifeTime 11.35.0, you need to [apply settings](#apply-settings) and [republish](#publish) the monitored apps in each monitored environment.

        </div>

    * Platform Server 11.43.0 or higher in the environment where the apps are running

## Step 1. Enable analytics in the environment {#enable}

Follow these steps to enable analytics in an environment:

1. In your **LifeTime** console (`https://<lifetime_env>/lifetime`), go to the **Analytics** tab.

1. Click the **Configuration** link below the name of the current environment.

1. On the **Analytics Configuration** page, turn on the toggle of the environment where you want to enable analytics.

    ![Screenshot of the Analytics Configuration page with the toggle switched on to enable analytics for the Quality Assurance environment](images/enable-analytics-for-an-environment.png "Enabling Analytics in the Quality Assurance Environment")

## Step 2. Confirm the apps to monitor {#app-monitoring}

By default, LifeTime Analytics monitors **all apps** in the environment where you enabled analytics.

<div class="info" markdown="1">

If you enabled the Technical Preview of performance analytics for Mobile and Reactive Web apps, your current app monitoring configuration is preserved when you upgrade to LifeTime 11.35.0. Otherwise, all Mobile and Reactive Web apps are monitored by default.

</div>

If you don't want to monitor all the apps in the environment, disable monitoring for individual apps by following these steps:

1. Go to **Analytics** > **Configuration**.

1. In the **Apps with Monitoring Enabled** list, find the app you want to disable monitoring and click **Pause Monitoring**.

You can later [enable or disable monitoring](#adjust-monitoring) for any individual app.

## Step 3. Apply settings to the environment {#apply-settings}

To activate analytics, apply the settings to the environment. Follow these steps:

1. Go to the **Environments** tab.

1. For the environment where you enabled analytics, click its name to navigate to the Service Center console.

1. In Service Center console, go to **Administration > Environment Configuration**.

1. Click **Save and Apply Settings to the Factory**.

For more information about runtime settings, refer to [Change Runtime Settings for the Environment](../deploying-apps/apply-configurations.md#change-runtime-settings-for-the-environment).

## Step 4. (Optional) Adjust request sampling {#sampling}

<div class="info" markdown="1">

This step doesn't apply to Traditional Web apps.

</div>

By default, LifeTime Analytics collects 20% of requests. If you need more or less data detail for a mobile or reactive web app, you can [adjust the request sampling](how-app-performance-is-measured-reactive.md#adjust-sampling).

## Step 5. Publish your apps {#publish}

<div class="info" markdown="1">

This step doesn't apply to Traditional Web apps.

</div>

To activate app monitoring, deploy or republish each mobile or reactive web app you want to monitor in the environment.

## View the collected data {#view-data}

After you completed the above steps, LifeTime begins collecting performance data after the next synchronization. By default, this synchronization occurs every 15 minutes, so your first metrics typically appear within 15 minutes.

To view the collected data, follow these steps:

1. Go to **LifeTime > Analytics**.

1. Select the environment you want to monitor from the dropdown.

1. Locate your app in the **Applications** list and look for recent data points, such as latency and error rates.

    If data doesn't appear after 30 minutes, do the following:

    * Confirm the app is deployed and receiving user traffic. If needed, generate traffic manually.
    * Verify the [prerequisites](#prerequisites) are met.
    * Confirm you [applied the settings](#apply-settings) to the environment.
    * For Reactive and Mobile apps, confirm you [republished the app](#publish) after applying the settings.

Now that monitoring is enabled for your environment, connect your performance data with **Code Quality** and analyze code patterns related to performance issues. Refer to [Using performance analytics in Code Quality](lifetime-analytics-reactive-apps-cq.md) for further details.

## Adjust app monitoring {#adjust-monitoring}

In an environment with analytics enabled, you can enable or disable monitoring for individual apps at any time. Follow these steps to adjust the monitored apps in an environment:

1. Go to **LifeTime** > **Analytics** > **Configuration**.

1. Find the app you want to adjust monitoring:

    * To disable monitoring for an app, find it in the **Apps with Monitoring Enabled** list, and click **Pause Monitoring**.

    * To enable monitoring for an app, find it in the **Apps with Monitoring Disabled** list, and click **Resume Monitoring**.

    ![Analytics Configuration page with Resume Monitoring button](images/lifetime-analytics-configuration-resume-lt.png)

1. Republish the app in the environment.

    <div class="info" markdown="1">

    This step doesn't apply to Traditional Web apps.

    </div>

## Retention policy {#retention}

LifeTime Analytics has the capability to hold data only for a specific period (for example, for one month or one year), instead of holding all the data. LifeTime Analytics purges data older than the defined period daily. If you have your own analysis tool, you can use the [Performance Monitoring API](../ref/apis/performancemonitoring-api.md) to collect the data from LifeTime Analytics and keep in LifeTime Analytics only the most recent data.

By default, LifeTime Analytics holds all data, but you can adjust the data retention period in the "Platform Configurations" tab of the [Factory Configuration](https://www.outsystems.com/forge/25/) Application.

Once you define a value for the data retention period in Factory Configuration, you lose all data older than the defined period.

If you want to keep this data archive it in another table in your database before changing the data retention period.
