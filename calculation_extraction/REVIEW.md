# Independent review after extraction

**Every unresolved doubt blocks a pass.** Even if all tests pass, the reviewer must tell you about each uncertainty in chat, explain why it matters and give you a specific way to check it. A pass means no known open questions remain in the stated scope. It cannot guarantee correctness for every possible input.

## For the owner

1. Finish the extraction in the first session. Keep the original callback, generated files and the **approved** mapping and behavior decisions available. Save those decisions in a local brief if they exist only in chat. You can also paste them into the settings below.
2. Open a **new chat** in the same private workspace. Choose the model and reasoning effort yourself. Start with a blank conversation. Do not fork the extraction chat or paste its conclusions. A remote checkout may lack the ignored local files.
3. Copy the block below. Change paths if needed. If you have original helpers, sanitized runs or a layout that the first agent lacked, include their paths. One callback per review.
4. Read the verdict and the **Manual checks required** list. Reply by item ID with any missing evidence or decisions. Ask the reviewer to verify each resolution. After a fix, rerun the failing cases and the full comparison in a new review folder. Keep the prior IDs for follow-up.

## Copy into the fresh session

```text
INDEPENDENT DASH EXTRACTION REVIEW
Original callback file   = input/callbacks.py
Callback name or ID      = auto if unique
Generated directory      = output/
Engine module / function = engine.py / calculate
Adapter module           = callbacks.py
Owner-approved contract  = auto (brief path or paste decisions here)
Result store ID          = auto (from approved mapping or original layout)
Allowed UI removals      = presentation only, subject to the approved contract
Helpers, layout, traces  = auto (only supplied files)
Python environment       = auto
Review directory         = review/ (create a new subfolder per run)
Session budget           = this session only, no delegation
Approved store format    = auto (use the approved contract and consumer evidence)
Expected revisions       = auto (inspect the agreed ID policy)

Read REVIEW.md in this repository and carry out its reviewer procedure
now. Independently test the extraction, including small changes to code,
helper usage, data flow, JSON and state. First record expectations from
the source and approved decisions. Inspect the candidate next. Read its
tests and verification claims last. Do not rely on the first agent's
conclusions or use its result builder to compute expected answers.

Check structural similarity independently of numerical agreement. Preserve
spaghetti code. Align the two bodies side by side in source order. Check
that inline logic stayed in the main function, original helpers stayed
external and the adapter contains no repeated business decisions. Account
for every new helper, module, moved block and omission. Report unapproved
rewrites as defects even when every numerical test passes.

Read STORE_CONTRACT.md. Derive required display fields, order, selection,
message and publication behavior before reading store_mapping.md. Check
the standalone result separately from the actual store wire format.
Test prior-format validation, error delivery, retained metadata, recovery
and optional revisions. A missing event blocks compatibility.

Derive all trigger paths from the original before consulting any generated
trigger_mapping.md. Test the same values with different events, including
the public Python arguments and real Dash dispatch. Every unverified
trigger path blocks a pass.

Keep input, output, templates and the live application unchanged. Write
only inside a fresh review subfolder. Do not fix, publish, commit or push.
Run every safe applicable check, even when some dependencies are absent.
Record every doubt, however small, from the first inspection onward.
Investigate each one. List ALL unresolved items in your chat response
under "Manual checks required", including low-risk items. Give each an ID,
code location, reason and a precise check or question for me. Never hide
an item in a file or clear it because tests passed elsewhere. A single
open item blocks PASS. Report confirmed defects separately. Deliver the
report, reusable checks, smallest failing examples and report path.
```

## Reviewer procedure

This is a review task. Use sections 5 and 7 of the [extraction guide](Dash-Callback-Extraction-v3.md) as supporting test criteria. Do not begin another extraction. Use paths relative to the repository root unless supplied otherwise. Ask promptly when the target is unclear or a decision blocks work. Continue independent checks while awaiting an answer.

### Throughout the review, track every doubt

Start a **Manual checks required** table in `report.md` before inspecting the source. Record every uncertainty as it arises, including ones that seem cosmetic, unlikely or unrelated to the passing examples. Severity sets priority only. Never use it to omit an item. Distinguish an observed discrepancy, an unresolved question and a proven inherited behavior.

