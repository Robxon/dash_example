# Extract a reusable calculation engine from a legacy Dash callback · v3.4

Use this brief for one application and one calculation callback at a time. If several applications are in scope, give each its own discovery notes, baseline, result mapping and acceptance decision. Start in **planning mode**. The first deliverable is an evidence-based conversion plan.

**Acceptance rule.** During planning, specify the executable checks in sections 5 and 7. During implementation, supply each applicable check and its result. Mark blocked checks as unverified. A test of selected totals cannot establish full parity. Report numerical agreement, wire-format compatibility, stateful behavior and real Dash integration separately.

**New in v3.4.** Structural similarity is an acceptance criterion. Preserve spaghetti code and keep the original calculation visible in one function. Follow section 6 for the two-file default and the side-by-side comparison. Choose the engine schema and store format separately under [STORE_CONTRACT.md](STORE_CONTRACT.md).

## 1. First message to the owner

Ask about the session budget before launching any additional agent, model, reviewer or parallel session. This brief applies to the current session and any authorized continuation. It does not itself authorize delegation.

> **Which session budget should I use for this application?**
>
> - **Current session only** — no additional sessions.
> - **Additional sessions allowed** — please specify the allowed model and reasoning-effort pairs, maximum total number of additional sessions, maximum running at once, and any time, token or spending limit. Should I ask again before each launch?
>
> **Which application and callback should I inspect?** Please point me to the project or repository, branch or version if relevant, and callback file, function name or a distinctive component ID. If you have an example scenario with trusted results, please point me to it too.

Use any information the owner already supplied. If the environment can list available models and effort levels, offer the real choices. Never invent availability, pricing or the ability to enforce a cap. Approval of one model/effort pair does not approve other combinations. A limit is a ceiling, not a target. If approval is missing or unclear, continue alone with permitted planning work. Do not start a helper to discover which helpers are allowed.

Count launches, retries and continuations against the agreed limits. No nested delegation. If a requested limit cannot be monitored, disclose that before launching additional work and stay in the current session until resolved. If no session-launch capability exists, produce a plan executable by a single agent. Carry forward only documented permissions within their original scope. Ask again if the scope or allowance is unclear.

## 2. Situation and target

Assume a working Plotly Dash application with a large calculation callback, often in `callbacks.py`. Its inputs may include serialized custom Python objects in `dcc.Store`, editable DataTable records, dropdowns, checklists, buttons, previous results and hidden state. It may read and rewrite cells in several passes, mix calls to other modules with inline calculations, and use one table's results to compute another. Some numbers may exist only inside chart traces, annotations, formatted text or a final return expression.

The owner wants to keep the current controls and use the same calculation code from Dash and ordinary Python. Deliver, once implementation is authorized:

1. A reusable function with explicit arguments, callable without starting Dash, creating a layout, or importing the callback module.
2. A thin replacement callback with **the same Inputs and States** and exactly **one Output**, the approved `dcc.Store.data`.
3. One complete JSON-compatible result dictionary. Its outer keys are the original calculation column names. Each inner dictionary maps parameter names to calculated values.
4. An auditable comparison with the original implementation, including executable tests and a record of what was actually verified.
5. For context-dependent callbacks, a `trigger_mapping.md` in the agreed output directory with exact Python arguments, branch behavior and test evidence.
6. A `store_mapping.md` covering wire format, publication behavior, display dependencies, prior-state handling and paired reference fixtures.

The engine returns data in memory. Keep file I/O, CSV export, new visualizations, output table components, CSS, HTML and presentation callbacks outside this task. Retain the editable input components and any internal records needed for the calculations. Return the approved flat or versioned store object directly to Dash without JSON text encoding.

**Fidelity and reviewability come first.** Preserve existing behavior, including surprising behavior, until the owner explicitly approves a change. Document suspected bugs separately. Do not combine extraction with optimization, vectorization, renaming campaigns, framework upgrades or business-rule fixes.

## 3. Application worksheet

Fill from the repository and owner-provided evidence. Ask only for unresolved facts that affect correctness or scope. Treat angle brackets as placeholders. Never guess a project path, object class or fixture.

| Item | Record for this application |
| --- | --- |
| Source | <project root>, <branch/commit or snapshot>, <local changes to preserve> |
| Registration | <entry point>, <callback module and function>, <layout or page>, <registration mechanism> |
| Trigger behavior | <context reads and aliases>, <initial behavior>, <component IDs and properties>, <simultaneous events>, <required Python arguments> |
| Runtime | <Python and dependency versions>, <environment>, <existing run/test commands> |
| Existing data | <store IDs>, <object class and serializer>, <sample inputs>, <authorized test data> |
| Scope | <target callback>, <related writers/readers>, <other callbacks to leave alone> |
| Destination | <engine module and function>, <replacement callback>, <result store ID and storage type> |
| Store protocol | <flat, events-v1 or existing custom>, <revision policy>, <previous versions>, <metadata, validation events and consumers> |
| Output meaning | <column identifier policy>, <parameter naming>, <run-wide values>, <missing and retained values> |
| Baseline | <trusted revision>, <representative cases>, <expected outputs>, <known anomalies> |
| Validation | <required scenarios>, <definition of equality>, <integration environment>, <owner acceptance criteria> |
| Session limits | <allowed model/effort pairs>, <total/concurrent limits>, <remaining allowance>, <approval scope> |

