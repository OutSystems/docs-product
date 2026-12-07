---
summary: Mobile app crash troubleshooting in OutSystems 11 (O11) with unexpected shutdown records in Service Center and crash details in the store consoles.
tags:
  - Android
  - Debugging
  - iOS
  - Logging
  - Mobile app
  - Monitoring
  - Troubleshooting
guid: d8ba4656-572d-4ca5-a788-f6df38c2a862
locale: en-us
app_type: mobile apps
platform-version: o11
figma:
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service center
coverage-type:
  - understand
  - unblock
topic:
  - diagnose-mobile-crashes
  - native-app-shell-logs
  - mobile-native-crash-reporting
isautopublish: true
---

# Find and troubleshoot crashes in your mobile app

<div class="info" markdown="1">

Applies only to Mobile Apps.

</div>

When your mobile app stops unexpectedly, the information you need is in more than one place. Service Center tells you that an app stopped while it was in use. The store consoles hold the stack trace of a crash in a released app. On a device or simulator that you're developing on, the platform tools show the crash as it happens.

This article explains what each source tells you and where to find it.

## Unexpected shutdown records {#unexpected-shutdown-records}

Apps built with MABS 13 or later send an unexpected shutdown record to Service Center at the next launch after the app stopped while it was in use. Both Android and iOS apps send these records.

An unexpected shutdown means that the app was in the foreground and stopped without the user closing it. The cause can be a crash, the operating system ending the app to free memory, or the device battery running out. An unexpected shutdown record doesn't tell you which of these happened.

### Find unexpected shutdown records in Service Center {#find-records}

Unexpected shutdown records are in the Error Log of Service Center, under **Monitoring** > **Errors**. Each record has the following values:

* **Module**: The module of your app.
* **Source**: `UnexpectedStop`.
* **Message**: "The app stopped unexpectedly the last time it was in use. For details, see Google Play Console or App Store Connect."

### Build and device keys in unexpected shutdown records {#record-keys}

The details of an unexpected shutdown record list the device and build information under **Environment Information**. The following keys appear only on unexpected shutdown records and help you tell development activity apart from shutdowns in production:

* `BuildType`: The build configuration of the app, `debug` or `release`. Apps that you generate with the **Debug** build type on Android or the **Development** build type on iOS show `debug`. Apps that you generate with the other build types show `release`.
* `Simulator`: `true` when the app detects that it runs on an iOS simulator or an Android emulator, and `false` on a physical device.

The record also carries the device context that the native app shell adds to its error logs, such as `DeviceModel`, `OperatingSystem`, `AppVersionName`, `AppVersionCode`, `NetworkStatus`, and `DeviceUUID`. Use `AppVersionName` and `AppVersionCode` to group the records by release.

## Crash details for released apps {#crash-details-released-apps}

For the stack trace of a crash in a released app, use the crash reports in the store consoles. Store builds of apps built with MABS 13 or later don't require you to upload a mapping file or debug symbols.

In Google Play Console, crashes are under **Monitor and improve** > **Android vitals** > **Crashes and ANRs**. The app bundle that MABS generates includes the R8 mapping file, and Google Play takes it automatically to de-obfuscate the stack traces. To check that Google Play has the file for a release, go to **Test and release** > **App bundle explorer** > **Downloads**, which lists the ReTrace mapping file.

For iOS apps, Xcode shows crash reports in **Window** > **Organizer** > **Crashes**, where you can filter by version and build. In App Store Connect, crashes that TestFlight testers share are in the app's **TestFlight** tab, under **Feedback** > **Crashes**. Both show symbolicated stack traces, because the App Store build that MABS generates includes the app's symbols.

Service Center can show unexpected shutdown records with no matching crash in the store consoles, for the following reasons:

* The consoles collect crashes only from apps installed from the store or from a test track, such as TestFlight or a Google Play testing track. A build that you install from a QR code or by direct download isn't expected to report to the consoles.
* TestFlight feedback shows only the crashes that the tester chose to share.
* Crashes reach the consoles after a delay, which can be more than a day.
* Some shutdowns aren't crashes, such as the operating system ending the app to free memory or the battery running out. These shutdowns produce a record but no crash report.

## Crashes during development {#crashes-during-development}

The app detects unexpected shutdowns in every build, including debug builds, and on simulators and emulators. A crash during development without a debugger attached produces an unexpected shutdown record.

For the crash details during development, use the platform tools, such as Logcat in Android Studio for Android, and Xcode or the macOS Console app for iOS. For more information about these tools, refer to [Extending your toolbox](extended-toolkit.md).

## Related resources {#related-resources}

For more information about crash reports in the store consoles and in Firebase Crashlytics, refer to the following resources:

* [View crashes and application not responding errors](https://support.google.com/googleplay/android-developer/answer/9859174) in the Google Play Console Help
* [Acquiring crash reports and diagnostic logs](https://developer.apple.com/documentation/xcode/acquiring-crash-reports-and-diagnostic-logs) in the Apple Developer Documentation
* [Crash Reporting](https://www.outsystems.com/forge/Component_Overview.aspx?ProjectId=10705) plugin in Forge