| ID and status | Source and candidate locations | What is uncertain and why it matters | Checks attempted and evidence | Exact manual check or question | Resolution evidence |
| --- | --- | --- | --- | --- | --- |
| Q001 · OPEN (illustration) | Original helper call vs engine call | The engine passes a new keyword. The installed default is unknown. A different default could change rounding. | The supplied double accepts either call. The real helper is absent. | Supply the original helper version and check the omitted default against the explicit value at a rounding tie. Was the call change approved? | Pending |

Replace the example with real entries. Assign stable IDs. Include file and line numbers on both sides when available. For missing code, name the exact dependency, field or missing evidence. Give a concrete action, expected observation and decision rule for each item. Avoid a generic request to review the code.

- Include unexplained edits to names or structure, unverified helper defaults, ambiguous mappings, inferred intent, untested branches, skipped checks, conflicting evidence and any doubt about the tests themselves. Check missing or removed logic as carefully as additions.
- Investigate each item with the available evidence. Request only the missing input, observation or owner decision. Promptly flag any doubt that could invalidate other checks. Never infer approval from silence.
- Keep each entry **OPEN** until direct evidence settles it. Mark **RESOLVED** with a reproducible check or a documented owner decision about intent. An owner decision can settle intended behavior. Verify the implementation against it separately. Accepting a risk cannot establish technical equivalence.
- If investigation confirms a violation, mark **DEFECT** and link it to a finding. Retain the history of resolved entries. Reopen an item if later evidence contradicts its resolution. Do not narrow the scope after testing to exclude an uncertainty.

### 1. Establish the baseline first

Create a unique folder such as `review/run-001/` outside the source and generated directories. Use the next unused name. Keep private artifacts there. If writing is unavailable, return the report and runnable checks in chat.

Before opening the generated directory, read the original callback, available helpers and owner-approved decisions. Record the following in `baseline.md`.

- Source paths, revision and file hashes, including ignored files used as evidence. Note whether the original revision can be independently verified.
- Ordered Inputs, States and Outputs, trigger context, callback options, early returns, errors, side effects, store lifetime and readers. Distinguish a cleared result from a retained one.
- Independently list every context read, including aliases and helper calls. For each event, record the exact ID or property, branch priority, helper calls and expected store action. Include initial suppression, simultaneous events and pattern IDs where relevant. Derive this list before reading the generated mapping.
- Numbered calculation blocks, including formulas inside plots or formatting, intermediate table writes later read by other rows, carry-forward values and external calls. Record each branch condition and where its result is consumed.
- Expected mapping, independently derived reference values, comparison rules and a case list. Include a held-out case for each risky dependency or branch you identify. Record any assumptions.

If the only contract is a generated mapping, defer reading it until step 2. Compare behavior that can be established from the original. Mark unresolved naming or policy decisions as unverified. Keep the initial baseline intact and record subsequent discoveries separately.

### 2. Compare source and candidate in both directions

Record candidate file hashes. Map every original block to the engine, adapter or an approved omission. Then work backwards from every added calculation, import, condition, fallback, output field and exception handler. Cite the source requirement or explicit approval that justifies each addition. Flag unjustified behavior even when sample totals match. Where feasible, trace the first divergent intermediate value with temporary instrumentation in copies.

| Original file and lines | Candidate file and lines | What changed | Justification | Test or unresolved risk |
| --- | --- | --- | --- | --- |
| <block or absent> | <block or absent> | <specific difference> | <original behavior or approved change> | <case ID> |

Check these details side by side.

