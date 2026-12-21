---
guid: db7ef6f5-e800-4b49-b17a-293bd284531d
locale: en-us
summary: OutSystems 11 (O11) AI-assisted conversion uses OutSystems MCP to fix, publish, and test Reactive modules against Traditional apps.
figma: https://www.figma.com/design/iBD5yo23NiW53L1zdPqGGM/Developing-an-Application?node-id=6716-106
coverage-type:
  - apply
  - unblock
content-type:
  - process
topic:
  - convert-to-reactive
app_type: traditional web apps
platform-version: o11
audience:
  - Developer
  - Front-end developer
  - Tech lead
tags:
  - Agentic
  - AI
  - Deploy
  - Refactoring
  - Security
  - Testing
  - Traditional Web
outsystems-tools:
  - service studio
helpids:
isautopublish: true
---

# Convert Traditional Web modules to Reactive with an AI agent

OutSystems enables you to run an AI-assisted process to [convert your OutSystems 11 (O11) Traditional Web modules to Reactive](traditional-to-reactive.md). The AI agent runs **Convert to Reactive** in Service Studio and then finishes and verifies the conversion with specific conversion skills.

This reduces the manual work of finishing a conversion screen by screen, as needed when [converting manually](convert-manually.md). Every change the agent makes is validated and security-reviewed, and you keep the decisions and the sign-off.

Three pieces work together:

