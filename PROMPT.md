# Prompt for your coding agent

Copy the whole first block into the agent. Fill in the top section **in your message**. Keep the defaults if they fit. Leave unknown fields as `auto`. One callback per run.

```text
APPLICATION SETTINGS
Source directory          = input/
Callback file             = input/callbacks.py
Callback function         = <name or auto if unique>
Output directory          = output/
Engine module / function  = engine.py / calculate
Adapter module            = callbacks.py
Result store ID           = auto (reuse the intended result store if unambiguous)
Store lifetime            = preserve existing, otherwise propose memory
Store format              = auto (preserve existing, flat or events-v1)
Revision ID               = auto (off unless required or approved)
Display metadata          = auto (inventory every output and branch)
Prior formats to support  = auto (list legacy, flat and versioned inputs)
Application entry point   = auto
Optional helper paths     = auto (only supplied files)
Python environment        = auto
Trusted inputs / outputs  = auto (sanitized fixtures, old store or transcript if available)
Existing test command     = auto
Column source and labels  = auto (propose the authoritative table and exact displayed names)
Parameter naming          = propose stable unique names
Run-wide values           = propose locations inside approved columns
Special modes / overrides = auto
Trigger handling          = auto (prefer triggered_id when sufficient)
Other constraints         = none
Session budget            = current session only, no delegation

TASK
Read Dash-Callback-Extraction-v3.md (v3.4) and STORE_CONTRACT.md. Apply them to the
settings above. Start with a read-only plan. Use the supplied settings
instead of asking me to repeat them. Resolve auto fields from the files.
Ask when a material choice remains ambiguous. If I allow extra sessions,
confirm model and reasoning-effort pairs, total and concurrent limits,
and any spending constraints before launching them.

Extract the calculation logic into a reusable Python function and a thin
Dash callback. Preserve the original callback's Inputs, States, ordering,
grouping and relevant triggers. The only Output is the approved result
store's data property. Return a JSON-compatible dictionary with the
original calculation column names as outer keys and flat parameter-value
pairs inside each column. Do not double-encode it or build charts, HTML,
output DataTables or CSV files.

Separate the engine result from the store wire format. Map every original
display property and branch to results, metadata or an explicit gap.
For flat mode, report every lost validation event. Propose events-v1 if
the UI needs status, a display-safe error, retained results, ordered IDs,
selection context or an event ID. Do not silently change existing consumers.
Explain prior-state validation, migration, scope changes and rollback.

Trace ctx and callback_context reads, including those in helpers. If the
ID suffices, use a required keyword-only triggered_id in the engine.
The adapter passes the exact original ID. Scripts can supply the same
string, such as triggered_id="calculate-button". Preserve the original
initial value, property names, structured IDs, event order and multiple
triggers whenever needed. Never guess a trigger or require Dash in the
engine. Keep the original callback signature and dependencies unchanged.
Propose the trigger mapping and script examples during planning.

STRUCTURAL SIMILARITY IS REQUIRED
If the original callback contains spaghetti code, preserve the spaghetti
code. The purpose of this task is faithful extraction. Refactoring,
optimization and architectural improvements belong to a separate subsequent
task, after equivalence has been established.

I want to open the original callback and the extracted function side by
side and follow both from top to bottom. Start by copying the body. Preserve
names, comments, statement order, repeated blocks, nested loops, intermediate
tables, mutations, branch order, early exits, rounding and helper calls.
Keep calculations embedded in presentation code at the same logical point.
Leave suspected bugs intact and report them. Avoid unrelated formatting.

Default to two generated production files. Keep the original inline logic,
prior-state handling and result construction together in the main function
in engine.py. Keep callbacks.py thin. Forward Dash context, call the engine
once and translate the outcome to the approved wire format. Do not repeat
branch decisions in the adapter. Keep existing external imports and calls.
Do not introduce a store.py, new helper layers or extra runtime dependencies
for convenience. If a departure is necessary, show the smallest exception
and its reason in the plan for my approval. Tests, examples and reports are
separate. Mark new blocks as specified in section 6 of the guide.

Only the callback file is required to begin. If imported helpers are
absent, keep the same production imports and calls. Do not invent their
formulas, create replacement modules, or install look-alike packages.
Isolated test doubles or trace replay are allowed. Document the real
dependencies still needed for deployment.

Keep the source and shared templates unchanged. Write only under the
agreed output directory after approval. Do not overwrite an existing
conversion or publish, commit or push application material.

In your plan, list the main source blocks in order and identify exactly
where each must change. Show the proposed signature, registration, mapping and
small illustrative example. Identify consumers of removed outputs and
the expected action for each supported prior store format, including
incomplete snapshots. List the independent baseline, the command that
will generate the example JSON, unverified dependencies and any blockers.
Wait for me to approve the plan before changing files.
```

