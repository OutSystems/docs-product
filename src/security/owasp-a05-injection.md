---
summary: OWASP A05 in OutSystems 11 (O11) explains prepared statements, escaped content, injection warnings, encode functions, and your input duties.
locale: en-us
guid: 4deaa5db-4916-4cef-b4a6-ff960963e765
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma:
coverage-type:
  - understand
topic:
  - prevent-sql-injection
  - encode-custom-html-javascript
  - use-sanitization-api
audience:
  - Architect
  - Developer
  - Front-end developer
  - Tech lead
tags:
  - JavaScript
  - LDAP
  - OWASP
  - Security
  - SQL
  - Web
outsystems-tools:
  - service studio
  - code quality
helpids:
isautopublish: true
---

<!--
DRAFT for TK-25168. O11 copy of the ODC page owasp-a05-injection.md in docs-next.
Resolve and delete these notes before publishing.

* Non-blocking: no product doc says that the Escape Content property protects
  from cross-site scripting (XSS). This page states that O11 escapes content
  by default and doesn't claim XSS protection (CD exclusion list).
* The first-aid page says that Expand Inline deactivates the escaping of
  expressions. In the O11 docs, Expand Inline applies to SQL query
  parameters, and the Escape Content property controls expressions. This page
  follows the O11 docs.
* VerifyJavascriptLiteral is deprecated in the O11 Sanitization API, so this
  page doesn't list it.
* The ODC page lists the WAF of ODC. No O11 doc says which injection attacks
  the O11 Cloud WAF blocks, so this page doesn't mention it.
-->

# OWASP A05 injection in O11

Injection happens when an app sends untrusted input to an interpreter as part of a command or query. Examples are SQL injection and cross-site scripting. The OWASP Top 10:2025 report lists this category at rank #5, down from #3.

This article covers A05 in OutSystems 11 (O11). It lists the protections that apply by default, the functions and warnings that you use, and the input validation that remains yours.

<div class="info" markdown="1">

Each section of this article states whether a mechanism applies to OutSystems Cloud, to self-managed installations, or to both. In a self-managed installation, you install and operate the servers of each environment, including Platform Server, Service Center, and LifeTime. For more information, refer to [Possible setups for an OutSystems infrastructure](../setup-infra-platform/setup/possible-setups/intro.md).

</div>

## Injection protections that O11 applies by default {#covered-by-default}

The following protections apply in OutSystems Cloud and in self-managed installations without any setup.

### Prepared statements for SQL queries {#prepared-statements}

O11 runs the SQL queries that you define in SQL elements as prepared statements. A prepared statement uses parameters, and a parameter holds a value of one type, not an SQL fragment.

This protection ends if you enable the **Expand Inline** property of a Query Parameter. O11 then adds the value to the SQL statement without turning it into a literal. The property is disabled by default.

For more information, refer to [SQL Injection Warning](../ref/errors-and-warnings/warnings/sql-injection-warning.md).

### Escaped content {#escaped-content}

O11 escapes content by default before it shows the content to the user, for example in expressions. When you set the **Escape Content** property of an expression to **No**, O11 shows the content as is. Encode the content that comes from end users before you show it.

For more information, refer to [Injection and Cross Site Script - XSS](injection-XSS/Injection-and-Cross-Site-Script-XSS.md).

## Functions and warnings that you use {#you-configure}

O11 provides the following mechanisms in OutSystems Cloud and in self-managed installations. Each one protects only the code where you apply it.

### Injection warnings in Service Studio {#injection-warnings}

Service Studio shows the following warnings when your code is exposed to injection:

* **SQL Injection Warning**: You enabled **Expand Inline** on a Query Parameter.
* **HTML Injection Warning** and **JavaScript Injection Warning**: An expression gets its value from end-user input.
* **LDAP filter injection warning**: Part of the **Filter** argument of an LDAP action is possibly unsafe.

The HTML, JavaScript, and LDAP warnings name the functions that protect the value. Hide the SQL Injection Warning only after you check that the SQL statement doesn't contain values from end users.

For more information, refer to [SQL Injection Warning](../ref/errors-and-warnings/warnings/sql-injection-warning.md), [HTML Injection Warning](../ref/errors-and-warnings/warnings/html-injection-warning.md), [JavaScript Injection Warning](../ref/errors-and-warnings/warnings/javascript-injection-warning.md), and [LDAP filter injection warning](../ref/errors-and-warnings/warnings/ldap-filter-injection-warning.md).

### Encode functions {#encode-functions}

The built-in functions **EncodeSql**, **EncodeHtml**, **EncodeJavaScript**, and **EncodeUrl** replace reserved characters in text for one context. Each function has limits:

* **EncodeSql** encodes string literals only. On its own, it doesn't protect from SQL injection. Use it when **Expand Inline** is enabled.
* **EncodeHtml** encodes text for HTML literals only. On its own, it doesn't protect from cross-site scripting (XSS) or JavaScript injection.
* **EncodeJavaScript** encodes text for JavaScript literals only. On its own, it doesn't protect from XSS or JavaScript injection.
* **EncodeUrl** encodes text for URL parameter values, for example when you build a URL to an external site.

For more information, refer to [Text built-in functions](../ref/lang/auto/builtinfunction-text.md).

### Sanitization API {#sanitization-api}

The Sanitization extension provides server actions for HTML and SQL snippets that include untrusted content. **SanitizeHtml** sanitizes the HTML that you provide. **BuildSafe_InClauseIntegerList** and **BuildSafe_InClauseTextList** build values for an SQL `IN` clause. Use **BuildSafe_InClauseTextList** only in queries to the main database of the platform.

For more information, refer to [Sanitization API](../ref/apis/auto/sanitization-api.final.md).

### Injection findings in Code Quality {#code-quality-findings}

Code Quality reports security findings for SQL injection and for JavaScript or HTML injection in your apps.

For more information, refer to [Code analysis patterns](../monitor-and-troubleshoot/manage-tech-debt/code-patterns/ref-code-patterns.md#security).

## Input validation that remains your responsibility {#your-responsibility}

Under the OutSystems Cloud shared responsibility model, you own the security of the apps you build. For this category, validate the input that you add to queries, HTML, or JavaScript.

In a self-managed installation, you also operate the infrastructure and the platform.

For more information, refer to [OutSystems Cloud shared responsibility model](https://www.outsystems.com/tk/redirect?g=b04339ce-7b9f-4c93-94b7-e4cf397eab47).

## Related resources

For more information about how OutSystems secures O11, refer to the following articles:

* [Security and compliance](intro.md)
* [OWASP Top 10:2025 coverage in O11](owasp-top-10-coverage.md)
* [OWASP A04 cryptographic failures in O11](owasp-a04-cryptographic-failures.md)
* [OWASP A06 insecure design in O11](owasp-a06-insecure-design.md)
