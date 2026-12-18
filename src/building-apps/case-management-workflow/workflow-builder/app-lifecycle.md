---
tags:
  - Deploy
  - Development lifecycle
  - Groups
  - IT Teams
  - IT Users
  - Lifecycle
  - Workflows
summary: Explore app lifecycle management and user group handling in OutSystems 11 (O11) with Workflow Builder for efficient production deployment.
guid: 816ecd33-ab29-49d0-ae42-648840ac1251
locale: en-us
app_type: traditional web apps, mobile apps, reactive web apps
platform-version: o11
figma: https://www.figma.com/file/iBD5yo23NiW53L1zdPqGGM/Developing%20an%20Application?node-id=4376:916
audience:
  - Platform administrator
outsystems-tools:
  - workflow builder
  - outsystems users tool
coverage-type:
  - understand
topic:
  - wfb-group-naming
  - wfb-production-handoff
---

# App lifecycle management

<div class="warning" markdown="1">

Workflow Builder is scheduled for shutdown on February 1, 2027. Convert your apps to edit in Service Studio before then so you can keep making changes to them. Refer to [Converting a Workflow Builder app to Service Studio](how-convert-service-studio.md) for the steps.

</div>

Once you are comfortable with the generated app and want to evolve the app created in [Workflow Builder](http://workflowbuilder.outsystems.com/) to a production environment to make it available to your app end users, you have to contact your IT team.

<div class="info" markdown="1">
Note: Always make sure that you involve the IT team so that the overall experience with the Workflow Builder is as frictionless as possible.
</div>

During the development process, you defined groups of users. As the next step, and before the app is available to your end users, you need to share with your IT team the name of the groups you added to the workflow process. Also, you need to identify which users are part of each group. Your app is only ready for your users to access it after your IT adds this information in the OutSystems Users tools.

## Users and user group management

To manage users and groups the IT user needs to have access to the  [OutSystems Users tool](../../../user-management/end-user-manage/accessing-users.md), provided by OutSystems, that allows you to manage users.
To have access to this tool, OutSystems users need to have administrator privileges. Usually, your organization IT owns and manages this tool.

When publishing an app to your development environment, the Workflow Builder adds to the **OutSystems Users** the groups that your business users created in the apps they built in Workflow Builder.

 These groups have the following nomenclature when created by the Workflow Builder:

 The group requesters for each app have the following naming convention on the entity Group:

`[WB | App Name | Requesters]`

 Although the Workflow Builder user on the app sees the **Requesters** name, each group associated with a manual activity has the following naming convention on the entity Group:

`[WB | App Name | Group name]`

 For example, a group Managers of an **Expenses Approval** app would be called `WB | Expenses Approval | Managers`. The Workflow Builder user only sees the name **Managers** within the Workflow Builder app.

![Screenshot showing how user groups are named and managed in Workflow Builder](images/wfb-users-groups.png "Workflow Builder User Groups")
