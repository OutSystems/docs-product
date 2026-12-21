---
guid: 6ca93252-b788-415d-8a29-8ccaccb700bf
locale: en-us
summary: Prompts to copy into your MCP host to convert, plan, steer, and validate the conversion of Traditional Web modules to Reactive with the Traditional to Reactive skills.
figma:
coverage-type:
  - apply
content-type:
  - reference
topic:
  - convert-to-reactive
app_type: traditional web apps
platform-version: o11
audience:
  - Developer
  - Tech lead
tags:
  - Agentic
  - AI
  - Templates
  - Testing
  - Traditional Web
outsystems-tools:
  - service studio
helpids:
isautopublish: true
---

# Prompts to convert Traditional Web modules to Reactive

These prompts drive the Traditional to Reactive skills in your MCP host. You ask in plain words and name the module, and the agent loads the skill from its description. The skill converts one module per run. Planning a group of apps and validating journeys across apps run outside the skill, with their own prompts.

Before you run a prompt, prepare the environment as described in [Prepare the environment](convert-with-ai-agent.md#prepare).

## Convert one module {#convert-one}

Use this prompt to convert a module end to end. The agent opens the module through the MCP, so nothing needs to be open in Service Studio first. The skill converts, fixes, audits, merges, publishes, and tests the module, and asks once for anything it's missing.

```
Open the Traditional module MODULE_NAME, convert it to Reactive and finish it end to end: fix, publish and test it, converting its producers first.
```

Replace `MODULE_NAME` with the name of the Traditional module.

If you already converted the module with Convert to Reactive in Service Studio, use this prompt instead:

```
Open MODULE_NAME and the Reactive module converted from it, then finish the Traditional to Reactive conversion and test it.
```

## Plan the migration of a group of apps {#plan}

Use this prompt before you convert a group of apps. It runs outside the skill and changes nothing. The agent reads the apps through the MCP and writes the conversion order and the prompt for each module. The plan groups the modules into waves, and a wave is a group of modules that you convert together.

```
Plan the migration of these Traditional Web apps to Reactive: FIRST_APP, SECOND_APP, THIRD_APP. This is planning only: don't start the Traditional to Reactive loop, and don't convert, change, merge or publish anything.

Read
- Use the Service Studio MCP server to find each app's modules and read their references. Open a module only to read it, and close the modules you opened.
- For each module, note its producers, whether a Reactive module converted from it already exists, the Forge or platform components that need a Reactive version, and the connectors I'll need to configure.

Plan
- Order the modules so every producer comes before its consumers. Break a cycle at the module that takes least from the others. Leave modules with no screens or blocks as they are.
- Group the order into waves: shared producers first, then one app per wave, smaller apps first.

Write migration/plan.md
- The order, with the reason for each position, and what I must install or configure before each wave.
- For each module, the request to run it: Open the Traditional module MODULE_NAME, convert it to Reactive and finish it end to end: fix, publish and test it.
```

Replace the following:

* `FIRST_APP`, `SECOND_APP`, `THIRD_APP`: The names of the Traditional Web apps to plan. Add or remove names as needed.

Leave `MODULE_NAME` as it is. The agent replaces it with each module name in `migration/plan.md`.

## Run the plan module by module {#run-plan}

Use this prompt to convert the next module in the plan. Run one module per session, and start each run in a fresh session. Most of the time, this prompt is all you need.

```
Take the next module in migration/plan.md: open it, convert it to Reactive and finish it end to end: fix, publish and test it, converting its producers first.
```

The agent signs in with the test account that you set in the environment variables. If it needs something only you can give, such as the references of a producer, it asks in chat and keeps working.

## Steer a run {#steer}

During a run, you can steer the agent in your own words. The following prompts come from real runs:

* **Give feedback**: `The popup is still not right, and some screens have spacing and alignment issues.`
* **Wrap up**: `This is good enough. You can close it.`
* **Resume after a stop**: `Continue the Traditional to Reactive loop where it stopped.`
* **Check the status**: `Which modules are done, which stopped and why, and which is next? Don't change anything.`

## Validate journeys across apps {#validate-prompt}

Use this prompt after you convert a group of modules. It runs outside the skill. Each skill run already tests its own module, and this prompt covers the journeys that cross modules or apps. The prompt validates one wave, which is a group of modules that the plan converts together.

```
Validate the journeys that cross modules or apps in this wave, comparing the published Reactive apps with the Traditional ones. Don't start the Traditional to Reactive loop and don't change any module.
- Read migration/plan.md and the run reports to see what this wave converted, where each app is published and what each run already tested.
- Derive the journeys that pass through more than one of these modules, per role, and list them in migration/parity-report.md.
- Sign in through each app's real login screen with the T2R_TEST_USER_ROLE accounts in the environment. Never write credentials to files, logs or summaries.
- Run each journey in both versions at 1920×1080 and 1366×768: UI, behavior, data, access control (including screens a role must not open) and errors.
- Only create, change or delete data if I've said that's allowed in this environment. Otherwise record those checks as not verified.
- Don't fix anything yourself. For each difference, name the module that owns it and write the follow-up request: Open MODULE_NAME, fix DIFFERENCE, then publish and test it again.
```

This prompt signs in with one test account for each role. In `T2R_TEST_USER_ROLE`, `ROLE` stands for the name of a role, and you set one variable for each role. The agent replaces `MODULE_NAME` and `DIFFERENCE` in each follow-up request it writes.

To fix a difference, run its follow-up request in a fresh session.

## Next steps {#next-steps}

For the process these prompts belong to, refer to [Convert Traditional Web modules to Reactive with an AI agent](convert-with-ai-agent.md).
