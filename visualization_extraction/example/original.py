"""Reference implementation for this demonstration only."""
from dash import Input, Output, State, no_update
from charts import orders_chart


def register_original(app, *, events=False):
    @app.callback(
        Output("orders-table", "data"),
        Output("orders-table", "columns"),
        Output("orders-plot", "figure"),
        Output("total", "children"),
        *([Output("error", "children")] if events else []),
        Input("horizon", "value"),
        Input("extra", "value"),
        *([State("results-store", "data")] if events else []),
    )
    def update_orders(horizon, extra, prior=None):
        if horizon not in (2, 10) or extra not in (0, 25):
            retained = (no_update,) * 4
            if events:
                message = "Cannot deliver negative quantities." if extra == -1 else "Choose 0 or 25."
                return retained + (message,)
            return retained

        rows = [{"channel": "Pickup"}, {"channel": "Delivery"}, {"channel": "Total"}]
        columns = [{"id": "channel", "name": "Channel", "type": "text"}]
        weekly = []
        total = 0
        for i in range(1, horizon + 1):
            label = f"W{i}"
            key = f"w{i}"
            pickup = 55 + i * 6
            delivery = 42 + (i % 3) * 11 + extra
            rows[0][key] = pickup
            rows[1][key] = delivery
            rows[2][key] = pickup + delivery
            total += rows[2][key]
            columns.append({"id": key, "name": label, "type": "numeric"})
            weekly.append({"week": label, "pickup": pickup, "delivery": delivery})

        values = rows, columns, orders_chart(weekly), f"{total:,} orders"
        return values + (("",) if events else ())