During planning, inspect the project read-only. Do not edit the app, switch branches, install dependencies, invoke calculations with external side effects or launch unapproved sessions. If planning mode forbids execution, propose exact commands for later. End planning with the plan and open decisions. Continue to implementation only when the owner authorizes it and the active mode permits edits.

### Runtime check at the start of implementation

Before saying Python is unavailable, inspect the documented project environment, local virtual environment and installed interpreter paths. On Windows, an inaccessible WindowsApps launcher can coexist with a working interpreter. Use read-only discovery in permitted installation directories. For example, try the project virtual environment, then inspect these locations in PowerShell.

```powershell
Get-Command python, py, pip -All -ErrorAction SilentlyContinue
Get-ChildItem -Path '.\.venv\Scripts\python.exe', "$HOME\AppData\Local\Python\pythoncore-*\python.exe", "$HOME\AppData\Local\Programs\Python\Python*\python.exe" -ErrorAction SilentlyContinue
```

Invoke a verified compatible interpreter by absolute path with the PowerShell call operator. Record its version, working directory and test invocation. A missing Dash installation blocks live integration tests, but may still allow syntax checks, standalone imports and offline differential tests. Do not relax permissions, install unapproved dependencies or pretend a mock was a real service.

## 4. Discover the real calculation boundary

### A. Inventory the callback contract

Find the actual registration, including factories, decorators, wrappers, grouped arguments, pattern-matching IDs and clientside dependencies. Record each dependency in its original order.

| Kind and position | Component ID and property | Python argument | Shape, type and default | Role and branches using it |
| --- | --- | --- | --- | --- |
| <Input or State, index> | <ID.property> | <name> | <records, number, serialized object, etc.> | <math, trigger only, previous state, etc.> |

Record initial-call behavior, `prevent_initial_call`, optional arguments, trigger metadata, background execution, cancellation, progress, running outputs, partial updates and all early returns. Inspect `ctx`, `callback_context`, `set_props`, `PreventUpdate`, `no_update` and `Patch`. A trigger can change the calculation even if its raw argument is never read. Take special care with multiple simultaneous triggers and dynamically matched components.

### B. Trace the calculations in execution order

- Follow the stored object's real deserializer, nested types, methods, caches and mutations. Identify browser-visible versus server-only state. Reuse the supported loader and validate untrusted data. Do not unpickle untrusted browser payloads.
- Follow imports and helpers far enough to identify hidden reads and writes, aliasing, mutable globals, caches, data sources, current time, random values, environment flags and version-sensitive behavior. Record where shared inputs are mutated in place.
- Map row and column identifiers, positional indexes, totals rows, sorting, filtering, hidden columns, dynamically inserted rows, overrides and dependencies across tables. Distinguish current in-memory values from values left over from a previous callback.
- Mark the precise order of passes, rounding, coercion, unit conversion, null handling, fallbacks and iterative stopping conditions. Trace at least one cell through a later table and into a final output.
- Examine every output and return branch. Recover calculations embedded in plots, traces, custom data, annotations, conditional styling, warnings, KPIs, store updates and formatting. Separate meaningful derived values from presentation settings.

### When external modules are deliberately unavailable

Record each module path, alias, call site, positional and keyword arguments, ordering, conditions, return use, mutations and exceptions. Preserve the production dependency. Do not invent its formulas, add a fallback implementation or install an unrelated package. Preserve the identity of mutable objects passed across calls. Keep provider loading inside the original conditional boundary when that controls behavior.

If allowed, use isolated in-memory test doubles with recorded answers. On each call compare the operation and deeply copied pre-call arguments, apply recorded mutations to the live objects, and then return the recorded value. Reject missing, extra and reordered calls. Confirm all expected calls were consumed. Test a branch that skips some or all calls. Delete a recorded mutation in a test copy and prove the check detects it. Restore all replaced modules and import hooks after every test, including failed tests.

Without a second transcript, a test may use deterministic artificial answers with the same control and mutation rules for both implementations. Derive expected business results from the unmodified legacy run. Keep fabricated provider replies explicitly labelled as synthetic. Never present those results as evidence of the provider's real behavior.

### C. Check whether the app can be rewired safely

Map every reader and writer of the old outputs and proposed store. Check other callbacks, clientside code, downloads, persisted layouts and callbacks that feed values back into this calculation. A table used as both Input and Output may carry state essential to the next run. Removing its writer can change the next call even if the first call matches.

