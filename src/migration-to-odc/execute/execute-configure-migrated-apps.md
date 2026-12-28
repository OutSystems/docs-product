---
summary: Converted O11 apps in OutSystems Developer Cloud (ODC) need settings, custom domains, external databases, REST services, and private gateways set up.
guid: 024212bc-2069-42b6-ac89-aa024b0e9410
locale: en-us
app_type: mobile apps, reactive web apps, traditional web apps
tags:
  - Domains
  - External Databases
  - Private Gateway
  - REST
  - Security
  - Settings
  - Site Properties
platform-version: o11
figma: https://www.figma.com/design/daglmSUESdKw9J3HdT87a8/O11-to-ODC-migration?m=auto&node-id=2150-444&t=HG8PieYurYat1wsj-1
audience:
  - Developer
  - Platform administrator
outsystems-tools:
  - service studio
  - portal
coverage-type:
  - apply
topic:
  - configure-converted-apps
isautopublish: true
---

# Configure converted apps

After [converting your apps' code](execute-about-migrate-code.md), you may need to configure some settings to ensure the converted apps work correctly.

![A diagram displaying the current state of app conversion, highlighting the 'Execute app conversion' step.](images/execute-config-migrated-apps-diag.png "Execute App Conversion Step")

You may need to configure the following:

* If the O11 apps used Site Properties (Settings in ODC) and Timers, configure them in Portal, refer to [Configuration management](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/configuration_management/).

* In O11, Site Properties that are set as **secret** are converted as non-secret values. You must set these values as Settings in ODC and manually set them as Secret. To set app Configurations as secrets, refer to [Set as a secret](https://success.outsystems.com/documentation/outsystems_developer_cloud/security_of_outsystems_developer_cloud/set_as_secret/).

* To configure custom domains, refer to [Configure custom domains](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/configure_custom_domains_for_apps/).

* Configure the access to external databases by referring to [Integrate with external data sources](https://success.outsystems.com/documentation/outsystems_developer_cloud/integration_with_external_systems/integrate_with_external_data_sources/).

* In ODC Portal, configure the endpoint of consumed REST services across the stages.

* If your apps need to access resources that aren't publicly accessible, like private REST endpoints or private external databases, [configure the private gateways](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/configure_a_private_gateway_to_your_network/).

* If your converted apps use emails, configure the SMTP server in Portal, refer to [Configure emails](https://success.outsystems.com/documentation/outsystems_developer_cloud/managing_outsystems_platform_and_apps/configure_emails/).

## Next steps

* Test your apps before deploying them to the QA and Production stages.
* Run a load test on the converted apps in ODC before you go live.
* Deploy your apps to the stages where you want to migrate data to.
* Delete any testing app data you added to the converted ODC apps.
* [Migrate data](execute-about-migrate-data.md).
