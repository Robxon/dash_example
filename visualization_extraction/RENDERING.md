# Implementation guide for the conversion agent

## 1. Scope and working rules

The owner already has a calculation function and the former multi-output Dash callback. A producer calls the function and writes its JSON-compatible result to one `dcc.Store`. The producer may be missing from the supplied material. Your job is to restore the original presentation in a **new Python file**. Assume nothing about how the function was produced or how its JSON is organized.

Start read-only. Work from the supplied settings. Do not write files, install dependencies, import side-effecting code or execute live services while planning. Do not delegate unless the owner explicitly authorizes model and effort pairs, total and concurrent launches, spending constraints and approval policy. Default to the current session alone. Never launch the separate review yourself.

After approval, write only inside the agreed destination. Use a fresh directory, or stop before overwriting existing work. Keep temporary apps, logs, fixtures and caches there. Leave the old callback, engine, publisher, helper modules, layout and templates unchanged. Do not deploy, commit or push.

### Required runtime contract

- One generated module, normally `output/render_callbacks.py`. Each approved **component ID and property pair** has a named, independently callable rendering function. Every registered callback receives exactly one `Input(result_store_id, "data")`, no `State` and no other inputs.
- A table's `data`, `columns` and `style_data_conditional` are three targets. A graph's `figure` is one. Preserve list-valued properties as a single value. Never wrap a scalar in a one-element tuple to mimic the legacy multi-output return.
- No reader writes the source store, invokes the producer or engine, calls the original callback, registers another writer, calls sibling callbacks, or reads application inputs through globals, session state, files, network calls or Dash context. No hidden writes with `set_props`, synthetic triggers or fallback business formulas.
- Pure local rendering helpers, original deterministic presentation helpers and verified static constants are allowed. Keep one shared definition for genuinely common formatting. Never depend on shared mutable state, task ordering or cross-user caches.

### Choose exactly one registration strategy

- **separate** (default) registers one single-output callback per property. Each returns its property directly. For N targets plan N uploads of the snapshot per published update. Measure the risk of independent failures or a momentary mix of different results.
- **grouped** registers a single callback with all N original targets, excluding the producer-owned store. Freeze the ordered target list before implementation. Validate the snapshot once, call the independent rendering functions and return one ordered tuple with exactly N slots. Preserve single list-valued properties. Use a per-slot `no_update` for retention, including all unaffected slots on error. Keep scalar registration when there is only one target. Never return the old tuple's store slot. Never hide a rendering exception as a validation message.
- **auto** compares both choices for the actual target count, snapshot size, downstream graph, simultaneity requirements, recovery cost and latency budget. Favor grouped for synchronized table data and columns, related KPIs and plots, or expensive repeated uploads. Confirm the choice in the plan. Do not register both strategies together or claim atomic browser behavior from one response.

## 2. Establish two independent sources of evidence

### A. Original behavior

Identify the exact registration and qualified function. Trace IDs, properties, grouping, tuple or dictionary paths and **every return**, including exceptions and early exits. Check callback factories, decorators, helper return values, mutations, clientside behavior, loading flags, partial updates, `running`, `PreventUpdate`, `no_update` and implicit side effects. Trace dynamic IDs and callbacks that read or write each target. Do not infer the contract from variable names or the final return alone.

For each branch record the original input and state values, the event including property and order, previous visible values, exact helper inputs, returned objects, and which properties changed, cleared or stayed untouched. Capture formulas and values inside figure construction, hover content, conditional formatting, labels and error paths. A static title, hardcoded palette or locale setting still needs a source.

### B. Available store data

Trace the engine's public signature, return paths and serializer, then the actual producer's transformation, exception handling and write policy. Document the component ID, lifetime, defaults, initial-call policy, layout presence, other writers and feedback. Establish which event, if any, reaches readers for each original branch.

Inspect real snapshots after JSON serialization. Identify schema versions, outer keys, column order, stable row identities, display names, metadata, units, precision, nulls, missing fields, run totals, selection and prior-state information. Do not assume column-first data or transpose blindly. If a column name such as `W10` maps to a table ID such as `w10`, record both. Preserve semantic order even when JSON keys arrive in a different order. Do not sort chronologically named columns lexically.

Use the actual wire representation. A dictionary already delivered by Dash needs no extra decoding. If the real producer emits text, verify the boundary and decode only as documented. Never unpickle or evaluate browser data. With no producer, propose a store ID and contract, state every assumption and request approval. Demonstrate readers with a captured result or isolated engine run. Do not add a production writer.

### C. Interpret the producer's actual format

Follow [STORE_CONTRACT.md](STORE_CONTRACT.md). Choose an explicit decoder from producer evidence. Keep flat records unchanged. For events-v1 validate the wrapper, application fields, metadata and version before rendering. Use metadata for ordering, labels and selection where required. On success render current results and clear the alert as the original did. On live rejection update only the alert or other original error targets. Preserve all unaffected properties. Test first rejection with no previous data and an error restored on a cold page independently. Do not assume retained data is already visible. Treat unsupported versions and malformed events according to the agreed policy.