Plan for one active writer to the destination. If the original and new callbacks need comparison, run them in isolated apps or tests. Do not register both against the same output accidentally. If a prior store changes shape, specify how the old and new snapshots are read. Preserve storage lifetime unless agreed otherwise. Check payload size and suitability for browser storage. Never put secrets or private server objects in the result.

If the exact input contract, one-output rule and previous UI feedback loop cannot all coexist, show the specific conflict and propose the smallest choices for the owner. Never silently add a State, drop a trigger, introduce hidden clientside writes or claim the rest of the UI will keep updating.

## 5. Agree on the result contract before moving code

The following is the engine dictionary. In flat mode it is also the store payload. In events-v1 validate the wrapper independently and apply the column rules only to a non-null `results`. The names and values below are illustrative.

```json
{
  "Scenario_A": {
    "installed_capacity": 1000,
    "actual_production": 900,
    "energy_cost": 1250
  },
  "Scenario_B": {
    "installed_capacity": 1200,
    "actual_production": 1080,
    "energy_cost": 1430
  }
}
```

Keep the access pattern `result[column_name][parameter_name]`. Merge parameters from different original tables when they describe the same column entity. Maintain an explicit mapping outside the returned dictionary.

### Lock the output contract before extraction

1. Pick the authoritative table or other source that defines the column axis. Write down its exact key sequence for a real fixture and a rule for generating it for other inputs. If the columns are W1 and W2 and the rows are House and Decaf, the **only** outer keys are W1 and W2. Use inner keys such as `house_made` and `decaf_made`. Do not promote row labels to outer keys or mix rows and columns. No synthetic outer keys such as `Totals` without explicit approval.
2. Specify the exact spelling, scalar types, units, null behavior and location of every parameter. Preserve approved historical keys. For a quantity applying to the entire run, agree on a location inside the permitted columns, such as a designated final period if the axis is chronological. Make that rule explicit, including the zero-column case. With unrelated axes, ask for a decision before merging. Do not invent a default grouping that silently changes the consumer interface.
3. Give the owner a small complete planning example with at least two columns and two row entities when available. Include a run-wide quantity and a prior-state field when relevant. Label illustrative values. Freeze the approved key rules and independently sourced expected values before implementation, preferably in a machine-readable fixture. Document delegated naming decisions and honor any existing consumer contract verbatim. Keep this reference separate from the example generated during verification.
4. Assert the exact outer key set, exact per-column inner key sets and scalar types on the unmodified output, before any normalization. Compare order separately if required. Reject unapproved extra keys, wrong axes, missing fields, nested row groups and double-encoded JSON. A successful comparison after renaming, transposition or flattening counts as numerical evidence only.

| Source and code location | Column ID → output key | Row ID/index or expression → parameter | Unit and type | Null/override/retention rule | Evidence |
| --- | --- | --- | --- | --- | --- |
| <table, plot, scalar or store> | <ID → name> | <source → key> | <unit/type> | <rule> | <fixture/assertion> |

- Confirm whether display names and internal column IDs differ. Resolve duplicate labels, translations, dynamic columns and multi-level headers. Keep original names where unique and stable.
- Use stable IDs to identify records across executions whenever the legacy compatibility check uses those IDs. A label used as a JSON key can change even when the underlying ID stays constant. Keep the ID as a flat parameter and test a label change, reordered JSON keys and a duplicate label. Reconcile which current label is authoritative. If the original itself exposes conflicting labels, surface the ambiguity for the owner.
- Read previous-state fields only on the branches that need them. Match the original comparison scope, including resets, compatible old snapshots, empty stores, stale sessions and incompatible versions. A new diagnostic field must not make an otherwise valid run depend on a missing field in an unrelated old snapshot.
- Reject key collisions before assignment. Propose meaningful prefixes for repeated parameters. Do not overwrite duplicate rows or align unrelated tables by position just because they have equal lengths.
- Resolve global totals, warnings, unrelated axes and values without a natural column with the owner. Document any agreed convention. Do not place totals under an arbitrary column or silently lose unique outputs.
- Preserve raw numerical precision and every business-relevant rounding step. Distinguish zero, false, null, empty string, absent key and unchanged value. Define conversions for Decimal, dates, NumPy/Pandas values, NaN and infinity. Require strict JSON, for example `json.dumps(result, allow_nan=False)`. Avoid blanket `default=str`, filling missing values with zero, or converting all numbers to floats.
- Define whether results represent a complete snapshot or an update. Default to a complete snapshot after each successful calculation. For retained fields, identify an explicit previous-state source. A skipped or invalid run must follow the agreed legacy behavior and must not silently replace good values with fabricated ones.

### Preserve what downstream renderers need

For each UI property and branch trace the exact data, label, order, precision, selected item, retained value and publication needed to reconstruct it. Include UI-only events, errors and state read indirectly by helpers. Record the paths or static source in `store_mapping.md`. Find two events with the same snapshot but different required displays. A skipped publication cannot signal a fresh alert. Report the conflict even when every numerical test passes.

