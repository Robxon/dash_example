# Worked example — weekly orders

This optional example shows one complete conversion. All inputs are synthetic. For a real conversion, follow the [main instructions](../README.md) using your own files. Do not copy the example's field names into an unrelated project.

## Run locally

Use Python 3.10 or later. From the repository root, create a private environment and run the tests. The example pins Dash 3.4.0 to demonstrate a legacy DataTable. Dash may emit a deprecation warning for this component.

## Select an architecture and store format

| Arguments after `example/app.py` | What runs |
| --- | --- |
| No flags | Flat producer and four separate reader callbacks |
| `--grouped` | Flat producer and one multi-output rendering callback |
| `--events` | Versioned producer and five separate readers, including an alert |
| `--events --grouped` | Versioned producer and one callback for all five UI properties |
| `--original` or `--original --events` | Matching original reference without the readers |

With `--events`, try Invalid A followed by Invalid B, then restore a valid selection. The original numbers remain on screen while the alert changes. A new success clears it. This optional scenario explicitly includes prior-store State on both reference and producer. [store_contract.py](store_contract.py) validates transport fields. [fields.py](fields.py) validates the application schema. The demo uses an in-memory store and a fresh revision per publication. It assumes no persisted error on a cold page.

**PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r example\requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s example -v
.\.venv\Scripts\python.exe example\test_modes.py review\example\property_cases.csv
.\.venv\Scripts\python.exe example\app.py
```

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r example/requirements.txt
.venv/bin/python -m unittest discover -s example -v
.venv/bin/python example/test_modes.py review/example/property_cases.csv
.venv/bin/python example/app.py
```

Open the local address printed by Dash. Stop the server with Ctrl+C. Append the flags above to the final command. The optional CSV export creates a new file and refuses to overwrite an existing one. Choose a new path on repeat runs. [test_modes.py](test_modes.py) covers nine events in each of four combinations, with each property independently scored.

### Optional browser check

From the repository root, use the same activated virtual environment. Install Playwright and its Chromium shell only for browser tests.

```sh
python -m pip install playwright==1.66.0
python -m playwright install --only-shell chromium
python example/browser_check.py review/example/browser.json
```

This script runs three isolated localhost apps for the versioned demo. It compares visible table values, chart text, totals and alerts. It logs callback request counts, uploaded body bytes and time until the expected label and alert appear. It deliberately slows and drops responses to show how the separate and grouped displays recover. A dropped response creates a deliberate network error. These local samples illustrate behavior and do not establish production latency limits.

## Follow one result

[original.py](original.py) calculates weekly orders and returns four original UI properties. [producer.py](producer.py) provides the already extracted calculation and a callback that writes `results-store.data`. For two weeks with no additional deliveries the store contains this snapshot.

```json
{
  "W1": {"pickup": 61, "delivery": 53, "total": 114, "weeks": 2, "run_total": 245},
  "W2": {"pickup": 67, "delivery": 64, "total": 131}
}
```

[render_callbacks.py](render_callbacks.py) contains four property functions and the alert handling for versioned events. [app.py](app.py) selects one registration strategy. [charts.py](charts.py) is the original chart builder used by both versions.

| Original property | Reader | How it uses the snapshot |
| --- | --- | --- |
| `orders-table.data` | `render_rows` | Place pickup, delivery and stored weekly totals in rows with IDs `w1` through `wN`. |
| `orders-table.columns` | `render_columns` | Rebuild text and numeric column descriptors using `W1.weeks`. Preserve the distinction between `W2` and `w2`. |
| `orders-plot.figure` | `render_figure` | Recreate ordered records and call the original `orders_chart` helper. |
| `total.children` | `render_label` | Apply the original thousands separator and suffix to `W1.run_total`. |

Only the producer calculates totals. The readers rely on its guarantee of complete, contiguous weeks. They leave the initial layout untouched until a snapshot exists. An invalid control value causes the original to retain all four properties and the producer to retain its store. This behavior would be insufficient if the original also displayed a new validation message.

## Check the UI by hand

1. Start with two weeks and no extras. Expect three table rows, two numeric columns, two stacked series and the label `245 orders`.
2. Select +25. Expect the label `295 orders` and an increase of 25 only in each delivery and weekly total value.
3. Switch to ten weeks. Check that W10 follows W9 in the table and graph. Check the thousands separator. Switch back quickly and confirm no stale series or columns remain.
4. Repeat in the original app. Compare the table, plot, hover text, label and any transient differences. Report observations separately from the automated checks.

[test_example.py](test_example.py) checks Dash's server registrations and actual HTTP responses, a sequence of state updates, empty startup, reversed delivery order, snapshot integrity and four deliberate output corruptions. The test client dispatches the readers explicitly after a store write. These tests cannot prove actual browser scheduling, visual identity or atomic updates. The independent [review procedure](../REVIEW.md) covers those checks.