If publication itself is missing, keep the branch blocked. A revision ID can correlate requests. It cannot provide missing inputs, synchronize a split display or impose response order. Preserve existing producer semantics. Neither the optional example code nor this guide authorizes a publisher change.

## 3. Decide whether each property is recoverable

Create one row per original property and per behaviorally distinct branch. Account for all targets, including excluded ones. Use the same inventory during planning and in `output_mapping.md`.

| Original ID.property and return path | Branch and old action | Exact store paths or static source | Transform and helper call | New function and action | Status and test ID |
| --- | --- | --- | --- | --- | --- |
| <ID.property, position or key, lines> | <event, write/clear/retain> | <keys, order, example> | <old expression and formatting> | <name, lines, result> | <classification, evidence> |

Classify every row. Count distinct targets separately from branches.

| Status | Meaning |
| --- | --- |
| Supported | The store event and payload plus established constants and helpers suffice. |
| Conditional | The mapping is known but a helper, environment, layout or evidence is missing. Preserve its actual interface and name the verification gap. |
| Blocked | The result or required event cannot be obtained under the one-store contract. State the smallest missing fact or decision. |
| Producer-owned | The same source store is already written by the calculation callback. Do not register a reader that writes back to it. Verify any consumers of its former shape. |
| Excluded by owner | Record the exact approval and consequences. Do not count this as verified compatibility. |

**Check for information loss.** Find two original scenarios that expose the same available snapshot but demand different new values or actions for a given property. With the same prior UI and observable store event, one deterministic reader cannot distinguish them. Also check for a required visible update with no store event. Capture the smallest examples or explain the source evidence.

- If original validation returned a new error while the producer returned `no_update`, a store reader cannot display that error. A later successful clear is a separate branch.
- If the original used a selected series, previous result, edit timestamp, trigger or user preference, show where the required fact survives. Inside a reader, `ctx` describes the store event. It cannot recover which original control changed.
- If the producer pre-rounded a value, a chart needing the original precision may be impossible. Do not reconstruct precise values from labels or make up stable IDs.
- Old auxiliary stores, editable controls, downloads, redirects, notifications and nonvisual side effects require explicit inventory and ownership decisions. Check for cycles and repeated effects. No implicit exclusions or duplicate writes.

Give the owner options such as publishing a missing field or event upstream, retaining a separately owned interaction, or narrowing scope. Those are proposals only. Never change the publisher, use additional Inputs or State, or silently approximate. With approval, finish independent targets and keep blocked branches explicit. Do not install a dummy callback that always skips as a substitute for missing behavior.

## 4. Present the plan and wait

Show proposed file paths, exact Store ID and shape, signature and registration convention, property inventory, branch mapping, dependency list, unresolved decisions, graph risks and test matrix. Give a side-by-side example from the actual app. State which checks need the original runtime or a browser. Include the approved session budget. Wait for authorization before writing files.

## 5. Generate the readers

Match the project's registration pattern. Use either named `@callback` functions with one registration import, or a `register_render_callbacks(app)` function with `@app.callback` called exactly once. Avoid importing the old module for convenience if doing so would register the legacy callback. Reuse safe helper imports at their genuine package paths. If a helper is defined in a registration module, document the issue and propose the smallest safe way to preserve its code.

Illustration for separate mode with a flat store and retained startup. See [the runnable module](example/render_callbacks.py) for grouped registration, alert handling and versioned decoding. Adapt the IDs, field and no-data policy from evidence.

```python
from dash import Input, Output, no_update


def register_render_callbacks(app):
    @app.callback(Output("total", "children"), Input("results-store", "data"))
    def render_total(snapshot):
        if snapshot is None:
            return no_update
        return f'{snapshot["April"]["total_orders"]:,}'
```

