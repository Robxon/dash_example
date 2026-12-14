# Conversion session

Put the original callback and the calculation function in the folders described in [README.md](README.md). Work in a private local checkout. Copy the first block into your agent. Change the settings in your message. Leave unknowns as `auto`. No changes to the tracked templates are needed.

## Which settings should I fill in?

| Setting | What to enter |
| --- | --- |
| Original file and callback | Path to the old module and the function name, qualified method, or distinctive output ID. Use `auto` for the callback if unique. |
| Engine file and callable | Path and name of the extracted function. If a folder contains multiple versions, identify the production one. |
| Producer and store | Path and callback name of the current store writer if available. Use `none` if absent. Enter the exact Store component ID if known, without the `.data` suffix. For structured IDs give the actual object. |
| Layout, helpers, evidence and environment | Paths to the actual pages, chart builders, formatters, fixtures, known input/output pairs, Python executable or environment. Provide launch and test commands if you have them. Do not paste credentials. |
| Targets | Default to every original presentation property. To limit scope, list exact `component_id.property` targets and explain omissions. Identify any old auxiliary stores or control outputs that must remain. |
| Startup and exceptions | Describe the expected initial display, retained or cleared values, errors, filters and resets if you know them. Describe any required atomic updates or latency limits. |
| Architecture and format | Use `separate` for one callback per property, `grouped` for a single multi-output callback, or `auto` for a proposal. Format follows the producer. See [STORE_CONTRACT.md](STORE_CONTRACT.md). |
| Destination and registration | Keep the defaults or set a fresh directory, module name and the app's preferred registration convention. Paths are relative to the repo root unless absolute. |
| Session budget | Default is one session. If you want extra agents, state approved model and reasoning-effort pairs, total and simultaneous limits, spending ceiling and whether each launch needs approval. The independent reviewer is a separate chat you start yourself. |

## First message — plan

```text
DASH STORE RENDERERS
Original file             = input/original/callbacks.py
Original callback         = auto
Engine file               = input/extracted/engine.py
Engine callable           = auto
Producer file / callback  = auto (look in input/extracted/ only)
Result store ID           = auto (propose results-store if absent)
Store schema / example    = auto
Store format              = auto (flat, events-v1 or existing custom)
Rendering architecture    = separate (or grouped or auto)
Traffic / timing budget   = auto (report requests, bytes and latency)
App entry point / layout  = auto
Chart and table helpers   = auto
Trusted evidence          = input/evidence/
Python environment        = auto
Existing test command     = auto
Target properties         = all original presentation properties
Startup / failure rules   = preserve original behavior
Registration style        = match the application
Output directory          = output/
New module                = render_callbacks.py
Constraints or exceptions = none
Session budget            = current session only, no delegation

Read RENDERING.md here. Start with a read-only plan for one original Dash
callback. Resolve settings from the supplied files. Use the original as
the presentation reference and the existing calculation result as the
only runtime data source. Do not perform another calculation extraction.
Ignore the demonstration under example/ unless I explicitly select it.

Read STORE_CONTRACT.md. Plan one module with a named function per target.
In separate mode register a callback per property. In grouped mode register
one callback returning all properties in fixed order. With auto, compare
the costs and recommend one. Every registration has only the same store
data Input and zero States. Keep original IDs and properties. Preserve UI
logic and helper calls. Never call the engine or original callback from
a renderer. Leave all source files, producer, JSON and layout unchanged.

Account for every output and return branch. Show exact store paths,
ordering, formatting, helpers, trigger dependencies, retention and any
unavailable information. Identify duplicate writers, cycles, startup and
timing risks. Distinguish a missing helper from missing data or events.
Give the smallest proposed resolution for each gap. If no producer was
supplied, plan standalone rendering checks and describe the hookup.
For events-v1 check success, errors, retained results, metadata, optional
revision and cold startup. Flag missing event information. Never change
the producer during this task.

Show the proposed files, registration, property map, executable comparison
plan, session budget and all uncertainties. Ask focused questions where
needed. Wait for my approval before making changes.
```

If the agent needs more information, give it only approved project files or specific decisions. A missing event cannot be repaired by assigning a default. If you accept a limited conversion, list its exact boundaries. You can ask the agent to revise the plan before approval.

## Second message — implement the approved scope

Send this in the same chat after reviewing the plan. Replace the first line if you approved exceptions. Leave it unchanged for full scope.

```text
Approved exceptions and exclusions = none
I approve the agreed plan. Implement the supported targets in the agreed
output directory. Do not silently drop a target, invent data, overwrite
an earlier run or change upstream code. If a new blocker appears, report
it and finish safe independent work. Ask before changing the contract.

Deliver the new callback module, output_mapping.md, integration.md,
reproducible tests, sanitized fixtures as appropriate and
verification_report.md. Run the tests. Compare actual properties and
effective UI state with the unchanged original, including event sequences,
formatting and exact figure content. Separate real app runs, isolated
fixtures, simulations and unverified checks. Include commands and counts.

Report each target separately, including rejected runs with no store
event. Save a per-case property matrix. Test one actual producer snapshot
against the original UI. Report any missing event or timing dependency
even if all reader unit tests pass.

Deliver property_cases.csv. Prove the tests catch one deliberate regression
for every property and incorrect output order or binding. Measure requests,
request-body bytes and latency. Test a delayed response, rapid updates,
a dropped response and recovery. State which browser checks actually ran.

Tell me every unresolved doubt in chat, however small, with its location,
impact and exact manual check. Separately give me a neutral handoff with
paths, hashes, runtime, commands and approved decisions for REVIEW.md.
I will open the fresh review session myself. Do not launch it, modify my
live app, publish, commit or push anything.
```

## After generation

Check that the new file and reports exist under the agreed directory. Start a new conversation using [REVIEW.md](REVIEW.md). Give the reviewer the same authorized files, the approved decisions, and any extra real fixtures that can test unexamined branches. Keep the two sets of tests separate.
