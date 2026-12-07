---
summary: OutSystems 11 (O11) mobile app debugging covers upgrade failures, missing data, UI flicker, crashes, sync issues, and memory leaks.
tags:
  - Aggregates
  - Data Synchronization
  - Debugging
  - Logging
  - Mobile app
  - Performance
  - Troubleshooting
guid: 56836d39-dbcb-4b9d-ace8-4f89884a2771
locale: en-us
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/design/rEgQrcpdEWiKIORddoVydX/Managing-the-Applications-Lifecycle?node-id=3952-240&t=vO3Lqcn06Tcis4dv-1
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - unblock
topic:
  - diagnose-mobile-crashes
  - fix-missing-device-data
  - simulate-mobile-network-conditions
isautopublish: true
---

# Mobile app troubleshooting and debugging scenarios examples

In this article, you can find information on a few possible Mobile Application scenarios requiring troubleshooting and debugging. You can find a summary of the most common causes and the suggested Tools and techniques to apply for each one of the scenarios.

## Mobile app fails to upgrade

* **Common causes**

    When there a release of a new version of a Mobile app, a few things happen on the device when that app is upgraded:

    * Download and installation of new JS files, CSS files, and other resources. Any issue with these operations causes the upgrade to fail (for example, if some expected files are missing on the device or resource files aren't available server-side).

    * Execution of SQL scripts on the device to update the database, if the Mobile App uses local storage (this may include changes to Tables or Columns definitions). Any issue encountered during this step also causes the upgrade to fail.

* **Useful Tools & techniques**

    Tools that allow you to review logs are typically the most useful in this situation. The screenshot below shows a log entry indicating that a Column length change caused an error during the upgrade process, as existing data exceeds the new Column length:

    ![Log entry indicating a column length change error during the mobile app upgrade process.](images/OutSystems_provides_rich_13.png "Log Entry Showing Column Length Error During Upgrade")

## Expected data not showing up in the app

* **Common causes**

    * The definition of a Local Aggregate is incorrect (incorrect JOIN type, etc.).

    * There is an issue with the data itself.

    * The synchronization process responsible for updating the data isn't working properly.

* **Useful Tools & techniques**

    * Service Studio debugger: Allows you to examine the output of Aggregates.

    * Stetho Plugin: Allows you to examine the data present in the device local storage and run manual SQL queries on the local storage Tables if needed.

        The screenshot below shows a SQL query in Stetho where all records have IsActive set to 0 (False). The Aggregate on the client side has a filter condition set to IsActive = True. This explains why no data shows in the app UI.

        ![SQL query result in Stetho showing records with IsActive set to 0, explaining missing data in the app UI.](images/OutSystems_provides_rich_14.png "SQL Query Result in Stetho Plugin")

## Unwanted UI flicker

* **Common causes**

    * JavaScript and Events execution/triggering timing issues.

    * Different CSS directives being applied at various points in time.

    * Changing variables trigger unexpected React UI update at inopportune moments.

* **Useful Tools and techniques**

    * Safari or Chrome Developer Tools typically provide a great starting point to investigate.

Tip: To look at the UI flicker in 'slow motion’, edit the transition durations in the base CSS file to slow down transitions:

![CSS file snippet showing transition duration values to be changed for debugging UI flicker.](images/OutSystems_provides_rich_15.png "CSS File with Transition Duration")

In this example, as shown in the screenshots that follow:

1. Slowing down the animation allows to see that the list elements seem to ‘shrink’ at the end of the transition.

1. Inspecting the UI gives the ID of a `<div>` element, which in turns leads to a class name (list-item).

1. It's now visible that the CSS attached to the 'Flow the Screen' is part of 'has a class' definition that changes the padding values, which is the reason for the ‘flicker’!

![Animated GIF demonstrating UI flicker during list element transition in a mobile app.](images/OutSystems_provides_rich_16.png "UI Flicker Animation")

![Screenshot of UI inspection highlighting a div element and associated CSS class causing flicker.](images/OutSystems_provides_rich_17.png "UI Inspection Revealing CSS Class")

## Mobile app crashes

* **Common causes**

    * Memory leak leading to memory exhaustion and crash

    * Severe error triggered by native code leading to crash

* **Useful Tools and techniques**

    * Here, logs are going to be a useful source of information. Multiple tools can help access those:

        * The platform IDEs (Android Studio, which includes Logcat, and Xcode)

        * Other Tools that allow to review device logs, like macOS Console

        * The Error Log in Service Center, for unexpected shutdown records

        * Google Play Console and App Store Connect, for the crash details of released apps

The screenshot below shows an example of using the Logcat module of Android Studio to realize that a Plugin is causing this application to crash:

![Logcat output in Android Studio showing a plugin causing the mobile app to crash.](images/OutSystems_provides_rich_18.png "Logcat Output in Android Studio")

When an app built with MABS 13 or later stops while in use, it sends an unexpected shutdown record to the Service Center Error Log at the next launch. The record has **Source** `UnexpectedStop` and tells you that the app stopped, but not why. For the stack trace of a crash in a released app, use the crash reports in Google Play Console and App Store Connect. Apps built with MABS 12 and earlier send a crash record with **Source** `OSCrashHandler`.

For more information about unexpected shutdown records and crash details, refer to [Find and troubleshoot crashes in your mobile app](find-troubleshoot-crashes.md).

## Intermittent data loss reported by users

* **Common causes**

    * The communication exception isn't handled properly in client-side code.

    * The synchronization process responsible for updating the data isn't working properly.

* **Useful Tools and techniques**

    If you suspect a synchronization issue that occurs only under degraded network conditions, use a tool like Charles to simulate an unreliable network and test the Mobile App. The screenshot below shows a synchronization action that fails when the app runs under a simulated degraded network connection:

    ![Screenshot of Charles tool showing a failed synchronization action under simulated degraded network conditions.](images/OutSystems_provides_rich_20.png "Failed Synchronization Action in Charles")

## Abnormal memory consumption reported by users when using the app

* **Common causes**

    * Memory leak that slowly consumes available memory

    * Actions that take a long time to process because of suboptimal business logic or other trying to process too much data in one operation

    * Serialize and deserialize operations on large data sets/objects

* **Useful Tools and techniques**

    Any Tool that allows to profile memory usage as the app is running is helpful in this scenario. Start with the easiest Tool, typically the Developer Tools of Chrome or Safari. In the screenshot below, the Timeline feature of Chrome Developer Tools is used to generate a recording while navigating between a few Screens in the application. The recording clearly shows how allocated memory grows significantly as we move from one Screen to another:

    ![Memory timeline from Chrome Developer Tools showing increasing JavaScript heap size during page transitions.](images/OutSystems_provides_rich_21.png "Chrome Developer Tools Memory Timeline")

    The Memory Tool of Chrome Developer Tools lets you take snapshots of the memory usage at different points in time and compare them. You can also force the Garbage Collector to run to help confirm a memory leak

    ![Memory snapshot comparison in Chrome Developer Tools indicating a potential memory leak.](images/OutSystems_provides_rich_22.png "Memory Snapshot Comparison in Chrome Developer Tools")

<div class="info" markdown="1">

A typical symptom reported by users of abnormal memory consumption might be that the application gets sluggish as the user keeps interacting with it over an extended period of time.

</div>
