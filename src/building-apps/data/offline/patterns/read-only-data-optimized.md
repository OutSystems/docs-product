---
summary: Read-Only Data Optimized pattern in OutSystems 11 (O11) syncs only changed or deleted records to local storage using timestamps, reducing data transfer in offline mobile apps.
tags:
  - Data
  - Data Model
  - Data Synchronization
  - Entities
  - Logic
  - Mobile app
  - Optimization
locale: en-us
guid: 1a81a250-78b5-4d79-b161-3b501049e46c
app_type: mobile apps
platform-version: o11
figma: https://www.figma.com/file/iBD5yo23NiW53L1zdPqGGM/Developing%20an%20Application?node-id=743:2
audience:
  - Developer
outsystems-tools:
  - service studio
  - forge
coverage-type:
  - understand
  - apply
topic:
  - offline-synch
  - read-only-sync-pattern
---

# Read-Only Data Optimized

<div class="info" markdown="1">

Applies only to Mobile Apps.

</div>

This data synchronization pattern is recommended for mobile apps where end users only need to read data while the apps are offline and there are large amounts of data, as follows:

* The server database holds the master data which can change over time.
* Synchronization is optimized to transfer only data that needs to be updated in the local storage of the device.
* Data modifications performed on the device are not propagated to the server.

The following is an overview of the Read-Only Data Optimized pattern logic:

1. ![Icon representing a client device in the Read-Only Data Optimized pattern](images/icon-client.png "Client Icon") Invokes server to get data.

1. ![Icon representing a server in the Read-Only Data Optimized pattern](images/icon-server.png "Server Icon") Returns database data.

1. ![Icon representing a client device in the Read-Only Data Optimized pattern](images/icon-client.png "Client Icon") Deletes and recreates data in the local storage with the data received from the server.

Download the [sample module for the Read-Only Data Optimized pattern](http://www.outsystems.com/forge/component/1638/Offline+Data+Sync+Patterns/), that uses companies as an example of data to synchronize. The following sections provide detailed descriptions of the data model and logic used in the sample module.

## Data Model

This sample defines a database entity `Company` and its local storage counterpart `LocalCompany`. Additionally, the `SyncProperties` local storage entity keeps the date and time of the last synchronization.

![Diagram of the Read-Only Data Optimized data model showing database entities and relationships](images/read-only-data-optimized-data-model.png "Read-Only Data Optimized Data Model")

1. Tracks changed records by storing the timestamp when the record was last updated or created.
1. Tracks deleted records.
1. Timestamp of the last synchronization. Note that this timestamp is established by the server to avoid problems due to clock differences between client and server.

The application logic must keep the entity attributes `ModifiedOn` and `IsActive` updated.

## OfflineDataSync Logic

The following is a description of the logic of the `OfflineDataSync` client action:

![Flowchart illustrating the logic of the OfflineDataSync client action in the Read-Only Data Optimized pattern](images/read-only-data-optimized-offlinedatasync.png "OfflineDataSync Logic Diagram")

1. Obtains the timestamp of the last synchronization.
1. Calls the `ServerDataSync` server action to retrieve data from the database that changed since the last synchronization. The server returns a list of changed or added Company records, a list of deleted (inactive) Company records, and the timestamp of this synchronization.
1. Updates the Company records in the local storage using the list of changed or added records returned by the server.
1. Iterates the list of deleted (inactive) Company records returned by the server and deletes the corresponding records in the local storage.
1. Updates the entity attribute `SyncProperties.LastSync` with the timestamp of this synchronization returned by the server.

## ServerDataSync Logic

The following is a description of the logic of the `ServerDataSync` server action:

![Flowchart illustrating the logic of the ServerDataSync server action in the Read-Only Data Optimized pattern](images/read-only-data-optimized-serverdatasync.png "ServerDataSync Logic Diagram")

1. Assigns the timestamp of this synchronization to an output parameter.

1. Obtains the list of changed or added Company records since the last synchronization. The aggregate uses the following filter:

        Company.IsActive = True and
        (Company.ModifiedOn = NullDate() or Company.ModifiedOn >= LastSync)

1. Obtains the list of all deleted (inactive) Company records since the last synchronization. The aggregate uses the following filter:

        Company.IsActive = False and
        (Company.ModifiedOn = NullDate() or Company.ModifiedOn >= LastSync)

1. Assigns the timestamp and the two lists of Company records to the output parameters of the action.
