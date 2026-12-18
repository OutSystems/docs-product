---
summary: InAppBrowser plugin for OutSystems 11 (O11) opens URLs in web views, system browsers, or external browsers and handles browser events.
guid: 4ebc33f6-62ca-4c89-9c52-2e3d43f31f62
locale: en-us
app_type: mobile apps
platform-version: o11
figma: https://www.figma.com/design/jSgZ0l0unYdVymLxKZasno/Extensibility-and-Integration?node-id=3732-79&t=Ib80O7AL6sHpUAoc-0
tags:
  - Android
  - Cordova
  - Events
  - iOS
  - Mobile app
  - Native App
  - Plugins
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - understand
  - apply
topic:
  - close-inappbrowser-sessions
  - handle-inappbrowser-events
  - open-inappbrowser-urls
isautopublish: true
---

# InAppBrowser plugin

<div class="info" markdown="1">

Applies only to Mobile Apps.

</div>

This documentation page applies to version 3.0.0 of the plugin and onwards.

Use the InAppBrowser plugin to open external URLs directly in your application, either within a web view, or a system in-app browser (Custom Tabs for Android and SafariViewController for iOS). You can also use the plugin to open URLs in the device's default browser.

All three browser targets of the plugin behave like standard web browsers, and can't access Cordova APIs. For this reason, use the plugin to show third-party (untrusted) content, instead of loading it into the main Cordova WebView. The plugin's browser targets aren't subject to the navigation allowlist of the main WebView. The network settings of the app still apply, for example cleartext HTTP is only available when the app allows it.

In apps built with MABS 13 or later, the main WebView only loads pages from the app's own host. A **RedirectToURL** destination or a link that points to another host opens in the device's default browser instead of the WebView. To show external content inside your app, use one of the plugin's browser targets. To embed content from another host in the main WebView, for example in an iframe, add that host to `network.allowNavigation` in the extensibility configurations of the app. For more information, refer to [Configure Accessible Domains for Your Mobile App](../../../deploying-apps/mobile-app-packaging-delivery/customize-mobile-app/configure-accessible-domains.md#allow-navigation).

As a good practice, verify that the plugin is available in the app. Use the **Logic > Client Actions > InAppBrowserPlugin > CheckInAppBrowserPlugin** action to check for the plugin's availability before using other plugin actions. If the plugin isn't available to the app, display an error to your users.

The **CheckInAppBrowserPlugin** can return a warning with code "OS-PLUG-IABP-0002" that means you're using an older version of the native (Cordova) plugin. In other words, you updated the plugin in your environment but didn't generate a new native build. We recommend building and distributing a new version of your app.

<div class="info" markdown="1">

