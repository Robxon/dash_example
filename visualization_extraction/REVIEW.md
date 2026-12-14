# Independent compatibility review

## For the owner

After conversion, open a **fresh session** in the same private workspace. Choose the model and reasoning effort yourself. Avoid forking the conversion conversation. Copy the block below, edit paths if necessary and include your agreed contract and any approved omissions. Give the reviewer the real helpers, layout, paired fixtures and environment if possible. Save the first agent's conclusions for the final comparison.

The review leaves the supplied files unchanged. Look for `review/run-001/report.md` or the next unused number. Resolve each open ID with evidence. Request fixes separately, then review the corrected version in a new run. Keep old results available for regression checks.

## Message to paste in the new session

```text
INDEPENDENT REVIEW OF DASH STORE RENDERERS
Original file / callback  = input/original/callbacks.py / auto
Engine file / callable    = input/extracted/engine.py / auto
Store producer / store ID = auto (only supplied files)
Original layout / helpers = auto
Trusted reference runs    = input/evidence/
Approved contract         = auto (paste owner decisions or brief path)
Approved exclusions       = none
Approved architecture     = auto (derive separate or grouped from owner decisions)
Approved wire format      = auto (flat, events-v1 or existing custom)
Candidate module          = output/render_callbacks.py
Candidate directory       = output/
Python environment        = auto
Review directory          = review/ (create a new run subfolder)
Session budget            = this session only, no delegation

Read REVIEW.md and execute its full reviewer procedure now. Begin from
the original callback, the actual store contract and approved decisions.
Freeze your independent expected UI and test scenarios before reading
the candidate. Inspect its generated mapping, tests and claims last.
Use the repository example only if I explicitly select it.

Verify every original property and branch, including tables, plots,
labels, skipped writes, triggers, order of updates and error recovery.
Check one common store Input and zero States per registration. Verify the
approved separate or grouped architecture, every property function, the
exact output order and status, alert, metadata and revision handling.
Deliver property_cases.csv. Measure delivery, bytes, latency and recovery.
Prove the checks detect deliberate small regressions. Use real Dash and
browser tests where required and available. Never invent passing evidence.

Keep the application, source, candidate and templates unchanged. Write only
inside a new review run folder. Do not repair, publish, commit or push.
Give me the verdict, coverage, report path and reproducible checks. Tell
me EVERY unresolved doubt in chat under "Manual checks required" with an
ID, location, consequence and specific next check. One open doubt blocks
a pass, even if all numerical tests passed.
```

## Reviewer procedure

This is an audit. [RENDERING.md](RENDERING.md) defines the intended architecture. The original implementation and owner-approved decisions establish expected behavior. Treat the candidate and its documentation as claims to test. No knowledge of how the calculation function was created is required.

### 1. Protect independence

Create a new `review/run-NNN/` outside the source and output directories. Do not overwrite an earlier run. Record timestamps, environment, source paths, revision and hashes including ignored inputs. If writing is unavailable, supply the report and runnable checks in chat.

Before opening the candidate directory, inspect the original registration, layout, helpers, producer, actual engine outputs and owner decisions. Keep generated mappings, tests and reports out of this phase. Resolve only obvious defaults. Ask when target selection is ambiguous. Continue checks that do not depend on an answer.

Save `baseline.md` with these facts.

- Every original output by ID, property, grouping and return path. Map each branch, UI-only event, failure, retention and hidden side effect. Record presentation helpers, intermediate objects and known consumers.
- Every trigger or condition that changes UI results, including controls read from context, external context, persisted state and prior selections. Identify how the original builds table rows, chart traces, child components, labels and formatting.
- Expected store contents and actual write, clear or skip behavior after each event. Verify whether each required fact and event is observable. Identify the producer-owned store separately.
- A case list with expected outcomes, trusted evidence, required environment and selected held-out examples. Include targeted cases the obvious example does not exercise. Freeze the initial reference before inspecting generated code. Append later discoveries separately.

### 2. Establish independent reference outputs

Inspect untrusted imports and external side effects first. Use isolated copies and test services. Keep fixtures sanitized. Run the unmodified original in its own process when safe. Capture event inputs, previous state, each raw output, serialized Dash responses and resulting visible properties. Record the paths of imported modules. Do not register both old and new callbacks in the same app.

Replay the same scenarios on the actual producer and engine in a separate environment. For each run, capture the value the browser would receive after serialization, its schema and whether a write happened. Use matching trusted snapshots if the producer is missing. Label this limitation. If the engine and producer disagree, classify the upstream discrepancy separately and explain its impact on compatibility.

Preserve each side's own prior state. Never feed an old internal store into the new path unless testing documented migration. Never synthesize expected UI by calling the candidate's reconstruction helpers or transcribing its field map. If a provider is missing, verify visible calls against original code and use recorded transcripts where available. Simulated helpers can exercise control flow. They cannot establish real presentation parity.

**Find counterexamples.** Search for two cases with the same prior UI and observable store event but different required displays. Try a focus change, reset, invalid edit, changed display units and two original trigger IDs with identical arguments. Also look for a needed update when the publisher emits nothing. A proven impossible requirement is a contract gap. Identify the smallest missing field or event and avoid blaming unrelated reader code.