Propose `events-v1` if flat mode loses a needed event or context. Keep the wrapper in the adapter. Validate supported prior formats at the boundary, then supply the engine only its expected prior data. Never copy rejected control values into retained display metadata. Generate a fresh revision per publication only when enabled. Do not wrap genuine skips. Keep the original error text when safe, including its clearing rule. Do not catch new exceptions to disguise calculation defects. Propose a separate decision for an unsupported prior-state source, partial clear or reset.

## 6. Plan the smallest reviewable extraction

**If the original callback contains spaghetti code, preserve the spaghetti code.** The purpose of this task is faithful extraction. Refactoring, optimization and architectural improvements belong to a separate subsequent task, after equivalence has been established.

The owner should be able to open the original callback beside the extracted function and follow the same sequence without chasing new imports. Preserve exact behavior and numerical results. Within those constraints, minimize structural change. When a boundary forces an edit, change only the affected lines and record the reason. Never retain a Dash dependency in the engine for visual similarity.

### Production layout

Use the configured filenames. Default to two generated production files.

| File | Responsibilities |
| --- | --- |
| `engine.py` | Keep one main calculation function. Preserve inline trigger decisions, validation, prior-state handling, working tables and calculations in source order. Prepare the column dictionary there, including values needed for subsequent calls. Keep the public Python return contract unchanged. |
| `callbacks.py` | Preserve registration and signature. Capture the necessary Dash facts faithfully, call the engine once, translate skip/error signals and publish the approved store shape. Keep any necessary wire wrapping small. Never re-evaluate the calculation's branch, cache eligibility or pricing rules here. |

Keep the original external helpers external, including missing providers. Preserve import paths, aliases and call sites. Preserve existing local functions where they occur. Do not split inline code into new functions, classes, nested helpers, validators or modules such as `store.py` for tidiness. Avoid new dependencies for logic already expressed by the source. Keep tests, fixtures, examples, reports and documentation separate from production code.

If a genuinely necessary boundary cannot fit that layout, identify the exact source block, the constraint, the smallest proposed exception and its effect on reviewability in the plan. For example, an approved event envelope may need facts the public flat return cannot carry. Propose a single execution path that exposes those facts without recomputing decisions or changing the public schema. Obtain approval for the specific exception before implementing it. A reference example's file layout alone is insufficient justification.

### Mechanical extraction

1. **Freeze the baseline.** Identify the unmodified source revision, preserve local edits and capture representative legacy runs before any conversion. Keep reference outputs independent of the new code.
2. **Move the body mechanically first.** Keep the original argument names and order as far as practical, helper calls, local variables, comments, loops, table-shaped working records, conditionals, arithmetic and statement order. Preserve code block boundaries so a reviewer can align both files side by side. Avoid reformatting untouched lines.
3. **Isolate environment dependencies.** Pass only required trigger facts, previous state and external data explicitly. Reconstruct custom objects at the same logical point. Preserve aliasing within a run while preventing inputs or other users' state from being mutated across calls. Extract business logic from UI-dependent helpers only where necessary.
4. **Replace presentation at the boundary.** Keep derived numbers even when their only former consumer was a plot. Retain working tables needed by later code. Replace the old output tuple with a small, auditable mapping to the agreed dictionary. Do not create figures, output DataTables or HTML just to read back their values.
5. **Wire the adapter.** Copy the original Input and State declarations verbatim wherever possible, including IDs, properties, grouping, ordering and registration behavior. Keep the existing function signature. Forward calculation arguments and required execution context. Omit a trigger-only argument from the engine only after proving it has no effect on any calculation. Translate framework-specific skip/error behavior in the adapter.
6. **Keep the changes reviewable.** Separate baseline tests, mechanical extraction, result mapping and Dash wiring into distinct diffs or review sections. Provide an old-block → new-block map with file, symbol, line range and reason for each substantive difference. Defer cleanup until parity is established.

Preserve source-level structure even when a shorter equivalent is obvious. Keep explicit loops rather than replacing them with comprehensions or aggregate helpers during extraction. Where an edit is unavoidable, document the dependency it removes. Compare old/new argument handling, including schema validation and type coercion. New restrictions on formerly accepted data require an explicit compatibility decision.

Keep repeated code, nested branches, early returns, exception boundaries, temporary names and intermediate writes, even when they look redundant. Preserve the relative position of a calculation removed from a chart or table expression. Avoid autoformatting the copied body. Translate each terminal branch where it occurs so readers can see which result, rejection or skip replaces each return.

Mark each contiguous block of new extraction logic within the copied body with paired comments. Use a short purpose in the opening marker. Leave unchanged code unmarked. Explain small substitutions such as a context read in the code map instead of surrounding every line with comments.

```python
# === EXTRACTION ADDITION: Project the completed rows into the result ===
result = {column: dict(rows[column]) for column in columns}
# === END EXTRACTION ADDITION ===
```

In the verification report, compare the bodies side by side after accounting for the decorator, signature and indentation shift. Use source order in the map. Include early exits and presentation-only removals. Check the reverse direction for every new calculation, import and helper. Report **structural fidelity** separately from test results.