* [MCP host](../../agentic-development/agentic-development-terminology.md): The AI application you work in, such as Claude Code or GitHub Copilot, on your own LLM subscription. Its agent plans the work and makes the edits.
* [OutSystems MCP](../../agentic-development/outsystems-mcp-overview.md): Built into Service Studio. It gives the agent the tools to read and change a module, run **Convert to Reactive** in Service Studio, validate, and publish.
* [Traditional to Reactive skills](https://github.com/OutSystems/outsystems11-traditional-reactive): A set of files, installed in your MCP host, with OutSystems know-how that the agent loads. The skills cover how Traditional patterns map to Reactive, the steps a conversion needs, the security reviews, and the runtime checks of the result.

![Diagram showing MCP hosts such as Claude Code, Cursor, Codex, and AWS Kiro connecting to the MCP server in Service Studio, which exposes tools for the OutSystems Model and the Platform Server.](images/traditional-reactive-ai-diag.png "Architecture of the AI-assisted conversion")

Everything runs on your machine. Only what the agent sends to its own model provider leaves your environment. For more information, refer to [Data flow](../../agentic-development/security-data-handling.md#data-flow).

## Stages of the AI-assisted conversion {#stages}

The AI-assisted conversion has three stages. The AI agent performs the steps marked **AI agent**, and you perform the other steps. The original module stays untouched.

* [Stage 1: Plan](#stage-plan)

    Determines the order for converting several apps. Skip this stage if you convert a single module.

    * [Start the plan](#plan-start): You paste the planning prompt and approve the session.

    * [Plan the order](#plan-order): The **AI agent** reads the apps and writes the conversion order to `migration/plan.md`.

* [Stage 2: Convert and fix each module](#stage-convert)

    Converts one module at a time. Repeat these steps for each module.

    * [Start the conversion](#start): You paste the conversion prompt and approve the session.

    * [Convert and fix the module](#convert): The **AI agent** converts the module and fixes it until it has no TrueChange errors.

    * [Verify the module at runtime](#verify): The **AI agent** compares the module's journeys with the Traditional app.

    * [Resolve the open items](#resolve): You decide what only you can decide.

    * [Reach the first candidate](#continue): You convert the remaining modules, and the agent writes a first-pass summary.

* [Stage 3: Validate](#stage-validate)

    Validates the journeys that cross modules and ends with your sign-off. Skip the validation steps if you convert a single module.

    * [Start the validation](#validate-start): You paste the validation prompt.

    * [Compare the journeys](#validate): The **AI agent** compares the journeys that cross modules or apps.

    * [Review and sign off](#review): You review the reports and accept the result.

<!-- Diagram placeholder: swimlane diagram with two lanes (You, AI agent) and three phases (Plan, Convert and fix each module, Validate). Show the cycle that repeats for each module in the second phase, and mark the planning step and the cross-module validation steps as optional. Create it with the process-swimlane-diagram skill after the steps are approved. -->

The agent tracks the work in a `migration` folder next to where you start the agent, and the folder carries context from one agent session to the next. After sign-off, you can [roll out the Reactive app](#rollout).

## Prerequisites {#prereq}

Before you start, make sure you meet the following requirements:

* The [required permissions](traditional-to-reactive.md#prereq).

* Service Studio 11.55.99 or later.

* OutSystems MCP set up and connected to your MCP host, including the OutSystems skill for O11. For the steps, refer to [Get started with OutSystems MCP](../../agentic-development/get-started.md).

* The Traditional to Reactive skills installed in your MCP host. For the instructions, refer to the README of the [outsystems11-traditional-reactive](https://github.com/OutSystems/outsystems11-traditional-reactive) repository.

* For the runtime checks, the following installed on the machine that runs your MCP host:

    * [Node.js](https://nodejs.org/) 18 or later

    * Chrome or Edge

### Prepare the environment {#prepare}

Before you prepare the environment, review the decisions about the conversion type, entities, and roles in [Before the conversion](traditional-to-reactive.md#before). Then prepare the environment so that the agent can convert, publish, and test modules without waiting for you. Follow these steps:

1. Confirm that the Traditional app is published and works in a development environment.

    The agent compares the converted app with this app at runtime.

1. Make sure the environment holds only synthetic test data.

    The agent sends what it reads to its model provider, so no environment that the agent can reach can hold real personal data.

1. In Service Studio, go to **Edit** > **MCP Server**, and click **Start MCP server**.

1. In the **MCP Server** window, set **Write permissions** to **Allow automatically merge and publish**.

    With this setting, the session approval is the only prompt you see during a run. Without it, each merge opens the **Compare and Merge** window and the agent can't publish without you. The setting removes the review in **Compare and Merge**, so use it only in a development environment. For more information, refer to [Write review](../../agentic-development/security-data-handling.md#write-review).

1. Install the Reactive versions of the Forge components that the app uses.

    The agent can't install Forge components. When it needs one, it records the component in `HANDOFF.md` and continues with other work.

1. Configure the connectors that need credentials.

    The agent can't configure connectors. It records them in `HANDOFF.md` in the same way.

1. Create a test account for each role the app has.

    Use low-privilege accounts that aren't your own and aren't used anywhere else.

1. Set the test account in the environment variables `T2R_TEST_USER` and `T2R_TEST_PASSWORD`, in the terminal where you start your MCP host.

    This keeps the password out of the chat. Use one of the following sets of commands:

    ```
    export T2R_TEST_USER=<TEST_USER>
    export T2R_TEST_PASSWORD=<TEST_PASSWORD>
    ```

    ```
    $env:T2R_TEST_USER = "<TEST_USER>"
    $env:T2R_TEST_PASSWORD = "<TEST_PASSWORD>"
    ```

    Start your MCP host from the same terminal session.

## Stage 1: Plan {#stage-plan}

In this stage, the AI agent determines the order for converting a group of apps. Skip this stage if you convert a single module. The conversion prompt in stage 2 converts the module's producers first.

### Start the plan {#plan-start}

**Actor**: You

The planning prompt runs outside the skill and changes nothing. Follow these steps to start the plan:

1. Start your MCP host in an empty working folder.

    The agent creates the `migration` folder in this folder.

1. In your MCP host, paste the prompt [Plan the migration of a group of apps](ai-agent-prompts.md#plan).

    Replace the app names in the prompt with the names of the Traditional Web apps to convert.

1. In Service Studio, click **Allow** in the **Allow AI agent to connect?** dialog.

    If the dialog times out, refer to [Troubleshoot a conversion](#troubleshooting).

### Plan the order {#plan-order}

**Actor**: AI agent

<div class="info" markdown="1">

The AI agent runs this step. It only reads the modules, and it changes and publishes nothing.

</div>

The agent does the following:

* Finds the modules of each app and reads their references.
* Notes each module's producers, whether a Reactive module converted from it already exists, the Forge or platform components that need a Reactive version, and the connectors you must configure.
* Orders the modules so that every producer comes before its consumers, and breaks a cycle at the module that takes least from the others.
* Groups the modules so that shared producers come first, followed by one app at a time, with smaller apps first.
* Writes the order, the reason for each position, and what you must install or configure before each group to `migration/plan.md`.

The plan converts the modules that have Traditional UI. It points consumers to the existing Reactive version of a module that already has one, and keeps modules with no screens or blocks as they are.

Review `migration/plan.md` before you start the first conversion.

## Stage 2: Convert and fix each module {#stage-convert}

In this stage, you and the AI agent convert one module at a time. Repeat the steps for each module, in the order of `migration/plan.md` if you planned the order.

### Start the conversion {#start}

**Actor**: You

The skill converts one module per run. The agent finds and opens the module through the MCP, so you don't need to open the module in Service Studio first. Service Studio must be running with the MCP server started. Follow these steps:

1. Start your MCP host in the working folder.

    Use the folder where you ran the plan. Otherwise, use an empty folder. The agent creates the `migration` folder in this folder.

1. In your MCP host, paste the prompt [Convert one module](ai-agent-prompts.md#convert-one), and replace `MODULE_NAME` with the name of the Traditional module.

    If you planned the order, paste the prompt [Run the plan module by module](ai-agent-prompts.md#run-plan) instead. To continue a module that you already converted with Convert to Reactive in Service Studio, use the second prompt in [Convert one module](ai-agent-prompts.md#convert-one).

1. In Service Studio, click **Allow** in the **Allow AI agent to connect?** dialog.

    Approve the dialog as soon as it appears. An unanswered dialog times out after about five minutes. If it times out, reply `try again` in the agent session and approve the dialog again.

<div class="warning" markdown="1">

Don't edit, close, or reopen the modules in scope while the agent works. The agent's merges replace the whole module, so your edits are lost. To change something, tell the agent or pause the run.

</div>

Keep each run in the foreground session that started it.

### Convert and fix the module {#convert}

**Actor**: AI agent

<div class="info" markdown="1">

The AI agent runs this step. You can follow its progress in the MCP host and in `migration/log.md`.

</div>

The agent converts each module as follows:

1. Converts producers before consumers, in this order: theme and layout modules, shared UI blocks, and end-user modules. A module is converted only after its producers are published.

1. Checks that the UI elements each consumer reuses from other modules, such as the layout, login information, or menu, are public and published in the converted producer first.

1. Converts the module through the MCP with Convert to Reactive.

1. Builds a work list from the TrueChange errors, warnings, mock elements, and "to be fixed" placeholders.

1. Fixes the work list in small batches, and passes each change through the checks listed after this procedure.

1. Revalidates the module and adds new errors to the work list. The agent repeats the fixes until the module has no TrueChange errors.

1. Reviews the module for security once.

1. Publishes the module and confirms that the server serves the new version.

Every change passes through the following checks, in order:

1. A dry run, which reports TrueChange messages without saving.

1. The change, which the agent makes through the OutSystems Model API.

1. A read back, which confirms that the change landed.

1. A fix for every TrueChange error.

1. A flow layout check, which keeps the logic readable.

1. A security review of the units the change touched and their direct callers.

1. A merge into the module open in Service Studio.

1. A deployment check after publishing.

The agent records what it can't resolve by itself:

* **Judgment calls**: When a fix changes behavior or needs business knowledge, the agent records a recommendation in `migration/screens.md` and continues.
* **Behavior removed for security**: Some Traditional behavior is insecure by design, such as an action that signs in with a fixed user name and password. The agent removes the behavior and records what users notice in `migration/security-review.md`. You accept or reject each item at sign-off.

### Verify the module at runtime {#verify}

**Actor**: AI agent

Before the next module, the agent compares the module's journeys with the Traditional app. Differences found here cost less to fix, especially in producers, because they otherwise spread to every consumer.

<div class="info" markdown="1">

The AI agent runs this step. It changes data only where you allowed it. On a shared server, tell the agent whether the checks can change test data. Otherwise, the agent lists those checks as not verified.

</div>

The agent does the following:

1. Signs in to each app through its real login screen, with the test accounts from the environment variables.

1. Runs each journey of the module in both apps, at 1920×1080 and at 1366×768.

1. Compares the two apps, using the checks in the following table.

1. Fixes each difference, publishes the module, confirms that the change is live, and runs the journey again.

1. Republishes a producer when a fix changes it, refreshes the references of its consumers, and runs their journeys again.

The agent compares the following:

| Check | What must match |
| --- | --- |
| UI | Layout, fields, buttons, lists, and messages are present, visible, and in place at both window sizes. |
| Behavior | Navigation, forms, validations, errors, and confirmations. |
| Data | The same records and counts for the same user. |
| Access | What each role can see and do, including direct URLs. |
| Errors | No console errors, failed requests, or new Service Center errors. |

Visual differences that come from OutSystems UI count only if they change what a user can do. A difference that remains after three attempts, or that needs a business decision, becomes a **Needs you** item in `migration/screens.md`. The agent writes the results to `migration/parity-report.md`.

### Resolve the open items {#resolve}

**Actor**: You

The agent records what it needs from you and continues with the work that doesn't depend on it. It stops only when nothing else can move. Follow these steps to resolve the open items:

1. Open `migration/HANDOFF.md`.

    The file lists the business decisions, the behavior removed for security, and the Forge components and connectors that only you can install or configure.

1. Make each decision and complete each action.

1. Reply in the agent session when you decide.

The `migration/screens.md` file lists the screens marked **Needs you**, each with a recommended action. To steer the run, write to the agent in your own words or use a prompt from [Steer a run](ai-agent-prompts.md#steer). For example, ask for a fix or close a screen.

### Reach the first candidate {#continue}

**Actor**: You

When the agent finishes a module, it updates the tracking files and tells you. Each agent session converts one module, and the agent reads the `migration` folder to continue where the previous session stopped. Follow these steps to convert each remaining module:

1. Start a fresh agent session from the same working folder.

1. In your MCP host, paste the prompt [Run the plan module by module](ai-agent-prompts.md#run-plan).

    If you didn't plan the order, paste the prompt [Convert one module](ai-agent-prompts.md#convert-one) and name the next module.

1. Wait for the agent to report that the module is done.

Repeat these steps until every module is converted. When every module is live with no TrueChange errors and verified for its own journeys, the agent writes a first-pass `migration/summary.md`. The app then opens end to end.

## Stage 3: Validate {#stage-validate}

In this stage, you validate the journeys that cross modules or apps, and then review and sign off the conversion. Each module run already tests its own module, so skip the validation steps if you convert a single module.

### Start the validation {#validate-start}

**Actor**: You

The validation prompt runs outside the skill, after you convert a group of modules. Follow these steps to start the validation:

1. Start a fresh agent session from the same working folder.

1. In your MCP host, paste the prompt [Validate journeys across apps](ai-agent-prompts.md#validate-prompt).

    The prompt signs in with one test account for each role. Set these accounts in the environment variables before you start your MCP host.

### Compare the journeys {#validate}

**Actor**: AI agent

<div class="info" markdown="1">

The AI agent runs this step outside the skill, and it changes no module. It changes data only where you allowed it.

</div>

The agent does the following:

* Reads `migration/plan.md` and the run reports to see what the group converted, where each app is published, and what each run already tested.
* Derives the journeys that pass through more than one module, for each role, and lists them in `migration/parity-report.md`.
* Signs in through each app's real login screen, with the test accounts from the environment variables.
* Runs each journey in both versions at 1920×1080 and 1366×768, and compares the UI, behavior, data, access control, and errors.
* Names the module that owns each difference and writes the follow-up request to fix it.

The agent doesn't fix the differences in this step. To fix a difference, paste its follow-up request in a fresh session, the same way as in [Start the conversion](#start).

### Review and sign off {#review}

**Actor**: You

The agent records its work in the `migration` folder. The `plan.md`, `log.md`, and `HANDOFF.md` files record the order, the progress, and the open items. Follow these steps to review the conversion:

1. Read `summary.md`.

    The file has the counts from the model, the handoffs, and the known limitations.

1. Read `security-review.md`, starting with the behavior removed for security.

    Accept or reject each item.

1. Read `screens.md`.

    The file lists what changed on each screen, what the agent verified, and what still needs you.

1. Read `decisions.md`.

    The file lists every judgment call and deviation from the original behavior.

1. Read `parity-report.md`.

    The file lists the runtime comparison results for each module and for the whole app.

1. Test the critical journeys yourself, at the window size your users use, before the app moves beyond development.

The conversion is complete when the following are true:

* Every module is published with no TrueChange errors and confirmed live.
* Every warning that the conversion introduced is fixed or explained in `decisions.md`, and `summary.md` counts the inherited warnings.
* Every screen is marked **Verified**, or **Needs you** with a clear instruction.
* Every security item is resolved or flagged, and you accepted each behavior removed for security.
* The runtime checks pass at both window sizes, or each difference is listed.

## Roll out the Reactive app {#rollout}

**Actor**: You

You can run the Traditional and Reactive versions side by side, workflow by workflow, until the last workflow moves. Keep the Traditional app as the fallback until sign-off. Use the following practices:

* **Release by workflow**: Move users to a workflow only after you sign off the modules it uses.
* **Route with feature toggles**: Route per workflow, site, or user group, so that you can switch back without a deployment.
* **Pass context explicitly**: The apps don't share screen or client state. Links carry the identifiers that the next screen needs, and each app checks access again. Confirm that users stay signed in when they move between the two apps.
* **Keep one owner for logic**: Both versions use the same core services, so business logic isn't duplicated.
* **Retire unused modules**: Remove a Traditional module, or the UI of a module with mixed use, when it has no consumers left. For further details, refer to the conversion process [Next steps](traditional-to-reactive.md#next-steps).

Before go-live, check the following:

* Actions that return or change sensitive data check roles on the server, including restricted records.
* No security decision depends on anything the browser can change.
* Actions return only the data that the screen uses.
* Every screen without a role requirement is meant to be public.
* No action signs in with a fixed user name and password.
* You accepted each behavior removed for security.
* No environment that the agent used holds real personal data.
* The test accounts for the runtime checks are removed or disabled.

## Troubleshoot a conversion {#troubleshooting}

The following table lists situations that can stop a run and the action that resolves each one.

| Situation | Action |
| --- | --- |
| The session approval timed out. | Reply `try again` in the agent session, and approve the dialog immediately. |
| Merges open **Compare and Merge**, or publishing is blocked. | Set **Write permissions** to **Allow automatically merge and publish** in the **MCP Server** window. |
| Service Studio is busy. | Close any open dialog or let the operation finish, and then ask the agent to retry. |
| "See the log for details" appears after a merge. | Paste the text of the Service Studio error dialog in the agent session. The reason appears only there. |
| A change times out. | Ask the agent for smaller batches. Each Model API call has a 300-second limit. |
| A large module exhausts the agent's context. | Work screen by screen, or start a fresh session for the module. |
| A Traditional element isn't supported by the Model API. | The agent records the manual steps in `screens.md`. |
| A published change isn't live. | Ask the agent to run the deployment check again. If the check fails, publish from Service Studio. |
| A consumer can't reference a producer's block. | Check that the block is public and that the producer is published. Otherwise, refer to `HANDOFF.md`. |

## Related resources {#related}

* [Conversion mapping](conversion-mapping.md)

* [OutSystems MCP capabilities](../../agentic-development/capabilities.md)
