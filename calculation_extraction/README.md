# Dash Callback Extractor

Turn a calculation-heavy Plotly Dash callback into a reusable Python function and a thin Dash adapter. The adapter keeps the original Inputs and States and writes one JSON-compatible dictionary to `dcc.Store.data`.

This repository is a **workflow for a coding agent**. You provide a callback, review the proposed mapping and run the generated tests. There is no converter package to install.

**[Copy the extraction prompt](PROMPT.md)** · **[Copy the independent review prompt](REVIEW.md)** · [Read the v3.4 extraction guide](Dash-Callback-Extraction-v3.md) · [Open the input folder](input/)

## Compare the original and extracted code side by side

**If the original callback contains spaghetti code, preserve the spaghetti code.** The agent keeps the original names, order, loops, repeated blocks, comments, intermediate writes and helper calls. New extraction logic is marked in the copied body. Refactoring belongs in a separate task after equivalence has been established.

Expect two generated production files by default. `engine.py` keeps the calculation, prior-state handling and result construction together. `callbacks.py` forwards Dash inputs and context and publishes the result. Existing helper imports stay in place. The agent must explain any necessary exception in the plan for your approval. The independent reviewer checks structure even when all numerical tests pass.

## Choose what the store publishes

The Python function always returns the same flat, column-oriented dictionary. Choose the transport separately in [PROMPT.md](PROMPT.md).

| Store format | When to use it | Reader access |
| --- | --- | --- |
| `flat` | Preserve the existing result contract. A skipped write cannot signal a new error to a reader. | `snapshot["May"]["rush_orders"]` |
| `events-v1` | The UI must see validation messages, retained results, display metadata or distinct repeated events. | `snapshot["results"]["May"]["rush_orders"]` after validating status and payload |

Both use one Store output. Choose `auto` to have the agent inspect your current consumers and propose a mode. Read [the store contract](STORE_CONTRACT.md) before approving a migration. The optional revision is an event ID, with no promise of delivery order. The standalone [reference helper](example/store_contract.py) and [tests](example/test_store_contract.py) use the Python standard library. Run `python -m unittest discover -s example -v` from the repository root.

Run `python example/adapter.py` for a standalone [producer example](example/adapter.py) with two rejections and a repair. Its helper module illustrates the wire contract. The example's file layout and damaged-history policy are specific to that demonstration. Choose the policy for your own application during planning.

## Quick start

1. Download or clone this repository into a local workspace. Use a fresh copy or a separate output directory for each application.
2. Put a **copy** of your callback file at `input/callbacks.py`. That is enough to start. If available, add helper modules, a layout, a dependency file or a sanitized example run. Keep package directories intact.
3. Open [PROMPT.md](PROMPT.md). Copy the first block into your agent, fill in the callback name and change any defaults you need. If the file contains only one callback, the agent can identify it.
4. Review the plan. Check the target function, store ID, column names, trigger mapping, previous-state behavior and test cases. Then send the approval prompt in the same file.
5. After generation, **open a new chat** in the same private workspace. Paste the prompt from [REVIEW.md](REVIEW.md). Give the reviewer the approved decisions and access to `input/` and `output/`. Leave the first agent's conclusions out of the message.
6. Read **Manual checks required** in the reviewer's reply and `review/<run>/report.md`. Resolve every open item and confirmed defect before switching registrations. After corrections, rerun the independent checks.

> **Keep application code local.** Use the input folder on your computer. Do not upload proprietary callbacks to a public fork or paste secrets into a prompt. Git ignores input files and the default output directory. That does not restrict what an agent can read, undo an existing commit or make a custom output path private. Give the agent access only to files you are authorized to share.

If your agent works from a remote checkout, ignored local files will not be there. Provide them through your approved private workspace or attachment mechanism.

## Why use a separate session?

An extraction and its tests can share the same mistaken assumption. The reviewer first records expected behavior from the legacy callback, then compares both directions of the code change and runs independent cases. It reads the generated tests and claims last. It also checks that a deliberate small error in a disposable copy actually fails a test.

The reviewer leaves the original and generated files alone. Each run gets a new folder under `review/`, which Git ignores by default.

