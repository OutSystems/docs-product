---
summary: 'Contacts plugin for OutSystems 11 (O11) mobile apps: add, find, pick, and remove device contacts using Service Studio client actions.'
tags:
  - Android
  - iOS
  - Mobile app
  - Native App
  - Plugins
  - Settings
locale: en-us
guid: 777b0874-e06c-4ff3-8d62-a973e1866f9f
app_type: mobile apps
figma:
audience:
  - Developer
  - Front-end developer
platform-version: o11
coverage-type:
  - apply
outsystems-tools:
  - service studio
isautopublish: true
topic:
  - contacts-plugin-reference
  - remove-contact-by-version
  - set-contacts-ios-permission
---

# Contacts plugin

Use the Contacts plugin to enable an app to access the contact list of a user's device.

<div class="info" markdown="1">

To install and reference a plugin in your OutSystems apps, refer to [Adding plugins](../intro.md#adding-plugins).

</div>

## Android permissions and Google Play requirements {#android-permissions}

By default, the plugin declares the `READ_CONTACTS` and `WRITE_CONTACTS` permissions in the manifest of your Android app.

Google Play restricts the `READ_CONTACTS` permission for apps that target Android 17 (API level 37) or higher, such as apps built with Mobile Apps Build Service (MABS) 13. An app that requests the permission must submit a Play Console declaration that explains why the Android Contact Picker isn't enough. For more information, refer to [Permissions and APIs that Access Sensitive Information](https://support.google.com/googleplay/android-developer/answer/16909972#contacts-permissions) in the Play Console Help.

If your app only needs the user to pick a phone number, email address, or postal address, use the **PickContactField** action and remove the permissions from your app. If your app needs other contact data, keep the permissions and submit the declaration. For more information about the action, refer to [Pick a contact field](#pick-contact-field).

### Configure the Android permissions {#configure-permissions}

From plugin version 5.1.0, use the `CONTACTS_PERMISSION_TYPE` Android preference to choose the contacts permissions that your app declares in its Android manifest.

The following table shows the values of the preference and their effect:

| Value                 | `READ_CONTACTS` | `WRITE_CONTACTS` | Actions that work                                                                                                                                         |
| :-------------------- | :-------------- | :--------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ReadWrite` (default) | Declared        | Declared         | All actions.                                                                                                                                              |
| `Read`                | Declared        | Not declared     | All actions except **AddToContacts** and **RemoveFromContacts**, which return an error.                                                                   |
| `None`                | Not declared    | Not declared     | **PickContactField** works. **AddToContacts**, **FindContact**, **PickContact**, and **RemoveFromContacts** return an error.                              |

The values are case-sensitive. If you don't set `CONTACTS_PERMISSION_TYPE`, or you set an unrecognized value, the app declares both permissions.

To remove the contacts permissions from your Android app, do the following:

1. Update the Contacts plugin in your app to version 5.1.0 or later.
1. Make sure that the app doesn't use the **AddToContacts**, **FindContact**, **PickContact**, and **RemoveFromContacts** actions.
1. Add the `CONTACTS_PERMISSION_TYPE` Android preference to your app's extensibility configurations file, as follows:

    ```json
    {
        "preferences": {
            "android": [
                {
                    "name": "CONTACTS_PERMISSION_TYPE",
                    "value": "None"
                }
            ]
        }
    }
    ```

1. Rebuild the native app.

## Add the iOS permission for contact access {#ios-permission}

To use the Contacts plugin on iOS, provide a description for the `NSContactsUsageDescription` property list key.

Set the iOS permission in your app's extensibility configurations file. OutSystems recommends the universal extensibility configurations schema:

```json
{
    "appConfigurations": {
        "permissions": {
            "ios": {
                "NSContactsUsageDescription": "We access your contacts to create or search them."
            }
        }
    }
}
```

For MABS versions earlier than 12, use the Cordova-based extensibility configurations schema:

```json
{
    "preferences": {
        "ios": [
            {
                "name": "NSContactsUsageDescription",
                "value": "We access your contacts to create or search them."
            }
        ]
    }
}
```

If you don't set these descriptions, the plugin uses the default value shown in the examples.

## Use the plugin actions {#use-plugin}

To use the Contacts plugin actions, do the following:

1. In **Service Studio**, go to **Logic** > **Client Actions** > **ContactsPlugin**.
1. Drag an action to your logic flow.
1. Check the **Success** output. If it's **False**, use the **Error** output to handle the failure.

<div class="info" markdown="1">

To prevent errors, call the **CheckContactsPlugin** action to check whether the plugin is available before you call any other client action.

</div>

## Add a contact {#add-contact}

To add a contact to the device's contact list, use the **AddToContacts** action. Set the **FirstName**, **LastName**, **Phone**, and **Email** input parameters.

## Find a contact {#find-contact}

To search for a contact in the device's contact list, use the **FindContact** action. Set **SearchParameter** to the text to search for, and set **MultipleContacts** to return one or all matches. The action returns the matching contacts in the **Contacts** output list.

## Pick a contact {#pick-contact}

To let the user select a contact using the device's native contact picker, use the **PickContact** action. The action returns the selected contact in the **Contact** output parameter.

On Android, **PickContact** requires the `READ_CONTACTS` permission. To pick a value without the permission, refer to [Pick a contact field](#pick-contact-field).

## Pick a contact field {#pick-contact-field}

To let the user pick a phone number, email address, or postal address without the contacts permission, use the **PickContactField** action. The action works on Android and iOS, and needs no contacts permission on either platform.

Set the **FieldToSelect** input parameter to the kind of information to pick: `ContactFieldToSelect.PhoneNumber`, `ContactFieldToSelect.Email`, or `ContactFieldToSelect.Address`. The device's contact picker shows only that kind of information, and the user selects one value.

The action returns only the value that the user picked, not a full contact. The **PickedContactField** output parameter contains the value.

Compared to **PickContact**, **PickContactField** has the following limitations:

* The user picks one kind of information for each call.
* The result has no contact ID, so you can't pass it to **RemoveFromContacts**.

## Remove a contact {#remove-contact}

To remove a contact from the device's contact list, use the **RemoveFromContacts** action.

From version 5.0.0 of the plugin, you can provide the **ContactId** input parameter. For older versions, you must provide the **Contact** input parameter. Typically, you first retrieve this contact by calling **FindContact** or **PickContact**.

If you use version 5.0.0 or later but want to remove the contact by providing the full **Contact** object, use the **DEPRECATED_RemoveFromContacts** client action.

## Handle errors {#handle-errors}

Apps with the Contacts plugin run on many Android and iOS devices, with different hardware and configurations. To prevent the app from crashing, handle the errors in your logic.

The following output parameters tell you whether an action succeeded. Use them with **If** nodes to branch your logic.

| Variable    | Action              | Description                                          |
| :---------- | :------------------ | :--------------------------------------------------- |
| IsAvailable | CheckContactsPlugin | True if the Contacts plugin is available in the app. |
| Success     | AddToContacts       | True if adding a contact was successful.             |
| Success     | FindContact         | True if finding contacts was successful.             |
| Success     | PickContact         | True if picking a contact was successful.            |
| Success     | PickContactField    | True if picking a contact field was successful.      |
| Success     | RemoveFromContacts  | True if removing a contact was successful.           |

On Android, an action that needs a contacts permission that the app doesn't declare returns the error code `OS-PLUG-CONT-0021`. For more information, refer to [Configure the Android permissions](#configure-permissions).

## Contacts plugin actions {#plugin-actions}

The plugin provides the following actions.

| Action              | Description                                                                                                                                                                                 |
| :------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| CheckContactsPlugin | Checks if the Contacts plugin is available in the app.                                                                                                                                      |
| AddToContacts       | Adds a contact to the device's contact list.                                                                                                                                                |
| FindContact         | Searches for a contact in the device's contact list.                                                                                                                                        |
| PickContact         | Opens the device-specific contact picker to pick a contact from the device's contact list.                                                                                                  |
| PickContactField    | Opens the device-specific contact picker to pick a specific contact field from the device's contact list. On Android, this action doesn't require contacts permissions, unlike PickContact. |
| RemoveFromContacts  | Removes a contact from the device's contact list.                                                                                                                                           |

## MABS compatibility {#mabs-compatibility}

The following table lists the MABS versions that each Contacts plugin version supports.

| Plugin version  | Compatible with MABS version |
| :-------------- | :--------------------------- |
| 5.0.0 and later | MABS 11.2 and later.         |
| 4.0.7 and later | MABS 11.0 and later.         |

## Related resources {#related-resources}

The following resource describes the plugin source code:

* [Contacts plugin repository on GitHub](https://github.com/ionic-team/cordova-outsystems-contacts)