| Original file and lines | Engine or adapter file and lines | Kept, adapted, omitted or added | Necessity or approved exception | Test or unresolved item |
| --- | --- | --- | --- | --- |
| <source block or absent> | <target block or absent> | <specific change> | <reason> | <case ID or question> |

### Pass trigger information explicitly

Trace every read of `ctx`, `dash.callback_context` and their aliases, including reads inside helpers. Check whether each read affects arithmetic, validation, side effects, branch selection or whether a result is written. If a helper still needs live Dash context, document the dependency and obtain a decision before changing its interface. Never claim that path is standalone while the dependency remains.

Use the smallest representation that preserves the source behavior. If no trigger facts affect the result or execution, keep the engine signature free of unused context arguments. Otherwise use required keyword-only parameters. The adapter reads the live context and forwards ordinary Python data. The registered callback keeps its original signature, Inputs and States. Do not register an extra Input or State for context, pass the live context object into the engine or add trigger metadata to the JSON without approval.

| What the original uses | Engine argument and adapter behavior |
| --- | --- |
| `ctx.triggered_id` with simple IDs | Use `triggered_id` with the exact component ID string. Pass `None` explicitly when that is the original no-trigger value. |
| A pattern-matching ID | Keep the structured ID, including key and value types. Preserve how its fields are accessed. Do not stringify it. |
| `ctx.triggered[0]["prop_id"].split(".")[0]` or a similar legacy expression | Preserve the exact expression, guards and empty-trigger behavior. Pass the derived value as `triggered_id` if sufficient. Prove equivalence before replacing the expression with a newer API. |
| A specific property, such as `ctx.triggered[0]["prop_id"]` | Pass the exact property-qualified string as `triggered_prop_id` when sufficient. Two properties of one component can select different paths. |
| `ctx.triggered_prop_ids` | Pass `triggered_prop_ids` with all property keys and corresponding component IDs. Preserve iteration order and the original priority rules. |
| `ctx.triggered`, event values, grouping or other context | Preserve all facts actually read, including order, values, truthiness and absence. For example, an initially falsy event list can still support indexing. If needed, pass an explicit flag as well as the events. Test the conversion. |

Keep the original branch order and comparisons in the engine. A callback that intentionally reads only the first trigger must keep doing so. Never infer the cause from a nonzero click count, changed values or the order of declared Inputs. Never substitute invented modes or a default button. Distinguish an omitted keyword from explicitly supplying the initial value. Preserve unexpected-event behavior and translate skips to `PreventUpdate` or `no_update` at the Dash boundary as appropriate. Do not turn a skipped write into a JSON null.

### Flat-mode example with a single component ID

For versioned publication, see the [adapter example](example/adapter.py). Its caller supplies the explicit trigger and previous value. Follow the actual application's retention and validation policy.

This illustrative calculation adds a manual adjustment only on a button click. Keep the actual application's logic and IDs when extracting. Here the click count itself does not affect the calculation.

```python
# engine.py
def calculate(orders, adjustment, *, triggered_id):
    total = sum(row["quantity"] for row in orders)
    if triggered_id == "calculate-button":
        total += adjustment
    return {"April": {"orders": total}}
```

```python
# callbacks.py
from dash import Input, Output, State, callback, ctx
from engine import calculate


@callback(
    Output("results-store", "data"),
    Input("orders-table", "data"),
    Input("calculate-button", "n_clicks"),
    State("adjustment", "value"),
)
def calculate_callback(orders, n_clicks, adjustment):
    return calculate(orders, adjustment, triggered_id=ctx.triggered_id)
```

```python
# example.py, run without Dash
from engine import calculate

rows = [{"quantity": 10}]
assert calculate(rows, 3, triggered_id="calculate-button") == {"April": {"orders": 13}}
assert calculate(rows, 3, triggered_id="orders-table") == {"April": {"orders": 10}}
assert calculate(rows, 3, triggered_id=None) == {"April": {"orders": 10}}
```

### Required trigger mapping for context-dependent callbacks

Propose the mapping in the plan. After approval, create `trigger_mapping.md` beside the engine. Include the exact signature, runnable Python calls with sanitized inputs and every reachable trigger path. Include initial execution or its suppression, repeated and unexpected triggers, combinations and precedence where applicable. Explain how scripts supply any required prior state. Reference original and extracted lines, supporting tests and unresolved questions. Adapt this illustrative row.

| Dash event | Python keyword values | Branch and calculation scope | Prior state and helper calls | Store action | Source, candidate and case ID |
| --- | --- | --- | --- | --- | --- |
| `calculate-button.n_clicks` | `triggered_id="calculate-button"` | Sum orders and add adjustment | No prior result or external calls | Write new snapshot | <locations and test ID> |

## 7. Design independent tests for one-to-one behavior

Plan these tests before editing. During implementation, run every applicable layer. Use sanitized fixtures and isolated test services. Keep credentials, private records and live side effects out of tests and handoffs.