**Even one unresolved doubt blocks a pass.** The reviewer lists every open question directly in chat with an ID, location and specific manual check. A confirmed violation means **FAIL**. Any remaining uncertainty without a confirmed violation means **INCONCLUSIVE**, even if every test passed. **PASS for tested scope** requires all applicable checks to pass and every concern to be resolved with evidence. No finite suite guarantees correctness for every possible input.

## What changes

| Before | After |
| --- | --- |
| A callback mixes business logic, table updates, charts and formatted text | A Python function calculates the results. A small callback handles Dash. |
| Inputs and States supply controls, records and prior snapshots | The adapter keeps those dependencies in the same order, including trigger-only controls. |
| Outputs are scattered across tables, figures, labels and stores | One dictionary contains the agreed raw values, including calculations previously embedded in plots. |
| Checking a change requires operating the UI | Scripts and tests can call the same engine directly. |

### Illustrative result

Suppose the displayed columns are **April** and **May**. Each column has orders for two products, along with a total previously used only in a chart.

```json
{
  "April": {"standard_orders": 80, "rush_orders": 12, "total_orders": 92},
  "May": {"standard_orders": 95, "rush_orders": 9, "total_orders": 104}
}
```

In Python, `result["May"]["rush_orders"]` returns `9`. The adapter publishes it directly in flat mode or inside the approved event in events-v1. Dash performs JSON serialization. Decide where run-wide values belong during planning. If labels can change, keep stable IDs inside the result for use on the next call.

### Calling a function that depends on Dash context

When the callback branches on `ctx.triggered_id`, a script can pass the exact component ID. In the [guide's example](Dash-Callback-Extraction-v3.md), clicking the button applies a manual adjustment. Editing the table leaves it out.

```python
from engine import calculate

rows = [{"quantity": 10}]
clicked = calculate(rows, 3, triggered_id="calculate-button")  # 13 orders
edited = calculate(rows, 3, triggered_id="orders-table")      # 10 orders
```

In Dash, the adapter supplies the trigger automatically. For a script, use the signature and examples in the generated `output/trigger_mapping.md` (or your chosen output folder). Pass an explicit `None` only if it represents the original no-trigger case. A string alone cannot distinguish multiple properties on one component. The agent preserves additional event details when needed. A callback that ignores context needs no new argument.

### Only have callbacks.py?

Leave missing dependencies missing. The agent should preserve the original imports and calls, including positional and keyword arguments, execution order, conditional branches and in-place mutations. Supplying helpers gives the agent more ways to verify behavior. It does not grant permission to rewrite those helpers.

For example, if the original calls `apply_adjustments(book, rows, mode=mode)` and then reads the modified rows, the extracted function should do the same. A test double can replay known mutations. The deployed engine still needs the real dependency. Without a trusted baseline or provider, the report must identify which results remain unverified.

## What to expect in the output

The agent proposes names that fit the application. By default, request an engine, a replacement callback, a field mapping, a standalone example, tests, and a verification report. The output folder starts out absent. The agent creates it after approval.

### Verify the delivered example

The report should give you a command that runs the standalone function on sanitized inputs and prints or saves its JSON. Run it from the documented directory. The result should match the supplied example, including keys and value types. The agent should also compare it with an independent legacy result. If the run used synthetic helpers, the report should say so. If execution was blocked, treat any illustrative JSON as a proposed format only.

Before accepting the result, check the following.

- Can I trace the calculation blocks side by side, including rounding, earlier table writes and early returns? Does the report explain every added helper, moved block and omission?
- Do the engine result and the store payload each match their approved schemas? Does `store_mapping.md` account for every visualization input, error and retained value?
- After an initial rejection, two consecutive errors and repair, are the displayed message, last valid results, matching metadata and optional revisions correct?
- Does a second call work when it receives the first call's actual JSON, including after an edit, an invalid run and a reset?
- With incomplete previous data, does the adapter write or retain the result exactly as agreed?
- Can the tests detect an unexpected edit to a caller's input table? Can the engine run in a fresh process without test doubles when the real dependencies are installed?
- Which checks used the real app and dependencies, which used recorded or synthetic replies, and which are still open?

The one-output adapter stops writing the old tables, charts and notices. Inventory their consumers and any feedback paths before replacing the old registration. Display callbacks and CSV export are separate work.

The [full guide](Dash-Callback-Extraction-v3.md) includes the project worksheet, session budget rules, extraction order, dependency audit, test matrix, handoff and acceptance criteria.
