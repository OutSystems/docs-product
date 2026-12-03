---
summary: OutSystems 11 (O11) allows configuring accessible domains for mobile apps to enhance security through allowlists.
tags:
  - Android
  - Cordova
  - Domains
  - iOS
  - Mobile app
  - Security
locale: en-us
guid: 0b12a757-5043-40ae-ac5f-4f009d2d5c5c
app_type: mobile apps
platform-version: o11
figma: https://www.figma.com/file/RizSdkiVSDYFb97Vqvc7oj/Delivering%20Mobile%20Apps?node-id=307:230
audience:
  - Developer
outsystems-tools:
  - service studio
coverage-type:
  - remember
  - apply
topic:
  - accessible-domains
  - allow-webview-navigation
isautopublish: true
---

# Configure accessible domains for your mobile app

<div class="info" markdown="1">

Applies only to Mobile Apps.

</div>

To enhance your mobile app's security, you can create a allowlist of domains that your mobile app can access. The `access` extended configuration entry allows you to define the allowlist. After this, when using HTTP connections, all non-allowlisted domains will be blocked.

To define the list of accessible domains for your mobile app do the following:

1. In Service Studio, select the module element (root item in the module tree), next in the properties editor, double-click on Extensibility Configurations. This opens the property editor window:

    ![Screenshot of Service Studio showing the path to access Extensibility Configurations for a mobile app module.](images/extensibility-configurations-ss.png "Service Studio Extensibility Configurations")

1. Add new entries following the [JSON template](<#accessible-domains-json-template>) to configure the allowed domains and sub-domains for your mobile app. If you have already defined extensibility configurations previously, make any necessary adjustments. Each entry must have at least an `origin` field containing the allowed URL schema and the allowed domain or sub-domains, you can use wildcards.

    In the next example below, the first entry will allow the mobile app to communicate with `assets.mycompany.com` using HTTP, while the second entry will allow the app to connect to all the sub-domains of `google.com`. All HTTP connections to any other domains will be blocked.

        {
            "access": [{
                "origin": "http://assets.mycompany.com"
            },{
                "origin": "http://*.google.com"
            }]
        }

1. After defining the domains that are accessible, users must install an [updated build of the mobile app](<../mobile-app-update-scenarios.md#situations-when-the-user-must-install-a-new-build>) on their devices for the changes to take effect.

## Default configuration

When no `access` JSON extensibility configuration entry is defined, the accessible domains by default, match the result of defining an entry with the following single list element:

```javascript
{
    "access": [{
        "origin": "*"
    }]
}
```

In other words, by default all domains are accessible, regardless of the exact protocol (HTTP or HTTPS) and domain name.

## Blocking HTTP connections

Using extended configuration entries to limit the domains that are accessible is useful when using **HTTP connections**. Since all domains accessed through HTTPS are already using a secure transport channel, when using HTTPS your application will be able to access any domains. To define limitations to the content that is loaded when using HTTPS connections, consider using [Content Security Policy directives](<../../../security/apply-content-security-policy.md>).

To block **all** HTTP connections (to any domain), use a configuration similar to the next example:

```javascript
{
    "access": [{
        "origin": "https://*/*"
    }]
}
```

In the previous example, by declaring that the only allowed origin must have an HTTPS protocol (regardless of the exact domain and URL), you will be effectively blocking all HTTP connections to every domain.

## Optional fields

<div class="info" markdown="1">

Applies only to **iOS**.

</div>

The only mandatory field in each list element (for both iOS and Android) is the `origin` field containing the allowed URL schema and domain. If this field is missing, your mobile app will not be generated successfully.

The following table lists the other available optional fields, for specific iOS configurations:

| Field Name | Applies to | Allowed Origin Values | Default Value |
| ---------------------------------------- | :----------: | :---------------------: | -------------- |
| `minimum-tls-version` | iOS 9+ | Any | `TLSv1.2` |
| `requires-forward-secrecy` | iOS 9+ | Any | `true` |
| `requires-certificate-transparency` | iOS 10+ | Any | `false` |
| `allows-arbitrary-loads-for-media` | iOS 10+ | `*` | `false` |
| `allows-arbitrary-loads-in-web-content` | iOS 10+ | `*` | `false` |
| `allows-local-networking` | iOS 10+ | `*` | `false` |

Note that the last three fields can only be included in an `access` list element whose `origin` field contains an `*` value.

Check the relevant Cordova ([Allow List Guide](<https://cordova.apache.org/docs/en/latest/guide/appdev/allowlist/>)) and Apple ([App Transport Security](<https://developer.apple.com/library/content/releasenotes/General/WhatsNewIniOS/Articles/iOS9.html#//apple_ref/doc/uid/TP40016198-SW14>)) documentation topics for more information on these fields.

## Allow navigation to other hosts {#allow-navigation}

The `access` entries control which domains the app can send requests to. They don't control which pages the main WebView can navigate to.

In apps built with MABS 13 or later, the main WebView only loads pages from the app's own host. Navigation to any other host, for example through a **RedirectToURL** destination, a link, or `window.location`, opens the URL in the device's default browser. `data:` URLs don't load in the WebView. Pages opened with the [InAppBrowser plugin](../../../integration-with-systems/mobile-plugins/inapp-browser/inapp-browser.md) aren't affected.

Some apps embed content from another host in the main WebView, for example a video player in an iframe. On iOS, the iframe stays blank unless its host is allowed. To allow the main WebView to load pages from other hosts, list them in `network.allowNavigation` in the extensibility configurations of the app, using the universal extensibility configurations schema:

```json
{
  "appConfigurations": {
    "network": {
      "allowNavigation": ["https://player.vimeo.com/*", "https://player.example.com/*"]
    }
  }
}
```

Each entry is a URL that uses `http` or `https` and names a host. You can use a wildcard for subdomains, for example `https://*.example.com/*`. Entries that don't follow this format, such as a wildcard host like `https://*/*`, fail the validation of the extensibility configurations. The app's own host is always allowed.

To use a different list on one platform, set `allowNavigation` under `android` or `ios`. A platform list replaces the global list for that platform. In the following example, iOS can load the Vimeo player and player.example.com, and Android can load the maps host only:

```json
{
  "appConfigurations": {
    "network": {
      "allowNavigation": ["https://player.vimeo.com/*", "https://player.example.com/*"]
    },
    "android": {
      "network": {
        "allowNavigation": ["https://maps.example.com/*"]
      }
    }
  }
}
```

Only add hosts whose content you want to show inside the app's WebView, because pages loaded there have access to the Cordova plugins of the app. For content you don't control, use the InAppBrowser plugin instead.

After changing the list, users must install an [updated build of the mobile app](<../mobile-app-update-scenarios.md#situations-when-the-user-must-install-a-new-build>) for the change to take effect.

## Accessible domains JSON template {#accessible-domains-json-template}

```javascript
{
    "access": [
        // Use the entries below to define which domains your mobile app can connect to
        {
            "origin": "<Protocol and URL of accessible domain>",
            "minimum-tls-version": "<Minimum required TLS version>",
            "requires-forward-secrecy": "<true_or_false>",
            "requires-certificate-transparency": "<true_or_false>"
        },
        // use the following template to set these three iOS-only fields
        {
            "origin": "*",
            "allows-arbitrary-loads-for-media": "<true_or_false>",
            "allows-arbitrary-loads-in-web-content": "<true_or_false>",
            "allows-local-networking": "<true_or_false>"
        }
    ]
}
```