### A. Capture the original as the reference

For each case, record a case ID, source revision, runtime versions, all Inputs and States in order, input table records and columns, serialized project, trigger facts, previous visible state and external snapshots. Capture the original raw outputs, meaningful intermediate values where needed, warnings, exceptions and whether each output was retained, cleared or updated. For partial updates, reconstruct the effective result after applying the update to the preceding state.

Use the real legacy callback in its supported environment when possible. A direct function call alone cannot reproduce Dash context, serialization or client behavior. Preserve raw reference data before normalizing it. Build expected values by independently reading the legacy outputs according to the agreed mapping. Never use the new engine or its result builder to generate its own expected answers. Verify a few cells manually against the original app. Do not automatically regenerate failing fixtures.

### B. Build an application-specific scenario matrix

| Test family | Examples to select from the actual application |
| --- | --- |
| Baseline and modes | Default project, known historical project, every calculation mode, each meaningful branch and early return |
| Triggers | Initial load, button, dropdown, table edit, reset, store update, simultaneous changes, unchanged repeat |
| Cell dependencies | Edit one cell and trace other rows, columns, later periods, totals and series. Check unaffected cells too |
| Shape changes | One and many columns, changed horizon, reordered or missing rows, hidden/filtered data, duplicate labels, subtotal rows |
| Boundaries | Zero denominators, negative values if supported, exact thresholds and values on either side, rounding ties, maximums, empty and null fields |
| Stateful paths | Load → calculate → override → change input → recalculate → switch scenario → restore. Compare every step |
| External state | Older object versions, helper side effects, time-dependent inputs, cached versus fresh results, approved failure simulations |
| Invalid runs | Infeasible inputs, malformed records, rejected overrides, expected exceptions, retained results after a successful run |
| Prior snapshots | Each supported format, matching and changed scope, missing or null container, absent field, wrong type, incompatible version |

Use branch analysis to add cases specific to the code. Where valid ranges are known, add reproducible seeded differential tests and interactions between inputs. Save failing inputs and seeds. A large case count does not substitute for checking every mapped parameter and distinct path.

### C. Verify at several levels

**Mandatory replay if a previous result influences any calculation.** Use the actual public entry points. Run the first valid case, round-trip the exact returned store value through strict JSON and feed that entire object back as the next State. Never build a substitute from selected fields, rename its keys in the test, or pass the old application's state to both engines. An adapter may perform a documented conversion in production. Test that adapter as shipped.

```python
# Illustrative harness. Each call accepts a fresh copy of the input controls.
# old_step returns the complete effective legacy UI/store state after updates.
# new_step returns exactly what the replacement writes or the framework skip marker.
old_state = None
new_state = None
for event in [load, edit_one_cell, repeat, invalid, repair, change_scope]:
    old_state = old_step(deepcopy(event), deepcopy(old_state))
    incoming = json.loads(json.dumps(new_state, allow_nan=False))
    update = new_step(deepcopy(event), incoming)
    if update is not NO_UPDATE:
        new_state = json.loads(json.dumps(update, allow_nan=False))
    check_wire_contract(new_state, event)
    # Validate a non-null calculation separately from the publication wrapper.
    check_result_if_present(new_state, event)
    compare_with_legacy(old_state, new_state, event)
```

Choose an edit that makes the comparison nonzero. Assert its exact sign and magnitude, then assert zero on repeat. Verify that invalid input preserves the last valid snapshot when required, that repair compares with that snapshot, and that changing an incompatible scope resets comparison. Test a genuine old-format snapshot separately for migration. Include a negative control that removes or corrupts the prior-state comparison and demonstrate that the test fails. If the app has no feedback state, document the evidence and omit this check.

**Mandatory trigger replay when context matters.** Hold all ordinary Inputs, States and history constant. Vary only the event. Compare original Dash dispatch, the adapter and the public Python function using the equivalent explicit arguments. Check each mapped branch, called and skipped helpers, exact values and write, clear or retain decisions. Equal results can be correct if the original paths agree. Include an omitted-keyword test and an explicit initial-value test where applicable. Test initial suppression separately from invoking a function with no trigger.

Exercise every relevant component and property, repeated events, simultaneous changes in relevant orders, pattern IDs and unexpected events where applicable. For partial recalculation, invalidate a value the branch should ignore and confirm the original behavior. Check whether a simultaneous event forces full recalculation. For UI-only events, verify retention and any focus-dependent values. Test a previous snapshot from a different scope with optional values absent. A catch-all no-update response fails whenever the original wrote a fresh result.

Check real dispatch with the correct changed properties. If that is blocked, run isolated checks and flag the missing evidence. In a disposable copy, misroute a trigger and prove the test catches the change. Every unverified trigger path is an open review item.

