---
summary: Cordova system bars in OutSystems 11 (O11) let you configure MABS 12+ edge-to-edge display, icon colors, and safe area insets.
tags:
  - Android
  - CSS
  - Cordova
  - JavaScript
  - Layouts
  - Mobile app
  - Settings
locale: en-us
guid: 43f73d1e-9745-4de4-9d7a-66c7b8a42455
app_type: mobile apps
platform-version: o11
figma: https://www.figma.com/design/RizSdkiVSDYFb97Vqvc7oj/Delivering-Mobile-Apps?node-id=5027-4
audience:
  - Developer
  - Front-end developer
coverage-type:
  - remember
  - apply
topic:
  - cordova-system-bars
  - safe-area-insets
outsystems-tools:
  - service studio
isautopublish: true
---

# Customize the application system bars with edge-to-edge display

<div class="info" markdown="1">

Applies only to Cordova mobile apps built with MABS 12 or later. For apps built with MABS 11 or earlier, refer to [Customize the application status bar](customize-the-application-status-bar.md).

</div>

On Android, edge-to-edge display draws your app's screens behind the status bar and the navigation bar. In MABS 13 and later, Android apps use edge-to-edge display by default. Your screens must keep their content clear of the system bars, and the system bar icons must stay readable over your app's content. This document explains how edge-to-edge display works in each MABS version, how to configure the system bars, and how to use the safe area insets in your CSS.

## Edge-to-edge display in MABS 12 and MABS 13

The `AndroidEdgeToEdge` preference decides whether the WebView that renders your app extends behind the system bars. The following table compares the default behavior on Android:

| Behavior | MABS 12 | MABS 13 and later |
| --- | --- | --- |
| Default value of `AndroidEdgeToEdge` | `false` | `true` |
| Position of the WebView | Between the status bar and the navigation bar | Behind the status bar and the navigation bar |
| System bar background | Solid color | Transparent |
| Values of the `--safe-area-inset-*` CSS variables | `0` | Size of the system bars and display cutouts on each edge |

In both versions, you can set `AndroidEdgeToEdge` to choose the layout. On Android 15 and later, Android always draws the app window edge-to-edge. The `AndroidEdgeToEdge` preference decides whether the app adds space for the system bars around the WebView. `AndroidEdgeToEdge` doesn't affect iOS apps.

## Changes in MABS 13

Apps built with MABS 13 have the following changes on Android:

