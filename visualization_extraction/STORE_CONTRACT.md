# Store contract: flat results or versioned events

This document is complete on its own. Use it during planning, implementation and independent review. The calculation function returns the agreed column dictionary in both modes. The **producer** is the Dash adapter that publishes to a single store. A **reader** renders one or more original properties. Neither side depends on a second repository.

## 1. Select the format before coding

| Format | Store on success | Rejection that used to change an alert |
| --- | --- | --- |
| `flat` | Original column dictionary with no wrapper | If the producer returns `no_update`, no new alert can reach a store-only reader. Record the incompatibility. |
| `events-v1` | The object below with status `success` | Publish an error event containing the display-safe message and retained results, if available. |
| Existing custom format | Follow the actual documented payload | Trace the real action. Do not silently migrate an existing consumer. |

For an existing producer, preserve its actual wire format. For a new producer, start with flat mode. Recommend events-v1 when validation needs a visible update, metadata is missing or consumers need event identity. Agree migration with the owner before changing any wire shape. Generation and review must report unresolved conflicts. A renderer-only task never edits the producer.

## 2. Versioned object

A successful publication might look like this. The example uses an illustrative revision ID.

```json
{
  "schema": "dash-results/v1",
  "status": "success",
  "error_message": null,
  "revision": "event-001",
  "results": {"April": {"pickup": 61, "delivery": 53, "total": 114}},
  "metadata": {"column_order": ["April"], "focus": "Pickup"}
}
```

A rejected attempt following it could publish the following message.

```json
{
  "schema": "dash-results/v1",
  "status": "error",
  "error_message": "Enter a whole number. Showing the last valid run.",
  "revision": "event-002",
  "results": {"April": {"pickup": 61, "delivery": 53, "total": 114}},
  "metadata": {"column_order": ["April"], "focus": "Pickup"}
}
```

**Required fields** are schema, status, error_message, results and metadata. The only optional top-level key is revision. Use strict JSON with string keys and finite numbers. Never serialize the entire object twice. Keep exception traces, credentials, private objects and raw untrusted HTML out of the store.

- **success** carries the validated engine dictionary, including an empty one only if the application allows it. The message is null. Readers render the results and clear an earlier alert with the original clear value.
- **error** carries the exact approved plain-text UI message. Retain the last valid results and their matching metadata together, even across consecutive failures. Before the first success use null results and an empty metadata object. A reader updates the alert and preserves unchanged properties with per-output `no_update`. An error event still counts as a store write. Do not accidentally suppress the alert by returning a blanket skip.
- **A genuine no-op** remains a no-op. Preserve legacy `PreventUpdate`, resets, clears, partial writes and UI-only branches explicitly. Do not treat all exceptions as validation errors. The two statuses do not encode every possible legacy behavior. Report unsupported branches and agree an extension before claiming parity.
- **revision** is opt-in. When enabled generate a new opaque nonempty string for each published event, including repeated values and identical errors. Use a request-local ID or a fresh UUID. Do not advance it for a skip. Do not require an additional State solely to count events. An ID correlates requests and distinguishes equal publications. It does not impose ordering, reject stale replies, ensure atomicity or make dropped responses retry automatically. Compare revision semantics separately from business values. If revisions are off, verify actual delivery of identical payloads.
- **metadata** belongs to the displayed calculation. Preserve only required, approved, browser-safe facts. Examples include ordered column IDs, row keys and labels, selected series, units, precision, run scope, previous-run comparison and the original trigger when a reader needs it. Never regenerate these from current controls during a rejection. The reader's own Dash context can only describe its store event.

## 3. Record field ownership and feedback

Produce a project-specific `store_mapping.md` before handoff. For every original property and branch, including errors and skipped writes, record its source lines, result or metadata path, type, scope, units, ordering, null rule, action and test ID. Give at least one matched producer snapshot and original UI result. Explicitly flag two original displays that the same observable store history cannot distinguish.

When the original callback already reads its previous store, keep the same declaration. Validate the incoming store **before** calculating. Use the existing prior-state loader for a recognized legacy record. For a recognized flat snapshot validate the column dictionary. For events-v1 validate the entire envelope, then pass only its last valid results or the documented projection to the unchanged engine. Preserve metadata separately for publication. Keep the prior calculation scope across a rejected change of site or period. Compare the next valid attempt against the last valid calculation, never the rejected controls. Apply the original scope rules on success.

Never guess a format from a key like `results` or `status` alone. Real columns may have those names. Use an explicit deployment mode and strict version checks. For migration supply separate, unambiguous validators for the legacy, flat and versioned representations that are actually supported. Reject unknown versions, ambiguous shapes, invalid scalar types including booleans as counts, missing comparison fields and inconsistent metadata according to the agreed policy. A malformed prior record must not silently block a valid update where the original would still calculate. Separate a missing comparison from actual invalid calculation input. Never pass a damaged wrapper through as a column dictionary.

If the original callback has no previous-store State, do not add one without explicit approval. Retaining a prior snapshot inside an error event requires a real prior source. If that source is absent, mark the retention requirement blocked and propose a decision. A reader returning `no_update` might retain the visible screen in a live tab but cannot recover it on a fresh page. For persisted error events explicitly design and test cold rehydration. If the agreed behavior needs both cold rendering and live retention and those cannot be distinguished, keep the issue open.

## 4. Verify before migration

1. Check the engine dictionary independently, then the adapter wire shape. Call the standalone function without Dash. Round-trip raw output with strict JSON. Preserve exact column spelling, scalar types, metadata and order rules.
2. Run an initial rejection, first success, changed result, repeat, two different errors, an identical error, repair with an identical numerical result, scope change, reset and true skip as applicable. Compare the original event, published action, alert, effective UI, retained prior calculation and revision separately.
3. Exercise valid and invalid legacy, flat and versioned prior states. Include null and missing fields, wrong version, unknown statuses, malformed nested data, null results at first rejection, incompatible scope and a missing optional field. Test zero and false separately.
4. Save the original cases and observed snapshots, actions and messages separately from the candidate's tests. Include a negative control that passes the whole wrapper as previous data, changes retained metadata or discards an error write. Verify the checks fail.
5. Inventory all writers and consumers, including downloads, browser persistence and other pages. Specify deployment order, supported versions, handling of cached old records and rollback. Never switch an existing flat consumer silently. If only captured fixtures or doubles are available, report real publication and integration as unverified.

[Reference code](example/store_contract.py) supplies transport checks and event construction without Dash. The application supplies result and metadata validation. The reference intentionally does not choose a legacy migration policy or alter business formulas.