- **Arithmetic and order.** Operators, parentheses, comparison boundaries, units, constants, rounding position, coercion, null handling, default values, loop order, sorting, index offsets and intermediate reads. Look for an earlier table write moved past a later read.
- **Helper usage.** Import path and alias, object loader, method receiver, positional and keyword arguments, omitted defaults, call order and count, skipped calls, mutations, aliasing and errors. Check for invented APIs, replacement formulas and hidden dependencies on the old callback.
- **Structure.** Compare the callback and main function top to bottom. Account for decorator, signature and indentation changes. Check local names, comments, repeated calculations, nested loops, intermediate writes, early returns, exception boundaries and the original position of arithmetic removed from UI expressions. Look for code hidden in new imports, nested helpers, validators or wrapper branches. Check paired extraction markers against actual additions. Use source order in the map. A text or syntax-tree diff can locate changes but cannot establish equivalence.
- **Production layout.** Expect one engine module and a thin adapter unless the owner approved an exception. Inventory added runtime dependencies separately from existing helpers and test files. Verify a single execution of the calculation and no duplicate trigger, cache or business decisions in the adapter. Cite approval for each exception. An avoidable, unapproved structural rewrite violates the extraction contract even if it preserves sample values. Report a structural defect separately from any numerical defect. If justification cannot be established, log the uncertainty for manual review.
- **Dash and JSON.** Compare dependency order, grouping, IDs, properties, options and trigger-only controls. Verify the adapter writes exactly one approved Store property. Trace every retained field to a source value. Check that removing charts, labels and tables preserved their calculations and any necessary feedback.
- **Trigger interface.** For context-dependent code, reconcile `trigger_mapping.md` with the independent list in both directions. Check that the ordinary caller can pass the exact component ID as a required keyword when sufficient. Verify property distinctions, structured IDs, initial truthiness, event order and simultaneous triggers survive where used. Flag guessed defaults, renamed modes, lost context or hidden Dash dependencies. Check that the original callback did not gain a new Input or State.

For example, if `qty >= limit` became `qty > limit`, test exactly at the limit and on both sides. If a helper now receives `mode="auto"` where the original omitted it, record the call difference even if today's return values agree.

### 3. Run an independent comparison

Inspect imports and side effects before executing code. Use disposable copies, isolated processes and sanitized fixtures. Avoid live writes and external services. Keep modules with identical names in separate import environments. Record the actual files loaded so both sides cannot accidentally call the same implementation.

Build your own checks under the review folder. Compute expected results from the unchanged original's raw outputs, trusted captured runs or independently verified calculations. Compare the standalone function and registered adapter separately. Leave the candidate's tests unopened until step 4.

| Check | Evidence to collect |
| --- | --- |
| Baseline and branches | Default case, each reachable mode and early return, threshold values, zero and empty inputs, rounding ties, invalid edits and seeded variations. Record the seed and uncovered branches. |
| Trigger replay | Hold all ordinary values and prior state fixed. Vary only the event. Compare original and adapter dispatch with the equivalent standalone call for each path. Check values, skipped helpers and write, clear or retain decisions. Test omission versus explicit initial values, repeated events, same-component properties, simultaneous changes and unknown IDs as applicable. |
| Table dependencies | Change one cell. Verify affected and unaffected rows, other tables, totals, later periods and chart-only values. Test reordered rows, labels versus IDs and duplicate keys where applicable. |
| Engine result | Check exact outer columns and flat inner keys, scalar types, values, missing fields, extras and meaningful ordering before normalization. Distinguish false, zero, null and absent. Require strict JSON round-trip and independently reconcile totals. |
| Store wire format | Verify the actual producer response against [the agreed protocol](STORE_CONTRACT.md). Validate the wrapper before accessing results. Check all metadata against the original display sources. Reject unknown versions, silent mode changes and ambiguous history. |
| Error delivery | Test rejection before first success, two different errors, an identical error and repair. Assert the exact message and subsequent clear, retained results and metadata, fresh revisions if enabled and unchanged baseline across failures. Test a genuine skip separately. |
| Helpers and mutations | Trace argument values before calls, identity relationships, call sequence, returned values, mutations and exceptions. Compare the actual objects passed in with pre-call copies on success and rejection. Preserve intended mutations. |
| Previous results | Feed each implementation its own complete prior result through its real storage format. Run load, a nonzero edit, repeat, invalid input, recovery and scope change. Check the write, clear or retain decision and effective state after every event. |
| Damaged snapshots | For each supported format, vary missing, null and wrong-type containers and fields, stale versions and scope. Check whether valid current inputs still produce the agreed result. Use the approved rules for formats unknown to the original. |
| Runtime | Call the public function in a fresh process without starting Dash. With the layout and Dash available, register each app separately and dispatch matching requests with actual trigger metadata. Separate registration, HTTP and browser evidence. |

