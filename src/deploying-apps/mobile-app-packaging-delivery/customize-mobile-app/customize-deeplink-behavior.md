---
summary: OutSystems 11 (O11) mobile app deeplink handling uses `window.handleOpenURL` in MABS 13 or `DeepLinksHandlerType` in MABS 12.
tags:
  - Cordova
  - Events
  - Extensions
  - JavaScript
  - Mobile app
locale: en-us
guid: 411e538e-743c-4e9f-a78b-1a4c8fdf3932
app_type: mobile apps
platform-version: o11
figma:
audience:
  - Developer
  - Front-end developer
outsystems-tools:
  - service studio
coverage-type:
  - understand
  - apply
topic:
  - customize-deep-links-o11
isautopublish: true
---

# Customize deeplink behavior

<div class="info" markdown="1">

Applies only to Mobile Apps built with MABS 9 or newer.

</div>

Prior to MABS 9, all deeplinks that were handled by a mobile app caused a reload of the page. In MABS 9 this behavior was changed, and deeplinks trigger a screen navigation instead.

In MABS 13 or later, the app handles deeplinks differently, and the `DeepLinksHandlerType` preference has no effect. For more information, refer to [Deeplinks in MABS 13 or later](#mabs-13).

## Deeplinks in MABS 13 or later {#mabs-13}

Apps built with MABS 13 or later handle a deeplink only when its scheme is the app's URL scheme and its host is the app name. A deeplink with no path, for example `myscheme://MyApp`, opens the app's home screen.

By default, the app navigates to the deeplink URL. To handle deeplinks in your own code, define a `window.handleOpenURL` function in a script that's loaded by the app module. When the function is defined, the app calls it with the deeplink URL as its argument and doesn't navigate.

```javascript
window.handleOpenURL = function (url) {
    ...
}
```

The `DeepLinksHandlerType` and `DisableOSDeepLinks` preferences have no effect in apps built with MABS 13 or later.

### Migrate to MABS 13 {#migrate-mabs-13}

The following table describes how deeplink handling changes when you build an app with MABS 13 or later, and what to do for each MABS 12 configuration:

| Configuration in MABS 12 or earlier | Behavior in MABS 13 or later | What to do |
| --- | --- | --- |
| `DeepLinksHandlerType` set to `event`, with a subscription to `OSDeepLinksHandlerChannel` | The subscription doesn't receive deeplinks, and no error occurs. The app navigates to the deeplink URL. | Move the logic of the subscription to a `window.handleOpenURL` function. |
| `DeepLinksHandlerType` set to `function` | The app calls `window.handleOpenURL` with the deeplink URL. | No change needed. |
| `DeepLinksHandlerType` set to `legacy` | The full WebView reload isn't available. The app navigates to the deeplink URL, or calls `window.handleOpenURL` if it's defined. | Check that your app handles deeplinks without a page reload. |
| `DeepLinksHandlerType` set to `default` or not set, and the app defines `window.handleOpenURL` | The app calls `window.handleOpenURL` and doesn't navigate on its own. | To keep the navigation, remove the `window.handleOpenURL` function. |
| `DisableOSDeepLinks` set to `true` | The preference has no effect. The app navigates to the deeplink URL. | To keep handling deeplinks in your own code, define a `window.handleOpenURL` function. |
| A deeplink with a scheme other than the app's URL scheme and the app name as the host | The app doesn't handle the deeplink. | Use the app's URL scheme in your deeplinks. |

## Customizing the behavior in MABS 12 or earlier {#customizing-the-behavior}

<div class="info" markdown="1">

Applies only to mobile apps built with MABS 12 or earlier. For apps built with MABS 13 or later, refer to [Deeplinks in MABS 13 or later](#mabs-13).

</div>

This behavior can be changed by using the `DeepLinksHandlerType` preference in the [extensibility configurations](./extensibility-configurations-json-schema.md). The preference can have 4 different values:

* `default`: performs a screen navigation to the URL _(the default behavior)_
* `event`: fires an event to the `OSDeepLinksHandlerChannel` _(does not navigate)_
* `function`: calls the `handleOpenURL` function _(does not navigate)_
* `legacy`: loads the URL in the webview directly, which performs a page reload _(the behavior from MABS 8 and earlier)_

Example using `function`:

```
{
    "preferences": {
        "global": [
            {
                "name": "DeepLinksHandlerType",
                "value": "function"
            }
        ]
    }
}
```

In order to use the `event` and `function` options, the specific handler must be defined in a script that's loaded by the app module.

Example for `event`:

```
var channel = cordova.require("cordova/channel");
if (channel) {
    channel.OSDeepLinksHandlerChannel.subscribe(function (url) {
        ...
    });
}
```

Example for `function`:

```
window.handleOpenURL = function (url) {
    ...
}
```

## Distribution

To make this change available for the users, [publish and generate a new mobile application](<../generate-distribute-mobile-app/intro.md>) and distribute it.
