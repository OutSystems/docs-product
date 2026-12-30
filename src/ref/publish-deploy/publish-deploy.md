---
summary: 'OutSystems 11 (O11) publish, deploy, republish, and redeploy explained: what each action does, when to use it, and how they differ.'
tags:
  - 1-Click Publish
  - Deploy
  - Development lifecycle
  - Lifecycle
locale: en-us
guid: 0C021138-FA51-4A62-97E2-EC6C030FFDA4
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/eFWRZ0nZhm5J5ibmKMak49/Reference?node-id=2322:3941
audience:
  - Developer
  - Front-end developer
  - Platform administrator
outsystems-tools:
  - service studio
  - service center
coverage-type:
  - remember
  - understand
topic:
  - deploy-applications-o11
  - publish-an-app-o11
  - republish-vs-redeploy
isautopublish: true
---

# Publishing and deploying an OutSystems app

To make your app available to users, complete steps such as publishing and
deploying your app. Sometimes, you need to republish or redeploy your apps.
Those actions are different from repeating a publish or deploy. This article
describes publish, deploy, republish, and redeploy.  

## Publish

When there are changes to your app, you can publish it to your development environment. This action compiles the code of your app, assigns the app an incremental version number, and makes the app available to the development environment. Once your app is published, you can test it and proceed to [deployment](#deploy).  

In **Service Studio**, click the **1 Publish** button to compile the code and publish the app.  

![Screenshot of the Service Studio interface with the '1 Publish' button highlighted](images/1-publish-ss.png "Publishing in Service Studio")

You can also add a message when publishing to describe the changes you made.

![Screenshot of Service Studio showing the Publish dropdown with 1-Click Publish and 1-Click Publish with Message options](images/publish-with-comment-ss.png "1-Click Publish with Message in Service Studio")

To publish with a message, click the dropdown arrow on the **1 Publish**
button. Then select **1-Click Publish with message**. You can also use
**Shift+F5** (Windows) or **Shift+Cmd+F5** (macOS).

In the dialog that opens, type your message and publish. The message is
optional and supports up to 2,000 characters. After publishing, the message is
a permanent, read-only record attached to that module version. For
information about viewing and querying these messages, refer to
[Track what your team publishes](#track-what-your-team-publishes).

In **Service Center**, click the **Publish** button.

![Screenshot of the Service Center interface with the 'Publish' button highlighted](images/publish-sc.png "Publishing in Service Center")

## Track what your team publishes

When a team member publishes a module version, they can leave a message describing what they changed. Reading these messages lets you see what a teammate changed without asking them directly.

You can view these messages in **Service Center** > **Factory** > **Modules**. Select the module, then check the **Versions** tab to see each version with its message. To query messages programmatically, for example from a custom tool or dashboard, use the public, read-only `Espace_CommitMessage` entity.

## Deploy

Deploying an app takes a version of the app from one environment and makes it available to a defined target environment, such as Quality or Production.  
Deploying an app and its modules from one environment to another implies that those modules  are recompiled in the target environment. The compilation ensures that the modules are updated according to the producers available in the target environment.  

![Flowchart illustrating the deployment process of an app using LifeTime](images/deploy-lt.png "LifeTime App Deployment Flowchart")

You can deploy your apps [using LifeTime](../../deploying-apps/deploy-an-application.md) or [using the LifeTime API](../apis/lifetime-deployment/v2/examples/api-deploy-app.md).  

## Republish

Sometimes, when deploying an app to a target environment, LifeTime detects the apps consuming functionality from the app being deployed. These consumer apps would have outdated dependencies with the current deployment. In the deployment plan, LifeTime suggests republishing these consumer apps in the target environment to ensure all its dependencies are up to date. Republishing these apps means that their code is recompiled and distributed to the application server. The version of those apps does not change as there were no changes made to those apps. You can choose not to republish these consumer apps, but it may lead to runtime errors.  

![Screenshot showing the LifeTime deployment plan suggesting republishing of consumer apps with outdated dependencies](images/deploy-dependencies-lt.png "LifeTime Republish Consumer Apps")

Learn more about [deploying an app with dependencies](../../deploying-apps/deploy-an-application-with-dependencies.md).

## Redeploy

When redeploying an app, the compiled code is redistributed to the application server, but it is not recompiled. Redeploying an app forces the latest compilation of the module to be resent and reloaded on all frontends.  

You can only redeploy an app in **Service Center**. Go to **Factory** > **Modules**, then select the module you want to redeploy and select **Redeploy Published Version**.

![Screenshot of the Service Center interface with the 'Redeploy Published Version' option for a module](images/redeploy-sc.png "Redeploying in Service Center")
