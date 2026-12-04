---
summary: LifeTime Analytics in O11 monitors Reactive, Mobile, and Traditional apps and helps you diagnose slow screens using client, network, and server metrics.
tags:
  - Mobile app
  - Monitoring
  - Performance
  - Screens
  - Traditional Web
  - Troubleshooting
locale: en-us
guid: 8b6d4c19-e002-4a96-b043-766b1b7e4024
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/rEgQrcpdEWiKIORddoVydX/Managing%20the%20Applications%20Lifecycle?node-id=267:126
audience:
  - Developer
  - Platform administrator
outsystems-tools:
  - lifetime
coverage-type:
  - understand
  - apply
  - unblock
topic:
  - lifetime-analytics
isautopublish: true
---

# Troubleshoot the performance of an application

<div class="info" markdown="1">

Performance analytics is available for Mobile and Reactive Web apps from **LifeTime 11.35.0**. For the complete prerequisites and steps to enable it, refer to [Enable analytics for an environment](enable-analytics-for-an-environment.md).

</div>

OutSystems collects analytics about the performance of your applications, so that you can easily pinpoint and fix performance bottlenecks. In the **Analytics** tab of your **LifeTime** console (`https://<lifetime_env>/lifetime`) you can monitor and analyze the following:

* **Real-time performance data:** Latency and error rates for your app screens and services

* **Client-side and server-side metrics:** Track both client-side actions and server-side request performance

* **Reactive and mobile screen loading behavior:** Understand the actual timing from screen initialization to readiness, accounting for parallel requests

* **Historical trends:** Track performance over time to detect degradation early

![Screenshot of the LifeTime Analytics tab showing options to explore application performance](images/troubleshoot-the-performance-of-an-application-1-lt.png "LifeTime Analytics Tab Overview")

You can drill down and see the performance of an application based on:

* **Client**, where you can also check the most used operating systems and browsers.
* **Network**, where you can check the most used network connections and data carriers.
* **Server**, where you can check for slow database queries and slow integrations.

This allows you to analyze the performance of your apps from end to end. For further details, see how performance is measured for [Mobile and Reactive Web apps](how-app-performance-is-measured-reactive.md) and for [Traditional Web apps](how-application-performance-is-measured.md).

OutSystems collects analytics about the end-user experience of all applications running in the Production environment. To turn on monitoring in other environments, refer to [Enable analytics for an environment](enable-analytics-for-an-environment.md).

<div class="info" markdown="1">

For Mobile and Reactive Web apps, you can also integrate with industry-leading monitoring platforms. Check some of the components available in [OutSystems Forge](https://www.outsystems.com/forge/), such as [New Relic RUM](https://www.outsystems.com/forge/component-overview/6848/new-relic-rum) or [Elastic RUM](https://www.outsystems.com/forge/component-overview/7341/elastic-rum).

</div>

## Example - troubleshoot a field services app

During the last couple of days, we received emails complaining about the performance of the Field Services app, a Traditional web app. End users are complaining about getting timeout messages when loading the Dashboard screen.

[Analytics is enabled](<enable-analytics-for-an-environment.md>) for all applications in Production, so we can find out what's going on. In the infrastructure management console, navigate to the **Analytics** tab.

Looking at the **Screens Getting Slower** card, we can confirm that the performance of the Dashboard screen in the Field Services application has decreased during the last week. Its [APDEX](<the-apdex-performance-score.md>) value has dropped by 17%. Select the Dashboard screen to see more details.

![Dashboard screen performance issue highlighted in the Screens Getting Slower card](images/troubleshoot-the-performance-of-an-application-2-lt.png "Screens Getting Slower Card")

We can see in the actions of the screen that the Preparation action has a low APDEX score.

Click on the Preparation screen to see the more information about this action.

![Details of the Preparation action with a low APDEX score indicating performance issues](images/troubleshoot-the-performance-of-an-application-3-lt.png "Preparation Action APDEX Score")

On the **Response Time Breakdown** card, check that most of the time is spent on the server.

This means that the problem is probably on the server-side. Click on the **Server** tab to check what's causing the server to take so long.

![Server Response Time Breakdown card showing the server as the main contributor to latency](images/troubleshoot-the-performance-of-an-application-4-lt.png "Server Response Time Breakdown")

On the [Slow Calls](how-application-performance-is-measured.md#about-slow-calls) card, we can see that the GetWorkOrdersByDate query is slow. This is the root cause of our problem.

We can now contact the DBA and let them know this query is having a negative impact on the user experience, and that the query should be optimized.

## Related resources

* [The APDEX Performance Score](the-apdex-performance-score.md)
* [Enable analytics for an environment](enable-analytics-for-an-environment.md)