When helpers are absent, compare the visible call sites and use supplied transcripts when possible. Isolated synthetic replies can exercise control flow and mutations. Keep them out of production code. Identify exactly which real provider results remain unknown. Do not invent missing provider behavior, relax comparisons or mark missing tests as passing.

**Prove that the checks can fail.** In a disposable copy, introduce one plausible small regression in a covered calculation, such as a changed boundary, rounding step or helper argument. Run the same case before and after the change. Verify the check fails for the intended reason and passes again with the original candidate. A syntax error or import failure does not count. Also test a corrupted result field, unintended input mutation and broken prior-state comparison where applicable. Record undetected changes as test gaps. Keep deliberate failures separate from candidate failures.

For context-dependent callbacks, deliberately misroute one event in a disposable copy. Verify a branch-specific check detects it. Record every missing mapping, untested path or blocked dispatch check in **Manual checks required**. Passing the ordinary numerical cases cannot close these items.

Derive the alert and effective UI expectations from original responses. Check every consumer for migration and stored old formats. In disposable copies drop one necessary error write and corrupt a previous-state field. Verify that each causes the corresponding independent assertion to fail. If previous-state retention requires an undeclared State or a published error cannot reach its consumer, keep the item open or report a confirmed defect.

### 4. Check the first session's claims last

Now inspect the generated tests, example and verification report. Run the supplied suite separately in a disposable copy. Reproduce the documented example and compare it against the delivered JSON and independent reference. Check for circular expected values, comparisons against untouched input copies, shared state histories, missing assertions, leaked synthetic imports and tests that never execute. Reconcile reported counts with observed passes, failures, skips and collection errors.

Reconcile every concern in the extraction report with your own evidence. Add any overlooked questions to the table. If the original itself violates a business rule, document the inherited issue separately. A difference explicitly approved by the owner is a contract change. An unsupported change is a finding. Do not silently rewrite the reference to match the candidate.

### 5. Deliver the evidence

Write `report.md`, the independent checks and sanitized reproductions alongside `baseline.md`. Recheck source and candidate hashes. Report any changes or uncertainty about the files tested. Include the following.

1. **Verdict and scope.** Use the decision table below. State which cases and environments the verdict covers.
2. **Findings by impact.** For each finding, give an ID, severity, both file and line references, smallest triggering input or event sequence, expected and actual values with types, first divergent step, consequence and suggested correction. Identify the evidence for any suspected issue.
3. **Coverage.** Report structural fidelity separately from numerical parity. Include the two-way code map, provider traces, scenario counts and independent results separately from the supplied suite. Distinguish real, recorded, synthetic and static evidence. Identify untested paths, skipped checks and reasons.
4. **Reproduction.** List working directory, versions, commands, seeds, fixture origins, negative controls and outcomes. Explain what would resolve each remaining gap.

Before deciding, reconcile the table against every changed block, assumption, unmapped field, skipped or failed check and untested path. Each must have evidence, a justified inapplicable status or an item ID. Missing dependencies are a gap when they prevent verification. Apply the first matching verdict.

| Verdict | Use when |
| --- | --- |
| **FAIL** | A confirmed unapproved change, missing calculation, incorrect call or contract violation exists. List any remaining unknowns too. |
| **INCONCLUSIVE** | No confirmed violation is known, but at least one doubt remains open, any applicable check is incomplete or a deliberate regression went undetected. This includes minor doubts, even with zero failed tests. |
| **PASS for tested scope** | Zero open doubts, zero outstanding defects, all applicable checks passed, every change accounted for and all applicable negative controls detected. |

### 6. Tell the owner directly

Start the final chat response with the verdict, tested scope and counts of open, resolved and confirmed items. Then show **Manual checks required**. List every open ID individually with its location, uncertainty, potential effect and exact check or question. Include low-priority items even under FAIL. If the list is long, split it across messages without dropping entries. If empty, explicitly say that no open doubts were identified within the tested scope.

List confirmed defects separately and link the report. Keep evidence for every resolved concern in the report. When the owner replies, verify the supplied evidence, rerun affected checks and update the status and verdict. Never upgrade the verdict solely because the owner acknowledged a warning.

Do not claim universal equivalence. If a result is inconclusive, name the smallest additional fixture, dependency or decision needed to resolve it. Leave fixes to a separate task.
