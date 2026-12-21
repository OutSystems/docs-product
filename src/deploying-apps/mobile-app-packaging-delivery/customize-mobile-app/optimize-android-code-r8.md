---
summary: Reduce the DEX code size of your OutSystems 11 (O11) Cordova Android apps with R8 code optimization in MABS, and add keep rules when optimized builds fail.
tags:
  - Android
  - Cordova
  - Mobile app
  - Optimization
  - Plugins
  - Testing
  - Troubleshooting
locale: en-us
guid: bebdc41e-acf1-453b-9cf4-7dc8d5b0722f
app_type: mobile apps
platform-version: o11
figma:
audience:
  - Developer
outsystems-tools:
  - service studio
coverage-type:
  - apply
  - unblock
topic:
  - optimize-android-code
  - r8-keep-rules
isautopublish: true
---

# Optimize Android code with R8

<div class="info" markdown="1">

Applies to Android Release and Google Play builds of Cordova mobile apps, built with MABS 12.1 or later. O11 supports Cordova apps only. Debug builds ignore code optimization.

</div>

From February 2027, Google Play requires apps with more than 10 MB of DEX code to reach at least 25% shrinking, 25% optimization, and 25% obfuscation. DEX code is the compiled Java and Kotlin code inside the APK or AAB file. Apps that don't comply can lose full publishing capability and visibility on Google Play.

To meet the requirement, MABS uses R8, the standard Android code optimizer. R8 removes unused code, optimizes the remaining code, and obfuscates it by renaming classes, methods, and fields to short names.

This article explains how to control code optimization, how to add keep rules for code that R8 breaks, and how to troubleshoot crashes in optimized builds.

## Code optimization defaults by MABS version {#optimization-defaults}

The default for code optimization depends on the MABS version that builds your app. The following table compares the defaults.

| | MABS 12.1 | MABS 13 |
| :---- | :---- | :---- |
| Code optimization (`OSAndroidMinifyEnabled`) | Off by default. You opt in. | On by default. You opt out. |
| Default keep rules for the shell and core plugins | Included | Included |

To meet the Google Play requirement with MABS 13, generate a **Release** or **Google Play** build as usual. R8 runs automatically on these builds, and you don't change the extensibility configuration of your app. In MABS 12.1, turn on code optimization first. For more information, refer to [Turn code optimization on or off](#toggle-optimization).

