---
summary: OWASP A10 in OutSystems 11 (O11) explains transaction rollback, exception handlers, Abort Transaction, REST errors, and your error duties.
locale: en-us
guid: e1aea8d5-03ab-427b-8510-c86c1a2b8ee9
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - exception-handling
  - custom-rest-errors
audience:
  - Architect
  - Developer
  - Tech lead
tags:
  - Data Integrity
  - Logging
  - Logic
  - OWASP
  - REST
  - Security
outsystems-tools:
  - service studio
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a10-mishandling-exceptional-conditions.md in docs-next.
Resolve and delete these notes before publishing.

* Non-blocking: no product doc says what the default Common\OnException
  action shows end users. The page doesn't claim it.
* The ODC page covers platform timeouts. No O11 doc lists equivalent limits,
  so this page doesn't include them.
-->

# OWASP A10 mishandling of exceptional conditions in O11

Mishandling of exceptional conditions covers how apps respond to errors and unexpected states. An unhandled error can leave data in an inconsistent state. It can also show internal details to users. The OWASP Top 10:2025 report adds this category at rank #10.

This article covers A10 in OutSystems 11 (O11). It lists the error handling that applies by default, the mechanisms you set up, and the error handling that remains yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Error handling that O11 applies by default {#covered-by-default}

The following error handling applies in OutSystems Cloud and in self-managed installations without any setup.

### Rollback of uncaught exceptions {#rollback}

O11 begins a database transaction on the first access to the database in a request. If an exception isn't caught, O11 rolls back that transaction, which reverts the changes made within it.

The rollback doesn't undo changes that a **CommitTransaction** action already committed. It also doesn't cover external systems. O11 opens a separate transaction for each external system and commits each one independently.

For more information, refer to [Handling transactions](../ref/data/database/handling-transactions.md).

### Default handler for unhandled exceptions {#global-exception-handler}

Each module has a Global Exception Handler. By default, it's the On Exception action of the Common UI flow.

The Global Exception Handler doesn't cover the **OnApplicationReady** event handler, so handle errors in that action itself. In logic that a timer starts, only Exception Handler elements handle exceptions.

For more information, refer to [Exception Handling Mechanism](../building-apps/handling-exceptions/handling-mechanism.md).

### Built-in error handling in exposed REST APIs {#exposed-rest-errors}

An exposed REST API method can raise an exception that you don't handle. In that case, O11 rolls back the database changes and returns the HTTP status code 500. The response body includes the error message of the exception, so the API consumer receives that message. To return a different status code and message, throw a custom error.

For more information, refer to [Built-in error handling](../integration-with-systems/rest/expose-rest-apis/throw-a-custom-error-in-an-exposed-rest-api.md#built-in-error-handling).

## Error handling that you set up {#you-configure}

You handle exceptions in your logic with the following mechanisms, in OutSystems Cloud and in self-managed installations.

### Exception handlers in actions, UI flows, and modules {#exception-handlers}

You handle exceptions at the following levels:

* An Exception Handler element in the flow of an action
* An On Exception action in a UI flow
* The Global Exception Handler of the module

When an exception occurs, the flow restarts in the first Exception Handler that handles that exception type. For an exception from an integration, such as a consumed REST API, use an **All Exceptions** handler.

For more information, refer to [Exception Handling Mechanism](../building-apps/handling-exceptions/handling-mechanism.md).

### Properties for transactions and error logging {#exception-handler-properties}

The **Abort Transaction** property of an Exception Handler sets what happens to the uncommitted database changes:

* **Yes** (default): O11 rolls back the changes.
* **No**: The transaction continues as if no exception occurred. O11 commits it with the next **CommitTransaction** action, or typically at the end of the request.

The property is available in server-side logic and in Traditional Web Apps. In Reactive Web Apps and Mobile Apps, it isn't available in client-side logic.

The **Log Error** property sets whether O11 logs the exception. You review the logged exceptions in Service Center, under **Monitoring** > **Errors**.

For more information, refer to [Exception Handler](../ref/lang/auto/class-exception-handler.md).

### Error responses from consumed REST APIs {#consumed-rest-errors}

A consumed REST API can return an HTTP status code of 400 or above. In that case, O11 raises an exception, and you handle it in your logic. To change the error response before O11 raises the exception, use the **OnAfterResponse** callback.

For more information, refer to [Handling REST Errors](../integration-with-systems/rest/consume-rest-apis/handling-rest-errors.md).

## Error handling that remains your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, handle errors in your logic, and control the messages that users see.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A07 authentication failures in O11](owasp-a07-authentication-failures.md)
* [OWASP A09 security logging and alerting failures in O11](owasp-a09-security-logging-alerting-failures.md)
