---
summary: Learn how to integrate and utilize the Barcode Plugin in OutSystems 11 (O11) for scanning various barcode formats in native mobile apps.
tags:
  - Android
  - Cordova
  - Forge
  - Logic
  - Mobile app
  - Native App
  - Plugins
locale: en-us
guid: 22ea5600-8b2b-4ad3-8e64-06e512155c58
app_type: mobile apps
platform-version: o11
figma: https://www.figma.com/file/jSgZ0l0unYdVymLxKZasno/Extensibility%20and%20Integration?node-id=807:385
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
  - forge
coverage-type:
  - remember
  - apply
  - unblock
topic:
  - barcode-plugin-o11
isautopublish: true
---

# Barcode plugin

<div class="info" markdown="1">

Applies only to Mobile Apps.

</div>

The Barcode plugin works with native mobile apps and lets users of the app scan 1D and 2D barcodes. Set the options in the plugin to customize the scanner, add instructions, or change the camera direction.

<div class="info" markdown="1">

To learn how to install and reference a plugin in your OutSystems apps and how to install a demo app, refer to [Adding plugins](../intro.md#adding-plugins).

</div>

## Demo app

OutSystems provides a demo app to help you learn how to use this plugin. Install the [Barcode Demo App](https://www.outsystems.com/forge/component-versions/1403) from Forge and then open the app in Service Studio. The demo app contains logic for common use cases that you can examine and create in your apps. For example, how to:

* Scan a code
* Use a predefined UI block
* Create a settings page

    ![Screenshot of the main screen in the Barcode Demo App showing options to scan a code, use a UI block, and create a settings page](images/sample-app-main-sa.png "Main Screen of the Barcode Demo App")

    Here is the settings screen:

    ![Screenshot of the settings screen in the Barcode Demo App with options to customize the scanner](images/sample-app-settings-sa.png "Settings Screen of the Barcode Demo App")

## Creating a user interface

To set up the user interface, see an example for the [Camera plugin](../camera/intro.md#creating-a-user-interface). You can use a similar approach in your app with the Barcode plugin.

## Creating logic to scan a code

To create the logic to scan for barcodes, follow these steps in Service Studio:

1. Go to **Logic** > **Client Actions** > **BarcodePlugin**.

1. To open the camera in your app for scanning, drag the **ScanBarcode** action to the flow.

    ![Screenshot showing the ScanBarcode action in Service Studio's client actions for the Barcode Plugin](images/client-action-ss.png "Service Studio Client Actions for Barcode Plugin")

    In the **ScanBarcode** action, you can set scan instructions, back or front camera, or UI orientation and enable the scan button. For more information about the **ScanBarcode** action, see [Scanning options](#scanning-options).

1. Check the **ScanResult** text for the result of the scan.

To prevent errors, it's a good practice to first check if the plugin is available using the action **CheckBarcodePlugin**. To confirm the device can read the barcodes, verify that the value of **ScanBarcode.Success** is True. See the [demo app](#demo-app) for the examples.

## (Optional) Setting description for NSCameraUsageDescription (iOS only)

By default, **NSCameraUsageDescription** will be set to "We access your camera to scan barcodes.". If you want to use different description, you can do it by adding an iOS preference to your app's Extensibility Configurations, as follows:

```json
        {
            "preferences": {
                "ios": [
                    {
                        "name": "NSCameraUsageDescription",
                        "value": "This app accesses your camera to scan barcodes and QR codes."
                    }
                ]
            }
        }
```

## Reference

More information about the plugin.

### Supported barcode formats

The following list shows which barcode formats the plugin can read.

* UPC-A
* UPC-E (*)
* EAN-8
* EAN-13
* ISBN-10 (*)
* ISBN-13
* ISBN-13 Dual Barcode
* Code 39
* Code 93
* Code 128
* GS1 DataBar (**)
* ITF-14
* Codabar (*)
* QR Code
* PDF 417
* Data Matrix
* Aztec Code

(*) Not Supported in PWA.

(**) Not Supported in Android with ML Kit.

#### Important notes about Android libraries

* ML Kit gets better results for most codes (for example, with blurred images).
* ML Kit can read codes that are rotated (for example, 90º), while ZXing can't.
* ML Kit gets better results for Aztec codes.
* ML Kit gets better results for Code 128 codes.
* ZXing has better coverage for GS1 DataBar codes.

### Scanning options

Here is the list of parameters you can use in the plugin actions.

| Action | Description |
| ------------------------ | --------------------------------------------- |
| **ScanInstructions** | Displays the scanning instructions. |
| **CameraDirection** | Select the front or back camera as default when triggering a new scan action. |
| **ScanOrientation** | Allows you to set the Scan UI to Adaptive, which detects your device's orientation, Landscape, or Portrait mode. |
| **ScanButton** | If set to True, enables a scan button on the Scan UI. Pressing the button triggers the scan action instead of scanning automatically when framing the code. |
| **ScanButtonText** | Defines the text shown on the Scan button, when it is set to True. |
| **ShowCameraSelection** | **Only applies to PWA/Web**. If true, the scanner experience in PWA includes a UI for the end-user to switch between the device's cameras. |
| **Hint** | **Only applies to PWA/Web**. A code format of type `{Formats Identifier}`. If set, it only scans codes of the specified format. |
| **ScannerFPS** | **Only applies to PWA/Web**. A direct mapping to HTML5Qr-Code `fps`. This number represents the number of frames per second the scanner reads and thus scans a code. Values over (and including) 1000 are not recommended as they will break the app. |
| **AndroidScanningLibrary** | **Only applies to Android**. Defines which Android library to use when scanning - ML Kit or ZXing. |
| **AccessibilityLabels** | **Doesn't apply to PWA/Web**. Sets the accessibility labels (alternative text) that screen readers announce for the scanner's Cancel and Torch buttons. It's a structure with the attributes **CancelButton**, **TorchButtonOn** (used while the torch is on), and **TorchButtonOff** (used while the torch is off). Any attribute left empty means no label is set for that button, keeping the default behavior. |
| **VibrateOnScan** | **Doesn't apply to PWA/Web**. Available from plugin version 6.2.0. If set to True, the device vibrates when the plugin recognizes a code and when the user turns on the scan button. The default is False. On iOS, this parameter only has an effect in apps built with MABS 13 or later. |

The Barcode Plugin uses a Cordova plugin. For more information, refer to [cordova-outsystems-barcode](https://github.com/OutSystems/cordova-outsystems-barcode).

## Known issues

What follows is the list of known issues and workarounds.  

### Reading a PDF147 can crash an app

**Applies to iOS only.**

Reading a PDF147 barcode can crash an iOS app. OutSystems is working on a potential fix.

### Poor scanning results with the front camera

On some devices with a low-resolution front camera, the app doesn't scan barcodes well. For best results, use the back camera. The back camera has a higher resolution and can focus better on a barcode.

### Poor scanning results when using PWA

Scanning barcodes in PWAs can be faulty in poor conditions. For example, when there's insufficient lighting or when the user is pointing the camera at a slight angle.

Also, on some devices, it's not possible to scan certain codes. The following are ways you can work around this:

* Try to change the camera using the camera selection dropdown, setting the **ShowCameraSelection** input parameter to **True**.
* Specify the code format with the **Hint** input parameter.
* Increase the number of FPS (max 1000, and this value is not recommended) passed in the **ScannerFPS** input parameter.

### `ScanOrientation` Parameter has no effect in tablets on Android 16 and above

For apps targeting Android 16 or later on tablets, the **ScanOrientation** input parameter of the **ScanBarcode** client action has no effect.

______________________________________________________________
_QR CODE is a registered trademark of Denso Wave Incorporated._
