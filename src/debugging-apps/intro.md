---
summary: Debugging apps in OutSystems 11 (O11) Service Studio using breakpoints, step-by-step execution, mobile targets, and proxy or farm environment setups.
tags:
  - Android
  - Debugging
  - Infrastructure
  - iOS
  - Mobile app
  - Traditional Web
  - Troubleshooting
locale: en-us
guid: 78def0b5-863d-4d58-8ea0-bb9f28bf1ef8
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/design/iBD5yo23NiW53L1zdPqGGM/Developing-an-Application?node-id=280-129
audience:
  - Developer
  - Front-end developer
  - Platform administrator
outsystems-tools:
  - service studio
coverage-type:
  - understand
  - apply
  - unblock
topic:
  - browser-first-debugging
  - debug-app-logic
  - debug-routing-issues
isautopublish: true
---

# Debugging apps

Debug your app in Service Studio by pausing the execution at [breakpoints](breakpoints.md), specific points in a module, and then running the logic step-by-step. This lets you find any issues in your logic design.

The [Debugger tab](debugger-ui-reference.md) shows app information like variable and runtime values. It also shows the current debugging context (current [thread](threads.md), event name, UI flow, screen and action, when applicable. Use the debugger commands available in the Debugger Toolbar and in the Debugger menu.

![Screenshot of the initial debugger interface in OutSystems Service Studio](images/debugger-intro-ss.png "Debugger Introduction in Service Studio")

## How to debug your app

To debug your app, do the following in Service Studio:

1. Click the 1-Click Publish button to save the latest changes in the module before debugging.

1. Set one or more [breakpoints](breakpoints.md) in the module you're debugging.

1. Before debugging a **native mobile app**, choose a debugging target in the [Debugger tab](debugger-ui-reference.md): Android, iOS, or Google Chrome which emulates a device. The section [Mobile Debugging Scenarios](#mobile-debugging-scenarios) includes further details about the different targets. If you're debugging a **mobile app distributed as a PWA**, select **Emulate using Google Chrome** in **Debugger** > **Debug Setup**.

    ![Debugger tab in Service Studio showing options for native mobile app debugging](images/debugger-tab-ss.png "Debugger Tab in Service Studio")

1. Start debugger by clicking the **Start Debugging** button in the [Debugger tab](debugger-ui-reference.md) or by selecting **Debug in the Public Area** in the Debugger menu. When you're debugging mobile apps using the Google Chrome target, Service Studio opens a dedicated Chrome browser instance for debugging only.

    Note: To also open a browser when starting a debug session in a **web application**, check the **Open in new browser window** option in the **Debug Setup** tab.

    ![Debug setup options in Service Studio for web applications](images/debug-setup-tab-web-ss.png "Debug Setup for Web Applications")

1. Do some tasks in the module, up to a point when the execution runs into a breakpoint and suspends.

1. When you switch to the Service Studio window, the flow or screen containing the element with the breakpoint shows on the canvas. Service Studio selects the element with the breakpoint and marks it with the ![Icon indicating an active debug request in OutSystems Service Studio](images/overlay-active-request-ss.png "Debug Icon") debug icon.

1. The execution context shows in the **Threads** tab of the **Debugger** tab, marked with the ![Icon indicating the current thread in OutSystems Service Studio](images/overlay-active-request-ss.png "Current Thread Icon") current thread icon, showing the current execution stack of the module elements. The **Debugger** tab also shows additional information you can explore.

1. After analyzing the runtime values at that execution point, you can continue running the app by:

    * Selecting one of the commands available for advancing the execution of the application logic: ![Continue command icon in the debugger toolbar of OutSystems Service Studio](images/toolbar-button-continue-ss.png "Continue Command Icon") **Continue**, ![Step Over command icon in the debugger toolbar of OutSystems Service Studio](images/toolbar-button-step-over-ss.png "Step Over Command Icon") **Step Over**, ![Step Into command icon in the debugger toolbar of OutSystems Service Studio](images/toolbar-button-step-into-ss.png "Step Into Command Icon") **Step Into** or ![Step Out command icon in the debugger toolbar of OutSystems Service Studio](images/toolbar-button-step-out-ss.png "Step Out Command Icon") **Step Out**. The execution point advances according to the command you run.

    * Right-clicking an element on the canvas (or in the module tree) and selecting the **Continue To Here** option in the context menu. The execution continues until it reaches that element on the canvas.

In some scenarios you need to [debug some functionality exposed by another module](debug-producer-modules.md) (called a producer module).

While developing **Traditional Web apps** you can also [debug modules in your Personal Area](public-personal-areas.md). This lets you test your changes separately from other developer's changes in the same module.

## Mobile debugging scenarios {#mobile-debugging-scenarios}

There are different ways of debugging a mobile app that help you discover, understand, and fix issues. You can debug your mobile app in one of the following ways:

* **Emulate the mobile app using the Google Chrome browser on your PC**

    Use the Chrome browser on your computer to debug your mobile app if you don't need to run native plugins, because native plugins can't run on a personal computer. This option is convenient to test the logic of the app. To check the performance or experience of the mobile app, test it on a real mobile device. Also use this scenario if all the native plugins in the app have action wrappers that return mock data when the plugin isn't available. For more information, refer to the best practices topic on [creating wrapper actions for native plugins](https://success.outsystems.com/documentation/best_practices/development/outsystems_mobile_best_practices/#Define-Fallbacks-for-Your-Native-Plugins).

* **Install the mobile app on a device**

    Test the mobile app directly on a device as your users would run it. It's the best place to test the performance and experience of your app. You can do it on an iOS or Android device. Generate the native app package in Service Studio using the Debug (Android) or Development (iOS) build type, and install it on the device. Then follow the steps for your device platform and computer operating system.

    * **To test a mobile app on an iOS device running on Service Studio:**

        1. On your **Windows computer**, install [iTunes](https://www.apple.com/itunes/download/) (this step is not necessary if you're running Service Studio on a MacOS computer).

        1. On your **device**, turn the **Web Inspector** option **On**.

            For detailed instructions, refer to [Troubleshoot Debugger Connection Issues](troubleshoot-debugger-connection.md#web-inspector-is-not-enabled-on-your-device).

        1. Connect your device to the computer using a USB cable.

            The **Trust This Computer** popup is displayed on your device.

        1. Click **Trust** to allow debugging on the device.

    * **To test a mobile app on an Android device**:

        1. On your **device**, turn [USB debugging On](https://developer.android.com/studio/debug/dev-options.html#enable).

        1. Connect your mobile device to the computer using a USB cable.

            The **Allow USB debugging** popup is displayed.

        1. Click **Allow** to allow debugging on your device.

For more information, refer to [Troubleshoot Debugger Connection Issues](troubleshoot-debugger-connection.md).

To troubleshoot [app crashes](../monitor-and-troubleshoot/troubleshoot-debugging-mobile/find-troubleshoot-crashes.md) or a plugin, or to check the native code of apps, debug your apps with the mobile platform's native tools. Use Android Studio for Android and Xcode for iOS. Before debugging with the native tools, generate a mobile package with the `Debug` (Android) or `Development` (iOS) build type.

<div class="info" markdown="1">

For more information, refer to [Solve Common Mobile App Development Issues](../monitor-and-troubleshoot/solve-common-mobile-app-development-issues.md) and [Best Practices](../building-apps/mobile-best-practices/mobile-best-practices.md). These resources have useful tips that might save you some troubleshooting time.

</div>

## Working with dates and times

When debugging an app and checking the values of the Date Time data type, keep in mind the following:

* During debugging, Service Studio shows UTC date and time in the debugger.
* In the client UI, the date and time are in the timezone of the client.
* On the server, the date and time are in the timezone of the server.

You can read more about timezones in [Available Data Types](../ref/data/data-types/available-data-types.md#date-time-notes).

## Debugging in proxy scenarios and farm Environments

In environments with multiple front-end servers behind a load balancer or a proxy server, unmatched origin IP addresses can cause debugging issues. When a debug session starts, the platform associates it with the developer's origin IP address. By default, it stops only at breakpoints for requests from that same IP address. If the developer's requests reach the server through a proxy, or through a pool of proxy or NAT addresses with a different or rotating origin IP, the platform silently skips the breakpoint. The request runs to completion without stopping. Debugging then appears intermittent, stopping only for the requests whose origin IP matches the one registered for the session.

Here are the types of apps that are subject to the origin-IP restriction:

* Reactive web apps
* Progressive web apps (PWAs)
* Traditional web apps
* Mobile apps emulated in a browser are subject to the origin-IP restriction.

<div class="info" markdown="1">

Native mobile apps running in the OutSystems mobile app native shell are not affected by this origin-IP restriction. Their breakpoints are honored regardless of the origin IP address.

</div>

To debug the affected apps reliably behind a proxy or load balancer, use one of the following approaches:

* Make the developer's real origin IP address resolvable and stable. Add the proxy IP address to the trusted proxy addresses in **Service Center** > **Administration** > **Security** > **Network Security** so the platform resolves the real client IP from the forwarded headers instead of the proxy IP. Also ensure the developer's traffic egresses through a single, stable IP address for example, a single NAT or VPN gateway rather than a pool of addresses.

* **Allow debugging from any IP address.** If a stable origin IP address can't be guaranteed, enable the corresponding platform configuration so breakpoints are honored regardless of the origin IP address. In [Factory Configuration](../setup-infra-platform/setup/factory-config.md), open the **Platform Configurations** tab and enable:

    * **Allow Debugging Reactive Apps From Any IP** — for Reactive Web apps, PWAs, and mobile apps emulated in a browser.
    * **Allow Debugging Traditional Apps From Any IP** — for Traditional Web apps.

    Both configurations are disabled by default.

    <div class="warning" markdown="1">

    When these settings are enabled, two developers debugging the same app at the same time results in unexpected behavior, as one developer's debug session interferes with the other's. Enable these settings only in controlled development environments.

    </div>

In farm setups, the load balancer doesn't guarantee that a user's requests reach the same front-end server, which complicates debugging. Configure the load balancer to redirect users based on immutable criteria for effective debugging. Alternatively, distribute users across front-ends manually, or use DNS load balancing, to reduce this issue.

<div class="info" markdown="1">

In earlier Platform Server versions, breakpoints in Reactive Web and mobile apps were honored regardless of the origin IP address. If Reactive Web app debugging stopped working after a Platform Server upgrade in a proxy or farm environment, this origin-IP restriction is the likely cause. Use one of the approaches described earlier in this section to restore that behavior.

</div>

<div class="info" markdown="1">

Proxy scenarios are supported in self-managed environments. However, there is no option to add trusted proxy addresses in OutSystems Cloud installations.

</div>

## Debugging with redirect rules

When debugging an app that has a redirect rule (e.g., `oldurl/module -> newurl/module`), always connect Service Studio to the **new URL** (`newurl`). Attempting to connect to the old URL may result in debugging issues.