1. **Differential tests.** Give the old and new implementations independent copies of identical starting data. Reset mutable objects, caches, clocks and random sources consistently. Compare every mapped value, including totals, hidden series, overrides and previously retained fields. Exercise complete interaction sequences with each implementation consuming its own previous state.
2. **Exact comparisons.** Compare complete key sets in both directions, types, units, shapes, missingness and raw values. In Python, check types explicitly because `True == 1`. Check order separately where it has meaning. Default to exact equality. Do not mask discrepancies by rounding, formatting, sorting or applying a tolerance. Any necessary tolerance needs an owner-approved field-specific reason and must be reported as an exception to exact parity.
3. **Independent checks.** Hand-calculate selected cells and boundary cases. Test applicable accounting identities, carry-forward rules, capacity limits and permitted overrides. If the original violates an expected invariant, report that discrepancy separately from migration fidelity.
4. **Standalone and serialization tests.** Import the engine in a clean Python process without starting Dash. Run representative cases twice and interleave two projects to catch leaked state. Check caller inputs for mutation. Strictly encode and decode the dictionary and verify keys, values and types. Check large integers and special values through the actual browser boundary if relevant.
5. **Dash contract and integration tests.** Compare registered Inputs and States with the baseline, including order and grouping. Assert a single intended store output and no unintended writers. Dispatch real requests with matching trigger metadata. Compare stored data with a direct engine call. Test initial load, successive runs, retained results, validation paths and feedback behavior. Use a browser test where components, timing, storage or clientside callbacks influence the result. Label mock-only checks accurately.
6. **Reviewer checks.** Compare the extraction side by side with the original. Account for removed lines that contained expressions, changes to helper calls and any moved rounding or branch conditions. Confirm the engine does not call the legacy callback, build presentation objects, or depend on a live application.

Keep the verification harness independent from the candidate's tests. Include a held-out set of input combinations, edited cells, branch thresholds, prior snapshots, empty values and unusual but historically accepted inputs. Report the seed, checks attempted, passes, failures and skips for each family. Record whether discrepancies affect the supported UI, valid programmatic inputs or malformed legacy data. Test registration even when Dash is unavailable, clearly labelling it as a static or stand-in check. If dependencies are shared with the legacy project, include an exact clean-process import command and prove the engine works without any test-only path manipulations.

For each mismatch, report the smallest reproducing case, trigger sequence, exact result path, original value and type, new value and type, and first divergent calculation step. Fix the extraction and rerun the full suite. Do not change the expected result to make the test pass.

### Store publication checks

Use the replay matrix in [STORE_CONTRACT.md](STORE_CONTRACT.md). Test the unchanged standalone dictionary, real adapter and consumers separately. On a versioned rejection expect an error publication with identical prior results and display metadata. This differs from a retained flat store. Test the first failure without a baseline, repeated and identical errors, recovery, actual resets, unknown versions and an optional ID that changes even when numbers do not. Prove the tests catch a dropped error publication and an invalid history projection. Report the full consumer migration plan and any signal that cannot be reproduced.

### D. Evidence to include in the verification report

For each applicable check below, give the case or test name, command, expected behavior and observed result. Explain any skip. If execution is blocked, leave the corresponding completion item open.

**1. Reproduce the delivered JSON.** Include sanitized inputs or a deterministic input factory. Provide the working directory and a command that calls the public function and prints or saves strict JSON. Run it twice under the same conditions, capturing the second result separately. Fail on missing output, invalid JSON or a difference in keys, types or values. Compare with the frozen contract and independent legacy evidence. Check applicable identities such as row sums, period totals and capacity limits. Document any original inconsistency.

Generate the delivered example from that run. Identify real helpers, recorded replies or synthetic doubles in the report, outside the result dictionary. Include any replay setup in the command. If the engine cannot run, supply only a clearly labelled planning illustration and explain what is missing. Never use the generated example as its own expected answer.

**2. Check both the decision and the value for prior state.** Keep separate legacy and replacement histories. Read expected changes from original outputs, including captions when needed. Do not copy the candidate's prior-state formula into the reference test. For a new store shape the original cannot read, use the approved compatibility rules.

Start from a valid previous result for each supported format. Keep current inputs valid. Change one thing at a time, including a missing container, a null container, a missing comparison field, null, the wrong type and changed scope. Test a Boolean where an integer is required. Record these observations for each case.

| Prior format and change | Expected source | Engine value or exception | Adapter action | Effective stored result |
| --- | --- | --- | --- | --- |
| <format and field> | <legacy behavior or agreed rule> | <value or error> | <write, clear or retain> | <expected and observed> |

If the agreed behavior is to calculate with a null comparison, assert a fresh write with that null field and correct current values. A swallowed exception that leaves stale values fails this check. Preserve intentional legacy rejection and retention. Avoid adding a universal fallback.

**3. Prove the input checks work.** For each path, keep a reference to the exact objects passed to the function. Deep-copy them before the call. Inspect those same objects afterward, including on rejected runs. Compare with the baseline for intentional mutations and require all other data to stay unchanged. Comparing an untouched source fixture after handing the function another copy proves nothing.