To learn how to install and reference a plugin in your OutSystems apps, and how to install a sample app, see [Adding plugins](../intro.md#adding-plugins).

</div>

## Open a URL in a web view inside the app

To create the logic to open a URL in a web view, follow these steps in Service Studio:

1. Go to **Logic > Client Actions > InAppBrowserPlugin** and drag the **OpenInWebView** action to your flow.

    ![Screenshot showing the OpenInWebView action in Service Studio's client actions for the InAppBrowser Plugin](images/open-in-web-view-ss.png "Service Studio Client Actions for InAppBrowser Plugin")

1. Pass in the URL you want to open, as a **Text**, in the **URL** input parameter of the **OpenInWebView**.

1. Optionally, you can set the **Options** input parameter, passing in a structure of type **WebViewOptions**.

1. As a good practice, you should handle the result of calling the action by checking the **Success** output parameter. If any errors or warnings occur, you can check them using the **Error** and **Warning** output parameters.

Here's the result of opening a URL in the web view, on Android:

![Screenshot of a URL opened in a web view on an Android device](images/web-view-android.png "Web View on Android")

## Open a URL in a system browser inside the app

To create the logic to open a URL in a system browser (SafariViewController for iOS and Custom Tabs for Android), follow these steps in Service Studio:

1. Go to **Logic > Client Actions > InAppBrowserPlugin** and drag the **OpenInSystemBrowser** action to your flow.

    ![Screenshot showing the OpenInSystemBrowser action in Service Studio's client actions for the InAppBrowser Plugin](images/open-in-system-browser-ss.png "Service Studio Client Actions for InAppBrowser Plugin")

1. Pass in the URL you want to open, as a **Text**, in the **URL** input parameter of the **OpenInSystemBrowser**.

1. Optionally, you can set the **Options** input parameter, passing in a structure of type **SystemBrowserOptions**.

1. As a good practice, you should handle the result of calling the action by checking the **Success** output parameter. If any errors or warnings occur, you can check them using the **Error** and **Warning** output parameters.

Here's the result of opening a URL in the system browser, on iOS:

![Screenshot of a URL opened in a system browser on an iOS device](images/system-browser-ios.png "System Browser on iOS")

## Open a URL in an external browser outside the app

To create the logic to open a URL in an external browser, outside the your app, follow these steps in Service Studio:

1. Go to **Logic > Client Actions > InAppBrowserPlugin** and drag the **OpenInExternalBrowser** action to your flow.

    ![Screenshot showing the OpenInExternalBrowser action in Service Studio's client actions for the InAppBrowser Plugin](images/open-in-external-browser-ss.png "Service Studio Client Actions for InAppBrowser Plugin")

1. Pass in the URL you want to open, as a **Text**, in the **URL** input parameter of the **OpenInExternalBrowser**.

1. As a good practice, you should handle the result of calling the action by checking the **Success** output parameter. If any errors or warnings occur, you can check them using the **Error** and **Warning** output parameters.

Here's the result of opening a URL in the external browser, on Android (Google Chrome):

![Screenshot of a URL opened in an external browser on an Android device](images/external-browser-android.png "External Browser on Android")

## Handle browser events

Your app can handle events triggered when the browser finishes loading a URL, when navigation occurs, and when the user closes the browser.

To enable this functionality, use the **InAppBrowserEvents** block. This block allows you to handle the following events:

* **OnBrowserPageLoaded**: Triggered when the browser finishes loading a page.
* **OnBrowserPageNavigationCompleted**: Triggered when navigation within the browser is completed.
* **OnBrowserClosed**: Triggered when the browser is closed by the user.

Add the **InAppBrowserEvents** block to every screen where you want these events to be handled.

<div class="info" markdown="1">

* **OnBrowserPageLoaded** and **OnBrowserClosed** apply only to the **OpenInWebView** and **OpenInSystemBrowser** actions.
* **OnBrowserPageNavigationCompleted** applies only to the **OpenInWebView** action.

</div>

## Close (only applies to OpenInWebView and OpenInSystemBrowser)

The plugin also offers a **Close** client action that you can use to automatically close the browser, provided that it was open with either the **OpenInWebView** or **OpenInSystemBrowser** actions.

To create the logic to close an open browser, follow these steps in Service Studio:

1. Go to **Logic > Client Actions > InAppBrowserPlugin** and drag the **Close** action to your flow.

    ![Screenshot showing the Close action in Service Studio's client actions for the InAppBrowser Plugin](images/close-browser-ss.png "Service Studio Client Actions for InAppBrowser Plugin")

1. As a good practice, you should handle the result of calling the action by checking the **Success** output parameter. If errors or warnings occur, you can check them using the **Error** and **Warning** output parameters.

## Opening HTTP URLs with OpenInWebView on Android

To enable your app to open HTTP URLs in the web view, set the **InAppBrowserCleartextTrafficPermitted** preference in your app's Extensibility Configurations, as follows:

```json
        {
            "preferences": {
                "android": [
                    {
                        "name": "InAppBrowserCleartextTrafficPermitted",
                        "value": true
                    }
                ]
            }
        }
```

## Adding necessary permissions to upload files within the web view on iOS

To allow users to upload photos or videos in a page opened in a web view (using **OpenInWebView**), you may need to configure specific iOS usage descriptions. If the web page gives users the option to capture new photos or videos, you must add the iOS usage descriptions for the camera and microphone to your app.

To add the necessary usage descriptions, set the following preferences in the Extensibility Configurations of your app, passing the descriptions you wish to include in the **value** field:

```json
        {
            "preferences": {
                "ios": [
                    {
                        "name": "NSCameraUsageDescription",
                        "value": "This app uses the camera to take photos and record videos."
                    },
                    {
                        "name": "NSMicrophoneUsageDescription",
                        "value": "This app uses the microphone when recording videos."
                    }
                ]
            }
        }
```