Before the build, update the plugins that your app uses. For more information, refer to [Plugin versions that include R8 keep rules](#plugin-versions).

After the build, test the app on a device. R8 can rename or remove code that your app reaches by name at runtime, so test the flows that use plugins, such as camera, barcode, push notifications, payments, health, and local storage, and the flows that use your own plugins. If a flow fails in the optimized build, refer to [Keep rules for code that R8 can't trace](#keep-rules).

## Plugin versions that include R8 keep rules {#plugin-versions}

Supported OutSystems plugins include their own keep rules from the versions in the following table. Update the plugins that your app uses to these versions or later before you generate an optimized build. Plugins that aren't in the table don't need an update for R8.

The versions apply to MABS 12.1 or later. If the MABS version that builds your app requires a higher plugin version, use the higher version. For the MABS 13 minimum versions, refer to [System requirements](https://success.outsystems.com/support/release_notes/mobile_apps_build_service_versions/mabs_13_release_notes/#system-requirements) in the MABS 13 release notes.

The following table lists the minimum plugin versions for O11 apps.

| Plugin | Minimum version |
| :---- | :---- |
| [Analytics (Firebase)](https://www.outsystems.com/forge/component-versions/10704) | 2.4.3 |
| [Barcode](https://www.outsystems.com/forge/component-versions/1403) | 6.1.3 |
| [Camera](https://www.outsystems.com/forge/component-versions/1390) | 8.0.4 |
| [Ciphered Local Storage](https://www.outsystems.com/forge/component-versions/1500) | 3.3.3 |
| [Cloud Messaging (Firebase)](https://www.outsystems.com/forge/component-versions/12174) | 4.4.11 |
| [Crash Reporting (Firebase)](https://www.outsystems.com/forge/component-versions/10705) | 2.2.5 |
| [Health & Fitness](https://www.outsystems.com/forge/component-versions/11715) | 3.0.4 |
| [InAppBrowser](https://www.outsystems.com/forge/component-versions/1558) | 4.1.1 |
| [Key Store](https://www.outsystems.com/forge/component-versions/1550) | 2.5.3 |
| [Location](https://www.outsystems.com/forge/component-overview/1395/location-plugin) | 6.2.3 |
| [OneSignal](https://www.outsystems.com/forge/component-versions/2119) | 3.8.3 |
| [Payments](https://www.outsystems.com/forge/component-versions/13678) | 1.2.10 |
| [Performance Monitoring (Firebase)](https://www.outsystems.com/forge/component-versions/10706) | 2.2.2 |
| [Touch ID](https://www.outsystems.com/forge/component-versions/1431) | 3.5.1 |

## Turn code optimization on or off {#toggle-optimization}

Use the `OSAndroidMinifyEnabled` preference in the **Extensibility Configurations** property of your app. Set the value to `false` in MABS 13 to turn off code optimization, or to `true` in MABS 12.1 to turn it on.

Turn code optimization off only when you must, for example while you investigate a crash, or for an app that you don't distribute through Google Play. An app without code optimization is back under the Google Play requirement.

To change the setting, do the following:

1. In Service Studio, open the home module of your mobile app.

1. In the module properties, open the **Extensibility Configurations** property.

1. Add the `OSAndroidMinifyEnabled` preference. The following example turns off code optimization:

    ```javascript
    {
        "preferences": {
            "android": [
                {
                    "name": "OSAndroidMinifyEnabled",
                    "value": false
                }
            ]
        }
    }
    ```

    If the module already has extensibility configurations, add the preference to the existing `preferences` property.

1. Publish the app, generate a **Release** or **Google Play** build, and test the app on a device.

## Troubleshoot crashes in optimized builds {#troubleshoot-optimized-crashes}

### Signs of a missing keep rule {#missing-rule-signs}

The following symptoms appear only in release builds:

* A `ClassNotFoundException`, `NoSuchMethodException`, or `NoSuchFieldException` error.
* A plugin call that fails or does nothing.
* JSON with keys such as `a` and `b` instead of the real field names.

### Read an obfuscated stack trace {#read-stack-trace}

An optimized build produces obfuscated stack traces with short names such as `a.b.c`. The `mapping.txt` file that R8 generates translates these names back to real class and method names. You get the file from the `proguard/` folder of the source code of any Release or Google Play build where R8 ran. R8 runs by default in MABS 13, and in MABS 12.1 when you turn on code optimization.

To read an obfuscated stack trace, do the following:

1. Get the source code of the build from OutSystems Support and extract the `mapping.txt` file from the `proguard/` folder.

1. Save the obfuscated stack trace in a text file, for example `stacktrace.txt`.

1. Run the Android retrace tool from the `cmdline-tools/latest/bin/` folder of the Android SDK:

    ```
    retrace mapping.txt stacktrace.txt
    ```

1. Add a keep rule for the class or method that the deobfuscated stack trace names.

Fix the crash with a keep rule, not by turning off code optimization. To confirm that R8 causes a crash, set `OSAndroidMinifyEnabled` to `false` temporarily and generate a new build.

## Keep rules for code that R8 can't trace {#keep-rules}

R8 starts from the app's entry points and follows direct references in the Java and Kotlin code. It removes code that it can't see being used, and renames the remaining classes, methods, and fields to short names. Some code is reached by name at runtime instead of by a direct reference, so R8 can't see the connection. This includes the following code:

* A plugin or native bridge that looks up a class, method, or field by a name written as text.
* Code that native C or C++ libraries call.
* Data classes that are converted to or from JSON by field name.

When R8 renames or removes this code, the lookup by name fails at runtime. A keep rule tells R8 to leave a class, method or field unchanged, with its original name, so the lookup keeps working.

### When you need keep rules {#keep-rules-needed}

Most apps don't need custom keep rules. The OutSystems shell and core plugins include default keep rules, and supported OutSystems plugins bring their own. You need keep rules in the following cases:

* **You use an older version of a supported plugin that doesn't include keep rules:** Upgrade the plugin to the version in [Plugin versions that include R8 keep rules](#plugin-versions), or add the plugin rules to your app.
* **You maintain your own Cordova plugin, and its native code is reached by name:** Put the rules in the plugin, not in each app that uses it. For more information, refer to [Add keep rules to a plugin that you maintain](#plugin-keep-rules).

### Write a keep rule {#write-rule}

Keep rules use the standard ProGuard and R8 syntax. The following rule keeps every class in the `com.example.myplugin` package and its sub-packages, with all their fields and methods, under their original names:

```
-keep class com.example.myplugin.** { *; }
```

Without `{ *; }`, R8 keeps the class but can still remove its constructors and methods.

To find the class to keep, read the error and the stack trace. They name the class or method that went missing. For more information about reading an obfuscated stack trace, refer to [Read an obfuscated stack trace](#read-stack-trace).

Avoid global flags. The flags `-dontobfuscate`, `-dontoptimize`, `-dontshrink`, `-allowaccessmodification`, `-repackageclasses`, and `-flattenpackagehierarchy` change the whole app, whichever app, library, plugin, or dependency sets them. The first three can drop the app below the Google Play thresholds. The build doesn't warn about these flags. To find where a flag comes from, check the R8 `configuration.txt` file in the source code that OutSystems Support provides. The file lists the merged rules from every source.

Directives that take a file path aren't supported. Builds that use them fail or behave unexpectedly. The unsupported directives are `-include`, `-applymapping`, `-obfuscationdictionary`, `-classobfuscationdictionary`, `-packageobfuscationdictionary`, `-printmapping`, `-printusage`, `-printseeds`, and `-printconfiguration`.

The build doesn't check ProGuard syntax. R8 reports syntax errors in the build log.

## Add keep rules to your app {#app-keep-rules}

Add keep rules to your app when an optimized build fails because R8 renamed or removed code that your app needs. You don't add a rules file to the app. You pass the rules as one Base64 string in the `OSAndroidProguardRules` preference, and the build converts the string back into a rules file.

To add keep rules to your app, do the following:

1. Write the rules in a text file, for example `rules.pro`.

1. Encode the file in Base64 as a single line. Use the standard alphabet with `=` padding and no line breaks. Some `base64` tools, such as the one on Linux, wrap their output at 76 characters, and a wrapped value fails validation, so remove the line breaks.
    On macOS and Linux, run the following command:

    ```
    base64 -i rules.pro | tr -d '\n'
    ```

    On Windows PowerShell, run the following command:

    ```
    [Convert]::ToBase64String([IO.File]::ReadAllBytes("rules.pro"))
    ```

1. In Service Studio, open the **Extensibility Configurations** property of the home module of your app, and paste the encoded text in the `OSAndroidProguardRules` preference.

1. In MABS 12.1, also set `OSAndroidMinifyEnabled` to `true`. Otherwise, the rules have no effect. In MABS 13, code optimization is on by default, so the rules apply as they are.

1. Publish the app, generate a **Release** or **Google Play** build, and test the flows that failed.

### Example of keep rules in the app configuration {#app-rules-example}

The following `rules.pro` file keeps a plugin package whose classes are looked up by name at runtime. Change the package name to the package of your plugin.

```
# Plugin classes looked up by name at runtime: keep the whole package
-keep class com.example.myplugin.** { *; }
```

Running `base64 -i rules.pro | tr -d '\n'` on this file returns the following single line:

```
IyBQbHVnaW4gY2xhc3NlcyBsb29rZWQgdXAgYnkgbmFtZSBhdCBydW50aW1lOiBrZWVwIHRoZSB3aG9sZSBwYWNrYWdlCi1rZWVwIGNsYXNzIGNvbS5leGFtcGxlLm15cGx1Z2luLioqIHsgKjsgfQo=
```

To check a value, decode it and compare the result with your file. Replace `ENCODED_VALUE` with the Base64 string:

```
echo 'ENCODED_VALUE' | base64 -d
```

The following extensibility configuration turns on code optimization and adds the keep rules:

```javascript
{
    "preferences": {
        "android": [
            {
                "name": "OSAndroidMinifyEnabled",
                "value": true
            },
            {
                "name": "OSAndroidProguardRules",
                "value": "IyBQbHVnaW4gY2xhc3NlcyBsb29rZWQgdXAgYnkgbmFtZSBhdCBydW50aW1lOiBrZWVwIHRoZSB3aG9sZSBwYWNrYWdlCi1rZWVwIGNsYXNzIGNvbS5leGFtcGxlLm15cGx1Z2luLioqIHsgKjsgfQo="
            }
        ]
    }
}
```

## Add keep rules to a library {#library-keep-rules}

When a library wraps a plugin that you can't change, such as a Forge component, add the keep rules to the library once instead of to each app. Set the `OSAndroidProguardRules` preference in the **Extensibility Configurations** property of the library, the same way as in an app. Every app that uses the library gets the rules.

The following rules apply to library keep rules:

* Only the app turns code optimization on or off. MABS ignores `OSAndroidMinifyEnabled` in a library.
* The library rules apply only when code optimization is on in the app.
* MABS combines the rules, with the app rules first, followed by the rules of each library.

The following extensibility configuration adds keep rules to a library:

```javascript
{
    "preferences": {
        "android": [
            {
                "name": "OSAndroidProguardRules",
                "value": "LWtlZXAgY2xhc3MgY29tLmV4YW1wbGUudmVuZG9yc2RrLioqIHsgKjsgfQo="
            }
        ]
    }
}
```

The value encodes the rule `-keep class com.example.vendorsdk.** { *; }`.

## Add keep rules to a plugin that you maintain {#plugin-keep-rules}

To add keep rules to a plugin that you maintain, use a Gradle script that the `plugin.xml` file references with `<framework ... type="gradleReference"/>`.

For a Cordova plugin, follow these requirements:

* Write the rules inline in the Gradle script, because Cordova copies only the script.
* Write the rules file outside the `build/` folder, for example under `.gradle/`.
* Apply the rules only to the app module, `com.android.application`.

## Check the applied rules {#applied-rules}

The build combines the keep rules of the app and its libraries into one file, `proguard/os-proguard-rules.pro`. The rules of the app come first, followed by the library rules under their own header:

```
# --- app ---
# Plugin classes looked up by name at runtime: keep the whole package
-keep class com.example.myplugin.** { *; }

# --- library ---
-keep class com.example.vendorsdk.** { *; }
```

To check the result, request the source code of the build from OutSystems Support. Open the `proguard/` folder. The folder contains the following files:

* `proguard.config.json` lists only the settings that the app set explicitly, under the key `minifyEnabled`. It doesn't show defaults, so in MABS 13 it doesn't contain `minifyEnabled`, unless you set `OSAndroidMinifyEnabled` in the app.
* `os-proguard-rules.pro` has all the keep rules that MABS combined. The file exists only if the app or a library supplied rules.
* `mapping.txt`, `seeds.txt`, `usage.txt`, and `configuration.txt` are R8 outputs. In MABS 13, the folder also has `configanalyzer.html`, the R8 Configuration Analyzer report. Open it in a browser to see how much code each keep rule keeps, and to find rules that are too broad, unused, or duplicated.

If the app sets no optimization preferences and no library supplies rules, the `proguard/` folder doesn't contain the configuration and rules files. The default for your MABS version still applies. In MABS 13, R8 runs with the default keep rules, so the R8 outputs are still available. In MABS 12.1, R8 doesn't run.

## If the app doesn't meet the Google Play thresholds {#below-thresholds}

R8 usually reaches the Google Play thresholds with the default configuration. If the app stays below them, check the following:

* **Code optimization is on.** In MABS 13, make sure the app doesn't set `OSAndroidMinifyEnabled` to `false`. In MABS 12.1, set it to `true`.
* **Keep rules are as narrow as possible.** A rule such as `-keep class com.example.** { *; }` keeps a whole package unchanged. Keep only the classes and members that are looked up by name. If the code only needs its original names, use `-keepnames` instead of `-keep`, so that R8 can still remove the unused code.
* **No rule turns off a whole R8 step.** The `-dontshrink`, `-dontoptimize`, and `-dontobfuscate` flags apply to the whole app, even when only one plugin sets them. Remove them from the app and library rules, and from plugins that you maintain. For more information, refer to [Write a keep rule](#write-rule).
* **In MABS 13, check the R8 Configuration Analyzer.** Open `configanalyzer.html` from the `proguard/` folder to find the rules that keep the most code.

If the app still doesn't meet the thresholds, contact OutSystems Support.

## Rules for the values {#value-rules}

Follow these rules when you set the optimization preferences:

* Use JSON booleans. Use `true`, not `"true"`.
* Preference names are case-sensitive. A name with different casing, such as `osandroidminifyenabled`, is treated as an ordinary preference and has no effect.
* An empty value counts as not set.
* You can put a preference under `preferences.global` or `preferences.android`. If both are set, `android` wins, unless its value is empty. If the same preference appears twice in one section, the last non-empty entry wins.

## Related resources {#related-resources}

For more information about the ProGuard and R8 syntax, refer to the following resources:

* [Add keep rules](https://developer.android.com/topic/performance/app-optimization/add-keep-rules) from Android Developers
* [ProGuard manual: keep options and class specifications](https://www.guardsquare.com/manual/configuration/usage) from Guardsquare

For more information about the extensibility configuration, refer to [Extensibility configurations JSON schema](extensibility-configurations-json-schema.md).
