# Dash Store Renderers · v1.2

Turn one calculation result into the tables, plots and labels of an existing Plotly Dash app. This repository gives a coding agent instructions for creating and independently testing those callbacks. It works with an existing Python calculation function from any source. No earlier conversion tool, chat history or particular JSON schema is required.

**[Start the conversion](PROMPT.md)** · **[Open the independent review](REVIEW.md)** · [Read the implementation guide](RENDERING.md) · [Try the example](example/README.md)

## What you get

Your calculation callback writes one JSON-compatible snapshot to a `dcc.Store`. Each generated callback has that store's `data` as its sole Input. There is one independently testable function for every original component property. Keep the original IDs and layout.

| Architecture | Choose when | Server requests per published store update |
| --- | --- | --- |
| `separate` (default) | The application needs a separate callback for each target and can tolerate independent arrival. | One per property |
| `grouped` | Tables, plots and labels must travel together or the store is large. One callback calls all property functions and returns an ordered tuple. | One for all properties |
| `auto` | Ask the agent to compare the two and propose one in the plan. | Decide before generation |

These counts exclude the producer. Grouping removes repeated store uploads and reduces mixed displays. It also makes one failed response affect the whole group. Verify actual timing, recovery and downstream consumers before rollout.

The diagram shows separate mode.

```mermaid
flowchart TD
    A["Calculation callback"] --> B["results-store.data"]
    B --> C["Table rows callback"]
    B --> D["Table columns callback"]
    B --> E["Plot callback"]
    B --> F["Label callback"]
    C --> G["orders-table.data"]
    D --> H["orders-table.columns"]
    E --> I["orders-plot.figure"]
    F --> J["total.children"]
```

The default deliverable is one new file, `output/render_callbacks.py`. It reads published results and recreates the original presentation logic. It never reruns the calculation engine. Your application still needs a producer that writes the store. If you have only the function, the agent can build and test the readers with representative snapshots and document the missing wiring.

### Flat snapshots and error events

The [store contract](STORE_CONTRACT.md) supports existing flat results and optional `events-v1` messages with status, alert text, retained results, display metadata and optional revision ID. Pick the actual producer format separately from the rendering architecture. The agent cannot create a missing event by changing the reader. Both options are demonstrated in [the runnable example](example/README.md).

## 1. Put your files in the local copy

| Location | What to provide |
| --- | --- |
| [input/original/](input/original/) | **Required.** The original multi-output callback, normally `callbacks.py`. Include its chart builders, formatting functions, constants, layout and related callbacks when available. |
| [input/extracted/](input/extracted/) | **Required.** Your extracted calculation function, normally `engine.py`. Optionally include the new callback that calls it, its dependencies, schema, field mapping and usage examples. |
| [input/evidence/](input/evidence/) | Optional but valuable. Sanitized snapshots paired with original outputs for the same runs, controls, trigger information, prior UI state, dependency versions or screenshots. |

Keep both versions of `callbacks.py` in their respective folders. Preserve package structure. Different names and paths work too. A JSON sample helps the agent understand values, but a single sample cannot establish conditional behavior. Give the agent access to the project’s private environment if it should run with the real helpers.

Git ignores application files in these folders and the default `output/` and `review/` directories. Check `git status` before publishing. Custom directories and previously tracked files may still be public. Never commit secrets, proprietary code or user data. Remote sessions cannot see ignored local files unless you provide them privately.

## 2. Run the conversion session

1. Open a coding agent in the repository root. Read [PROMPT.md](PROMPT.md) and paste its **first block**. Edit settings in your message. If the defaults match, leave them alone. Identify the target if the source contains several callbacks.
2. Check the producer format, rendering architecture, property order, data sources, alert actions, payload size and integration risks. Review every omission. Resolve questions or explicitly approve a limited scope.
3. Paste the **approval block** from the same file. The agent generates code and tests under the agreed output directory. It leaves the original application untouched.
4. Save the neutral handoff with the agreed decisions for the reviewer. You can keep it locally under `input/evidence/`.

## 3. Start an independent review

Open a **fresh chat** in the same private workspace. Choose the model and effort yourself. Paste the block from [REVIEW.md](REVIEW.md) with the paths and approved decisions. Leave the first session's conclusions out of the message. The reviewer establishes expected results from the original application first and writes independent tests and a report under `review/run-001/` or the next unused folder.

Inspect `property_cases.csv` in both the output and the independent review. Expect individual property results, deliberate failures for every target, rejected cases, measured request counts and sizes, plus delayed and dropped-response checks. Missing evidence stays open.

A confirmed incompatibility means **FAIL**. Even one unanswered question means **INCONCLUSIVE** in the absence of a confirmed failure. **PASS for tested scope** requires evidence for every applicable check and zero open doubts. The reviewer must list all open items in chat. Finite tests cannot guarantee identical behavior for all inputs.

## 4. Integrate after review

Follow the generated `output/integration.md` in a private test copy. Keep the existing layout and one calculation producer. Disable the old multi-output registration before enabling the readers. Register the generated module once using the app's normal mechanism. Check for duplicate writers, feedback loops and downstream callbacks before switching the live app. Keep a rollback path.

### When a store alone cannot reproduce the UI

Suppose invalid input leaves the store unchanged while the old callback writes a fresh error message. The new readers receive no event. Or a plot depends on a selection that does not appear in the snapshot. The agent must show the exact gap and request a decision. It cannot infer missing values, silently add another input, change the producer or claim compatibility.

Separate callbacks also do not guarantee simultaneous updates. A page that depends on atomic updates needs an explicit compatibility check. See [RENDERING.md](RENDERING.md) for the full rules.

## Repository contents

| File | Purpose |
| --- | --- |
| [PROMPT.md](PROMPT.md) | Editable settings, planning prompt and approval message |
| [RENDERING.md](RENDERING.md) | Implementation instructions, mapping format and acceptance checks |
| [REVIEW.md](REVIEW.md) | Fresh-session prompt, independent test procedure and reporting rules |
| [STORE_CONTRACT.md](STORE_CONTRACT.md) | Versioned and flat payloads, retention, metadata and migration |
| [example/](example/) | Runnable Dash app and tests for both architectures and both formats |

The example is optional. Its names, fields, trigger policy and dependencies apply only to that demonstration.