### 3. Inspect the new module before reading its tests

Freeze the candidate hashes. Build your own two-way comparison. For every original target and behavior find the corresponding code, and for every new branch, literal, import, transform and fallback identify its justification. Record source and candidate line ranges, field paths and test IDs. Separate authorized UI changes, inherited issues, upstream limitations and reader regressions.

Verify both the module and the **registered** graph.

- Exactly one named rendering function per approved property, including distinct `data` and `columns` on a table. Check actual IDs, properties, grouping, app instance, options and dynamic matching. Detect duplicate bindings even if a callback map hides an overwritten entry.
- Verify separate mode has one registration per property, grouped mode exactly one registration with the agreed ordered targets. Both require one common store `data` Input and zero States per registration. Independently compare every rendering function, its actual bound target and, when grouped, its return position and retained slots. Confirm that the grouped tuple excludes the producer-owned store. Include a swapped-slot or wrong-binding negative control.
- Derive the format from the real producer. For [events-v1](STORE_CONTRACT.md) check the status, exact alert and clearing rule, earlier successful results, matching metadata, optional revision ID and schema version independently. Distinguish a missing publication from a rejection and from a cold restored page. Test two distinct and two identical failures, first failure, same-result repair and corrupted previous data. Keep skipped alerts in flat mode visible as gaps.
- One producer owns the store. No reader writes it, adds other inputs, uses hidden controls, calls the engine, calls siblings, re-registers the legacy module, sets undeclared properties or depends on execution order. Check callbacks that read these outputs for cycles and mixed observations.
- Check every helper import, receiver, argument, default, filter, sort, mutation, side effect and call condition. Flag invented calculations, guessed units, unexplained substitutions, reordered cells and missing visibility branches. If splitting duplicates an expensive or stateful call, quantify the change.
- Verify store sufficiency. Account for all raw and formatted numbers, chart-only calculations, IDs, labels, grouping, sorting, selections and per-run metadata. Confirm each transformation against the source. Never credit an approved omission as demonstrated compatibility.

### 4. Execute the comparison

Build your own harness under the review folder. Pair original and candidate values by exact target identity. Use the same input sequence and separate effective histories. The following describes the comparison, not executable Dash dispatch code.

```
For each event in the sequence
  Dispatch the original with its own prior state.
  Apply original writes, clears and patches to its previous UI.
  Dispatch the producer with its own prior store.
  Observe whether readers actually run and which properties they write.
  Apply those actions to the previous candidate UI.
  Compare actions and effective values for every target.
  Save the first divergence and the smallest reproducing sequence.
```

Never call all readers manually after a skipped store write and count that as delivery. When running isolated functions, explicitly model event absence and label the result as simulation. Verify actual delivery separately. An unchanged value and a suppressed write can have different downstream effects.

| Area | Required checks where applicable |
| --- | --- |
| Startup | Blank page, no snapshot, persisted snapshot, first successful run, producer suppression, intentional startup UI and loading behavior |
| Editing and triggers | One changed cell, unchanged repeat, independent controls, reset, UI-only changes, concurrent triggers, selected series, filters and overrides |
| Shape and ordering | Zero, one and many rows or columns, changing horizon, duplicate labels, stable IDs, reordered keys, hidden data, periods 2 and 10, totals and empty series |
| Value boundaries | Zero versus false, null versus absent, negative values, rounding ties, precision, locale, missing fields, stale versions, malformed snapshots and large values |
| Retention | Valid run, invalid edit, unchanged store, error text, repair, explicit clear and partial updates. Compare earlier state after every step. |
| Isolation | Call readers individually, in reverse order and interleaved for two users. Check the actual passed object before and after each call. Check re-entry, repeatability and cross-session contamination. |
| Delivery | Register the real apps separately. Verify dependencies and HTTP dispatch with matching events. Exercise the browser for actual propagation, mixed states, reload, delayed responses, quick successive edits, failed readers and downstream observers. |

Use an independent case set. Record any randomized seed, test counts per family and the number of unique properties and branches exercised. Run safe portions even if a larger integration test is blocked.

### 5. Compare complete property values

Inspect raw types and serialized values separately. Use the application's actual Dash and Plotly encoders. Compare nested keys in both directions, data types, ordered sequences and values. Avoid blanket sorting, rounding, string conversion, dropping fields or tolerances. An owner-approved exception needs a specific path, reason and evidence. Keep raw copies before any normalization.

- **DataTables.** Compare all rows and cells, row IDs, totals, nulls and order. Independently compare column IDs, names, order, types, nested formats, editability, presentation and style rules. Check data and column compatibility after shape changes.
- **Plots.** Compare every trace, type, series order, x/y/z values, custom data, hover content, marker and line styles, colors, stacking, axis references, categories, layout, annotations, template, frames and revision behavior. Check missing versus empty series. Inspect serialized Plotly arrays and dtypes where applicable. Screenshots alone cannot prove numerical equality.
- **Labels and components.** Compare exact Unicode text, punctuation, whitespace, sign, separators, units and rounding. Check nested component namespaces, types, IDs, props, styles, classes, children and disabled or visible state.
- **Runtime.** Check actual browser rendering when conditional styles, figure interaction, client state or timing affect behavior. Delay one reader and trigger another run. Look for stale overwrites, partial failures, invalid table transitions and downstream callbacks reacting to inconsistent versions. Report store size and request count on a representative large case. Explain any observable loss of atomicity.