In a disposable test, deliberately change a nested input cell after the call and before the comparison. Assert that the same checker fails for that field. Use an equivalent mutable input if there is no table. Keep this test separate from the check for required provider mutations.

**4. Isolate synthetic imports.** Prefer a disposable process for doubles. If the suite runs in one process, restore the original import path, hooks, module cache entries and modules that captured synthetic bindings, including the engine and adapter. Verify cleanup on success and failure. Run the synthetic tests alone and in the suite.

Afterward, start a fresh interpreter in the documented deployment environment. Import the public entry point and run the representative case without test-only import paths, patches or injected modules. Record which provider modules actually loaded. If real dependencies are unavailable, name them and mark the real run unverified even when a replay passed.

## 8. Required planning response and handoff

Before implementation, present a plan grounded in the actual files. Include:

1. Target callback, source revision, input and state inventory, dependencies, and affected downstream readers.
2. Proposed engine signature, standalone call, adapter declaration, trigger mapping when applicable, store choice and an example JSON result using real application names.
3. Result mapping, including every retained calculation, each presentation-only omission and any unresolved collision or missing input.
4. Ordered source blocks, planned edits by file, any exceptions to the production layout or structural rules and their justification, side-by-side review strategy, isolation of the old callback for comparison and rollback method.
5. Test matrix, source of independent expected results, proposed example command and inputs, prior-state decisions, mutation checks, import isolation, required environment and acceptance gates.
6. Open decisions, concrete blockers and session budget. Suggest additional sessions only for distinct tasks that benefit from them, such as an independent audit of the result mapping.

When another session is needed, leave a concise handoff in the conversation or an authorized project note. Include the project and revision, current mode, owner decisions, approved model/effort pairs, launches used and remaining allowance, file locations, fixture provenance, commands and outcomes, unresolved differences and the next step. Do not carry approval from one application to another without explicit scope. Resume by checking the working tree and baseline for changes.

## 9. Completion criteria after implementation

- [ ] One ordinary Python function returns the agreed column → parameter → value dictionary. A standalone example works with representative inputs.
- [ ] Every original display dependency and event has an explicit source or recorded gap. The engine and store schemas are separately verified. Rejection, repair, migration and revision tests pass where applicable.
- [ ] Original Inputs and States are preserved. The replacement callback writes only the intended `dcc.Store.data`. Removed UI behavior and affected consumers are documented.
- [ ] Where context matters, `trigger_mapping.md` covers every path. Explicit trigger arguments reproduce original decisions in standalone and registered calls. Any unverified branch is reported directly to the owner.
- [ ] Every original calculation has a mapped result or an explicit, reviewed reason for omission. No collisions or silent data loss remain.
- [ ] The side-by-side map covers both directions. Repeated logic and original block order remain visible, new blocks are marked, and any departure from the two-file layout or structural rules has specific approval. Report unapproved rewrites as defects even when outputs match.
- [ ] Baseline, differential, boundary, stateful, serialization and applicable Dash integration tests have recorded results. The owner can reproduce them.
- [ ] No unexplained differences remain in tested cases. Exceptions, skipped checks and unverified branches are listed explicitly.
- [ ] Raw schema assertions pass independently of numerical comparisons. Direct previous-output replay, a nonzero change, a repeat and a negative control pass where applicable.
- [ ] A documented command regenerates the delivered JSON from sanitized inputs. Its provenance and comparisons with the approved contract and independent reference are recorded.
- [ ] Separate histories and incomplete snapshots for each supported format have explicit checks for write, clear or retention decisions and effective values where applicable.
- [ ] A deliberate unintended input change fails the same checker used on the actual call arguments where mutable inputs exist.
- [ ] Synthetic tests are isolated. A fresh interpreter runs the public entry point with real dependencies. Report runtime discovery, provider origins, adapter registration, commands and scenario counts.
- [ ] Where applicable, service call sequences, mutations, ID versus label changes, incompatible prior snapshots and missed versus intentional no-update branches have executable evidence.

Report **what matched, across which cases and environments, and what remains unverified**. Finite tests provide evidence for the cases exercised. They cannot establish universal equivalence for all possible inputs. If a baseline or real Dash environment is missing, name the gap and leave the corresponding acceptance item open.

## 10. Hand off to an independent reviewer

End the extraction with a short block the owner can copy into a new session. Include source revision or hashes, callback and generated entry points, approved mapping and behavior changes, dependency and fixture locations, runtime and commands. Keep conclusions and test outcomes in the verification report, separate from this block.

Direct the owner to [REVIEW.md](REVIEW.md). The owner starts a fresh session and chooses its model and effort. Do not launch the review from the extraction session. Keep both versions available unchanged until the review finishes. Record subsequent fixes separately so the owner can reproduce the original finding and verify the correction.

Outside the neutral handoff, disclose every unresolved doubt to the owner in chat and in the verification report, however small. Give its location, possible effect and exact manual check. The independent reviewer must reconcile these items with their own findings when reading the report last. Any open item blocks a pass.