## After reviewing the plan

Send this second message when you are ready for implementation. If your agent has a separate planning mode, switch to a mode that allows edits first.

```text
I approve the plan and the agreed output contract. Implement it now within
the agreed output directory and session budget. Preserve the original
files and keep the provider calls intact. Preserve spaghetti code as agreed.
Compare the two bodies side by side before delivery. In the verification
report, map the original blocks in order to generated line ranges, explain
every addition, move and omission, and report structural fidelity separately
from numerical parity. A passing test cannot justify an unapproved rewrite.

Run the applicable tests in the guide. Compare raw keys, types, values,
trigger behavior, external call order and mutations. Check the actual
arguments passed to each call. Prove the check catches a deliberate
unexpected edit to a nested input in a disposable test.

Deliver store_mapping.md and paired original UI and producer fixtures.
Check the engine result and actual serialized store separately. Test
damaged history, initial and repeated rejections, different messages,
unchanged repeat, repair, retained metadata and optional revision behavior.
Prove that a rejected attempt never becomes the next valid baseline.
Document alert handling, missing events and any required consumer migration.

For context-dependent callbacks, deliver trigger_mapping.md beside the
engine with runnable calls, branch rules, store decisions and test IDs.
Replay identical ordinary arguments with different trigger facts through
the original, adapter and standalone function. Cover every trigger path
and check which helpers run or are skipped. Verify that deliberately
misrouting a trigger fails a test. Report any unverified path to me.

Where prior state matters, replay each implementation's own full history.
Use original outputs as the reference. Cover an edit, repeat, invalid
input, recovery and scope changes. For each supported store format, test
missing, null and wrong-type fields. Assert both the write or retention
decision and the resulting values.

Generate example JSON by running the public function on sanitized inputs.
Reproduce it with the documented command and compare it with the approved
contract and independent baseline. Isolate doubles and run a fresh Python
process afterward with real dependencies when available. Label synthetic
results and report blocked checks. If an interpreter launcher fails,
check for another installed compatible interpreter.

Deliver the engine, adapter, runnable example with inputs, field mapping,
generated JSON, tests and verification report. Include commands, pass/fail
counts, skipped checks and reasons, unresolved differences, a side-by-side
code map and integration instructions. Leave the live app unchanged.
Finish with a short handoff listing the original and generated paths,
target callback, owner-approved decisions and runtime. Point me to
REVIEW.md so I can start the independent review myself. Do not launch it.
Separately, tell me about every unresolved doubt, however small, with
its location and a specific check. Keep these out of the neutral handoff
so the independent reviewer can establish expectations first.
```

## After generation, start a new chat

Open [REVIEW.md](REVIEW.md) and paste its prompt into a **fresh session** with access to the same files. Transfer the paths and approved decisions from the handoff. Leave the extraction agent's verdict and test results for the reviewer to inspect after its own comparison. The review writes to `review/` and leaves `input/` and `output/` unchanged.

## Optional settings

- Use `events-v1` when the owner approves a versioned store. Set `Revision ID = on` for a fresh identifier on each publication. Leave it off to omit the key. Neither option changes the standalone return value. See [STORE_CONTRACT.md](STORE_CONTRACT.md).

- For a method or a nested callback, give its qualified name and a distinctive component ID.
- For multiple apps, choose a separate folder per run, such as `input/booking/` and `output/booking/`. Update the **callback file** path too. All paths are relative to the repository root.
- To permit additional agents, replace the session budget with the approved model/effort pairs, maximum total and simultaneous launches, any other limits and whether each launch needs approval.
- To save a private brief, copy this template into `input/brief.md` locally. Tell the agent to read the completed brief and the [guide](Dash-Callback-Extraction-v3.md). Leave the tracked template generic.