- **Keep presentation logic recognizable.** Retain names, order, branches, formatting and helper calls where practical. Construct only the records needed for that property. Reuse the original chart builder with the same argument shapes, keywords, order, filtering and defaults. If it is unavailable, preserve the import and call, identify the production dependency and limit claims accordingly. Keep doubles in tests.
- **No new business logic.** Read calculated quantities from the snapshot. Reshaping, assembling chart traces, formatting numbers and replicating proven display-only expressions are appropriate. If a required total or domain calculation is missing, flag it. Do not reimplement the engine. Document borderline transformations for owner review.
- **Tables.** Reconstruct row and column order, keys versus labels, stable IDs, subtotals, dynamic headers, types, units, format objects, editability, filtering, selections and style rules exactly where controlled by the original. Preserve missing keys versus explicit nulls. Do not depend on the columns callback having finished.
- **Figures and components.** Preserve trace order, axis assignments, arrays, names, categories, stacking, colors, annotations, custom data, hover templates, frames, ranges, layout defaults, templates and revision fields. Preserve child component types and nested props, icons, classes, text, punctuation, whitespace, precision, locale and negative signs.
- **Actions.** Distinguish no event, retained value, explicit null, empty collection, empty string and real zero. Handle startup, empty and stale snapshots per property. Do not use blanket truthiness or a broad exception handler. Reproduce patch operations and prior-state effects only when available under the contract. Do not pretend identical returned values imply equivalent skipped writes.
- **Independence.** Build fresh records if a helper mutates its arguments. Avoid modifying the received snapshot. Ensure functions work in any execution order and interleaved user sessions. Keep imports side-effect free except the agreed callback registration.
- **Dynamic outputs.** Verify pattern matches, grouping and cardinality against the actual layout and Dash version. If the proposed fixed store cannot support the original pattern, report it. Do not smuggle in a second dependency or bypass duplicate-output protection.

## 6. Verify before handoff

Inspect code for side effects before execution. Use isolated temporary app instances or separate interpreters so the original and new registrations and similarly named modules cannot collide. Identify the actual interpreter and module origins. Record blockers precisely. Use the same sanitized inputs and event history, with independent state per path.

1. Run the original and capture each raw property and action by ID, property and branch. Use matching producer results or trusted paired fixtures. Never compute the expected UI from the new readers. Check worker registration and count distinct target pairs.
2. Run the new readers against the actual serialized store payload. Compare every mapped property and effective visible state. Check nested types and values, array order, missing keys, formatting and helper arguments. Record any transformation needed for Dash serialization. Explicitly check both raw values and what Dash sends.
3. Exercise startup, unchanged repeats, edits, scope changes, invalid input, retained state, recovery, empty data, zeros, duplicate labels, simultaneous events and representative boundaries where applicable. Include normal, reordered and malformed snapshots. Record uncovered paths. Confirm no mutation or repeated calculation.
4. With the real app available, inspect the registered callback graph and run server dispatch. Run browser checks for actual event delivery, changing table shape, persisted state, user interaction, races, partial failures and downstream feedback. One store write can start many requests and deliver mixed intermediate states. Test fast consecutive updates and account for payload size. Server tests alone do not prove browser behavior.
5. Introduce a targeted fault in each property function, one at a time in disposable copies. Check that the corresponding assertion fails and that the unchanged version passes again. Test a wrong binding, a swapped grouped slot where applicable and a changed retention action. Keep these negative controls separate from candidate failures.

### Evidence per property

Preserve the relative folder layout expected by any supplied tests in a disposable copy. Report collection errors separately and retest after restoring the original layout. Before using an example as a test fixture, reproduce it with the supplied producer or verify a trusted paired transcript. A synthetic schema illustration cannot establish UI compatibility. Keep startup and rejected events in the same denominator as successful calculations, and report them separately too.

Deliver a case-by-property matrix with the event ID, producer write or skip, expected and actual property action, effective-value match and a reference to any discrepancy. Cover every target individually, including static column descriptors and alerts. Distinguish direct function execution, explicit server dispatch and actual observed browser delivery. Compare helper effects per target. Document pure calls discarded after a late failure and investigate any dependency on cross-callback ordering.

Measure actual callback requests, total request-body bytes and time from an event to the last correct display for the original and the proposed app. Show initial, repeat, invalid, repair and large scenarios. Keep responses and asset downloads separate. Record the network and sample size. For separate mode delay and drop one reader. For grouped mode delay and drop the whole response. Compare intermediate and settled versions, stale data and retry behavior. Failure injections must stay local and isolated. If testing is blocked, report the gap. A payload-size estimate does not count as a measurement.

## 7. Deliver under the approved destination

| Artifact | Required content |
| --- | --- |
| `render_callbacks.py` | One new module containing all supported readers and any pure shared rendering helpers |
| `output_mapping.md` | Complete property and branch inventory, source and destination line references, evidence, status, helper contracts and omissions |
| `integration.md` | Exact imports, registration and replacement instructions, producer and layout prerequisites, dependency versions, ownership, downstream risks and rollback |
| `tests/` | Reproducible checks and sanitized fixtures or fixture builders. Include the working directory and exact commands. |
| `verification_report.md` | Expected and observed results by case, counts of properties and branches, failures, negative controls, skipped checks and all uncertainties |
| `property_cases.csv` | One row per case and target including skipped events. Use the same columns as the independent [review](REVIEW.md). Include the registered callback and output position for grouped mode. |

List every unresolved question directly in chat, including small ones. Give each an ID, location, possible effect and concrete check. Distinguish implementation defects, missing store information, unverified dependencies and inherited problems. Provide a separate neutral handoff with paths, source hashes, test commands, runtime and approved scope for a new [independent review](REVIEW.md). Do not launch that session.