### 6. Prove the tests discriminate

Use disposable copies only. Pick realistic small errors, run the same check before and after each change and again with the unmodified candidate. For each applicable category require at least one test failure for the intended reason.

- Swap two row or column IDs, or alter a single cell while keeping the grand total unchanged.
- Change a chart point, trace order, hover value or axis assignment.
- Change a label's precision, unit or sign.
- Wire a reader to the wrong property, add an extra dependency, or replace a retained property with a clear.

Verify the candidate and fixture hashes after testing. A broken import does not demonstrate detection of a changed chart. Keep injected failures separate from real findings. Undetected regressions are open issues.

### Required evidence before the verdict

- Independently verify the case-by-property matrix. Show one row per target in the report, with separate totals for equal writes, equal retentions, mismatches and unverified cases. Do not count a retained property as a tested reader invocation.
- Where applicable, exercise two consecutive invalid edits with different expected errors followed by repair. Never simulate a delivery after a skipped publication to justify a pass.
- Introduce one targeted regression per property in a disposable copy. Verify that only the intended comparison fails where the change is local, then restore and rerun.
- Compare callback request counts, request-body bytes and time until the last correct display with the baseline for startup, repeat, invalid, repair and a large case. Report sample size and test conditions. During a scope change, delay one separate reader or the grouped response and capture the intermediate UI. Drop a response in a controlled local test. Check whether a mixed display or an entirely stale group persists, what restores it and any accepted limits. Report timing and transport separately from settled values.
- Record whether a fresh reviewer performed this work. Distinguish separate interpreter processes from a genuinely independent review session.

### 7. Check the converter's claims last

Now inspect its mapping, fixtures, tests, integration instructions and verification report. Run the supplied suite separately in a disposable copy. Reconcile all claims and reported doubts with the independent evidence. Identify tautological comparisons, broad exception handlers, missed targets, unexecuted tests, mocked behavior, leaked imports and unexpected use of the engine. Verify that the deployment instructions avoid simultaneous writers and describe rollback.

Produce your own `property_cases.csv` with columns `case_id, architecture, wire_format, target, binding, slot, publication, invoked, expected_action, observed_action, effective_equal, evidence`. Use a zero-based slot in grouped mode and an empty slot for separate mode. Include rows for blocked and skipped cases. Mark unknown values explicitly. Use case IDs to link sanitized reproducers. Report aggregate counts without conflating direct calls, simulated HTTP requests and browser delivery. Confirm the conversion agent's CSV only after freezing your independent results.

### 8. Report every doubt

For each mismatch state whether the source is missing store information, a missing event, a reader defect, registration, delivery timing or an inherited issue. Keep these distinctions in the verdict even if multiple findings concern the same property.

Track doubts from the first inspection. Assign a stable ID to each, including minor uncertainties about formatting, missing helper defaults, untested paths or ambiguous source behavior. Investigate them. Keep resolved entries and their evidence. Never close an item because other tests passed, the owner acknowledged a risk or the discrepancy seems small. Owner decisions can settle intent. Verify implementation against that intent separately.

| ID and status | Locations and target | Doubt or defect and consequence | Expected versus observed | Test and evidence | Precise manual check or missing decision |
| --- | --- | --- | --- | --- | --- |
| <ID, OPEN / RESOLVED / DEFECT> | <paths, lines, ID.property> | <specific issue> | <values, types or actions> | <case and command> | <action and expected observation> |

Save `report.md`, `baseline.md`, the property comparison, independent tests and smallest sanitized reproductions in the run folder. Include environment, commands, seeds, counts, case coverage, first divergent steps, callback graph, exclusions, evidence sources, negative controls and unresolved gaps. Recheck all hashes. Do not silently reduce the approved scope.

Apply the first matching verdict.

| Verdict | Condition |
| --- | --- |
| **FAIL** | A confirmed violation of the agreed contract exists, including an impossible required UI update, missing target, unapproved change or wrong value. Identify its source. List remaining uncertainties too. |
| **INCONCLUSIVE** | No confirmed violation, but any open doubt, incomplete applicable check, missing reference, blocked dependency or undetected negative control remains. |
| **PASS for tested scope** | Zero open doubts and defects. All applicable checks passed, each target and branch is accounted for, and applicable negative controls were detected. State the tested scope and all exclusions. |

In chat, lead with the verdict, coverage and open, resolved and defect counts. Include **Manual checks required** with every open ID, location, possible effect and exact question or check. State explicitly if there are none. List confirmed defects separately. Link the report. Never promise universal equivalence. After the owner supplies evidence, recheck affected paths, update the table and reassess the verdict.
