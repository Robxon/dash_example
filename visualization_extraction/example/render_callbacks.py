"""Independent property functions, one chosen registration strategy."""
from dash import Input, Output, no_update
from charts import orders_chart
from fields import valid_result
from store_contract import read_event, InvalidSnapshot


def _weeks(snapshot):
    return range(1, snapshot["W1"]["weeks"] + 1)


def render_rows(snapshot):
    if snapshot is None:
        return no_update
    rows = [{"channel": "Pickup"}, {"channel": "Delivery"}, {"channel": "Total"}]
    for i in _weeks(snapshot):
        week = snapshot[f"W{i}"]
        key = f"w{i}"
        rows[0][key] = week["pickup"]
        rows[1][key] = week["delivery"]
        rows[2][key] = week["total"]
    return rows


def render_columns(snapshot):
    if snapshot is None:
        return no_update
    columns = [{"id": "channel", "name": "Channel", "type": "text"}]
    for i in _weeks(snapshot):
        columns.append({"id": f"w{i}", "name": f"W{i}", "type": "numeric"})
    return columns


def render_figure(snapshot):
    if snapshot is None:
        return no_update
    weekly = []
    for i in _weeks(snapshot):
        label = f"W{i}"
        week = snapshot[label]
        weekly.append({
            "week": label, "pickup": week["pickup"], "delivery": week["delivery"]
        })
    return orders_chart(weekly)


def render_label(snapshot):
    if snapshot is None:
        return no_update
    return f'{snapshot["W1"]["run_total"]:,} orders'


_PROPERTIES = (
    ("orders-table", "data", render_rows),
    ("orders-table", "columns", render_columns),
    ("orders-plot", "figure", render_figure),
    ("total", "children", render_label),
)


def _decode(value, events):
    if value is None:
        return None, no_update
    if not events:
        return value, no_update
    try:
        event = read_event(value, validate=valid_result)
    except InvalidSnapshot:
        return None, "Invalid stored calculation. Recalculate."
    if event["status"] == "error":
        # In this in-memory live demo, retain the previous UI without rewriting it.
        return None, event["error_message"]
    return event["results"], ""


def register_render_callbacks(app, *, grouped=False, events=False):
    source = Input("results-store", "data")
    targets = [Output(i, p) for i, p, _ in _PROPERTIES]
    if events:
        targets.append(Output("error", "children"))

    if grouped:
        @app.callback(*targets, source)
        def render_together(value):
            snapshot, alert = _decode(value, events)
            values = tuple(fn(snapshot) for _, _, fn in _PROPERTIES)
            return values + ((alert,) if events else ())
        return

    def register_one(out, fn):
        def read(value):
            snapshot, _ = _decode(value, events)
            return fn(snapshot)
        read.__name__ = "read_" + fn.__name__
        app.callback(out, source)(read)

    for target, (_, _, renderer) in zip(targets[:len(_PROPERTIES)], _PROPERTIES, strict=True):
        register_one(target, renderer)
    if events:
        @app.callback(targets[-1], source)
        def render_alert(value):
            return _decode(value, True)[1]