* The app uses edge-to-edge display by default. To keep the MABS 12 layout, set `AndroidEdgeToEdge` to `false`. For an example, refer to [Opt out of edge-to-edge display](#opt-out-of-edge-to-edge-display).
* With edge-to-edge display, the following settings have no visible effect. Because edge-to-edge display is the default, they have no effect unless you opt out:
    * The `NavigationBarBackgroundColor` preference
    * The `window.OSNavigationBar.setNavigationBarColor` function
    * The `window.statusbar.setBackgroundColor` function
    * The `window.statusbar.visible` property
* With edge-to-edge display and no `EdgeToEdgeGlyphTheme` preference, the navigation bar icons use the same color as the status bar icons. In MABS 12, the navigation bar icons in edge-to-edge display are always light.

## Changes in MABS 12

MABS 12 replaced the status bar preferences of MABS 11. The following table lists the preference changes from MABS 11:

| Preference | Status |
| --- | --- |
| `AndroidEdgeToEdge` | Added |
| `EdgeToEdgeGlyphTheme` | Added |
| `NavigationBarBackgroundColor` | Added |
| `StatusBarBackgroundColor` | Unchanged |
| `StatusBarDefaultScrollToTop` | Removed, ignored if set |
| `StatusBarOverlaysWebView` | Removed, ignored if set |
| `StatusBarStyle` | Removed, ignored if set |

The following table lists the CSS variable changes from MABS 11:

| Variable | Status |
| --- | --- |
| `--safe-area-inset-bottom` | Added |
| `--safe-area-inset-left` | Added |
| `--safe-area-inset-right` | Added |
| `--safe-area-inset-top` | Added |
| `--status-bar-height` | Removed in Android apps |

## Customize the system bars

To change how your app displays the system bars, follow these steps:

1. In Service Studio, open the **home module** of your mobile app.

1. In the module tree, select the module. In the properties editor, open the **Extensibility Configurations** editor:

    ![Screenshot of the Extensibility Configurations property editor in Service Studio](images/extensibility-in-module-properties-ss.png "Extensibility Configurations in Module Properties")

1. Add the preferences from the [system bars customization reference](#system-bars-customization-reference). If the module already has extensibility configurations, add the preferences to the existing `preferences` lists.

1. Publish the module, generate a new build of the mobile app, and install the build on the devices. Changes to the extensibility configurations take effect only in a new build.

For more information about when users must install a new build, refer to [Mobile app update scenarios](../mobile-app-update-scenarios.md#situations-when-the-user-must-install-a-new-build).

## System bars customization reference

The following preferences control the system bars. All of them apply only to Android.

| Preference | Values | Description |
| --- | --- | --- |
| `AndroidEdgeToEdge` | `true` or `false` | Whether the WebView extends behind the system bars.<br/>- `true`: The WebView extends behind the transparent system bars. The `--safe-area-inset-*` CSS variables report the size of the system bars and display cutouts. For more information, refer to [Safe area inset support](#safe-area-inset-support).<br/>- `false`: The WebView sits between the system bars. The `--safe-area-inset-*` CSS variables return `0`.<br/>- If not set, defaults to `true` in MABS 13 and later, and to `false` in MABS 12. |
| `EdgeToEdgeGlyphTheme` | `dark` or `light` | The color of the icons and text in the status bar and the navigation bar, when `AndroidEdgeToEdge` is `true`.<br/>- `dark`: Dark icons, for light app content behind the system bars.<br/>- `light`: Light icons, for dark app content behind the system bars.<br/>- If not set, or set to another value, the icon color follows the status bar color. For more information, refer to [System bar icon color](#system-bar-icon-color).<br/>- Has no effect when `AndroidEdgeToEdge` is `false`. |
| `NavigationBarBackgroundColor` | `#RRGGBB` or `#00000000` | The background color of the navigation bar.<br/>- If set to `#00000000`, the navigation bar follows the device theme.<br/>- If set to any other color, the navigation bar uses that color and doesn't change when the device theme changes.<br/>- If not set, the navigation bar uses your app's primary color.<br/>- Has no effect when `AndroidEdgeToEdge` is `true`. |
| `StatusBarBackgroundColor` | `#RRGGBB` or `#00000000` | The status bar color.<br/>- When `AndroidEdgeToEdge` is `false`, the status bar background uses this color. The `#00000000` value works the same way as in `NavigationBarBackgroundColor`.<br/>- When `AndroidEdgeToEdge` is `true`, the status bar is transparent. The color only sets the icon color, unless `EdgeToEdgeGlyphTheme` is set.<br/>- If not set, the status bar color is your app's primary color. |

## System bar icon color

Android shows dark or light icons in the system bars. When `EdgeToEdgeGlyphTheme` isn't set, the app picks the icon color from the brightness of the status bar color. The status bar color is one of the following, in order of priority:

1. The value of `StatusBarBackgroundColor`, if set.
1. The value of `BackgroundColor`, if set in the extensibility configurations.
1. Your app's primary color, which you set in Service Studio.

If the status bar color is light, the icons are dark. If the status bar color is dark, the icons are light. The navigation bar icons follow the same color as the status bar icons.

When `AndroidEdgeToEdge` is `false`, the status bar background uses the status bar color, so the icons contrast with the background. When `AndroidEdgeToEdge` is `true`, the system bars are transparent and the icons appear over your app's content. If your app has a dark primary color and a light header, the icons are light over a light background. To make the icons readable, set `EdgeToEdgeGlyphTheme` to match the content behind the system bars. For an example, refer to [Edge-to-edge display with dark icons](#edge-to-edge-display-with-dark-icons).

## System bars JSON template

Use the following template as a reference to define the system bar preferences:

```json
{
    "preferences": {
        "global": [
            {
                "name": "StatusBarBackgroundColor",
                "value": "STATUS_BAR_COLOR"
            },
            {
                "name": "NavigationBarBackgroundColor",
                "value": "NAVIGATION_BAR_COLOR"
            }
        ],
        "android": [
            {
                "name": "AndroidEdgeToEdge",
                "value": "EDGE_TO_EDGE"
            },
            {
                "name": "EdgeToEdgeGlyphTheme",
                "value": "GLYPH_THEME"
            }
        ]
    }
}
```

Replace the following:

* `STATUS_BAR_COLOR`: the status bar color, in the `#RRGGBB` format or `#00000000`.
* `NAVIGATION_BAR_COLOR`: the navigation bar background color, in the `#RRGGBB` format or `#00000000`.
* `EDGE_TO_EDGE`: `true` to use edge-to-edge display, or `false` to keep the WebView between the system bars.
* `GLYPH_THEME`: `dark` or `light`, the color of the system bar icons in edge-to-edge display.

Include only the preferences that you want to change.

## Cordova runtime JavaScript API

Your app can change the system bars at runtime with the following JavaScript APIs:

| API | Supported platforms | Behavior |
| --- | --- | --- |
| `window.OSNavigationBar.setNavigationBarColor` | Android | Sets the navigation bar background color. Has no effect when `AndroidEdgeToEdge` is `true`. |
| `window.statusbar.setBackgroundColor` | Android | Sets the status bar background color. Has no visible effect when `AndroidEdgeToEdge` is `true`. |
| `window.statusbar.visible` | Android | Shows or hides the status bar. Has no visible effect when `AndroidEdgeToEdge` is `true`. |

## Examples

The following examples cover common system bar configurations.

### Edge-to-edge display with default colors

In MABS 13 and later, apps use edge-to-edge display without any extensibility configuration. The system bar icons follow your app's primary color.

Your screens must handle the safe area insets. For more information, refer to [Safe area inset support](#safe-area-inset-support).

### Edge-to-edge display with dark icons

The following configuration keeps edge-to-edge display and shows dark icons in both system bars. Use it when your app's content behind the system bars is light, for example a white header:

```json
{
    "preferences": {
        "android": [
            {
                "name": "EdgeToEdgeGlyphTheme",
                "value": "dark"
            }
        ]
    }
}
```

### Opt out of edge-to-edge display

The following configuration keeps the WebView between the system bars. The status bar and the navigation bar use your app's primary color:

```json
{
    "preferences": {
        "android": [
            {
                "name": "AndroidEdgeToEdge",
                "value": "false"
            }
        ]
    }
}
```

### Status bar with a custom color

The following image shows an app with a custom status bar color:

![Example of a mobile app with a status bar colored in gold](images/differentcolor-statusbar-ss.png "Colored Status Bar Example")

To paint the status bar with a custom color, opt out of edge-to-edge display and set `StatusBarBackgroundColor`:

```json
{
    "preferences": {
        "global": [
            {
                "name": "StatusBarBackgroundColor",
                "value": "#AF9200"
            }
        ],
        "android": [
            {
                "name": "AndroidEdgeToEdge",
                "value": "false"
            }
        ]
    }
}
```

## Safe area inset support {#safe-area-inset-support}

To keep your app's content clear of the status bar, the navigation bar, and display cutouts such as camera notches, use the following CSS variables:

```css
--safe-area-inset-bottom
--safe-area-inset-left
--safe-area-inset-right
--safe-area-inset-top
```

On Android, the app sets these variables in CSS pixels:

* When `AndroidEdgeToEdge` is `true`, each variable holds the size of the system bars and display cutouts on that edge.
* When `AndroidEdgeToEdge` is `false`, all variables return `0`, because the WebView already sits between the system bars.

Some Android WebView versions report wrong values for the standard [env() safe area values](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/env#parameters). Use the variables with `env()` as a fallback, so your CSS works on every Android WebView version and on iOS:

```css
var(--safe-area-inset-bottom, env(safe-area-inset-bottom))
var(--safe-area-inset-left, env(safe-area-inset-left))
var(--safe-area-inset-right, env(safe-area-inset-right))
var(--safe-area-inset-top, env(safe-area-inset-top))
```

The following example adds the top inset to the margin of an element:

```css
.your-class {
    margin-top: calc(var(--space-base) + var(--safe-area-inset-top, env(safe-area-inset-top)));
}
```

<div class="info" markdown="1">

OutSystems UI applies the safe area insets to its layouts. If your app's layouts don't respect the insets, update OutSystems UI from Forge.

</div>
