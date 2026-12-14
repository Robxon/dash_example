"""Existing calculation and store writer supplied to the example."""
from dash import Input, Output, State, no_update
from fields import valid_result
from store_contract import read_event, InvalidSnapshot, rejection, success


def calculate(horizon, extra):
    result = {}
    total = 0
    for i in range(1, horizon + 1):
        pickup = 55 + i * 6
        delivery = 42 + (i % 3) * 11 + extra
        result[f"W{i}"] = {
            "pickup": pickup, "delivery": delivery, "total": pickup + delivery
        }
        total += pickup + delivery
    result["W1"]["weeks"] = horizon
    result["W1"]["run_total"] = total
    return result


def register_producer(app, *, events=False):
    if events:
        @app.callback(
            Output("results-store", "data"),
            Input("horizon", "value"),
            Input("extra", "value"),
            State("results-store", "data"),
        )
        def publish_event(horizon, extra, prior):
            # This demo explicitly permits an empty history after a damaged record.
            if prior is not None:
                try:
                    prior = read_event(prior, validate=valid_result)
                except InvalidSnapshot:
                    prior = None
            if horizon not in (2, 10) or extra not in (0, 25):
                message = "Cannot deliver negative quantities." if extra == -1 else "Choose 0 or 25."
                return rejection(message, prior, validate=valid_result, revision=True)
            result = calculate(horizon, extra)
            return success(result, {"column_order": list(result)}, validate=valid_result, revision=True)
        return

    @app.callback(
        Output("results-store", "data"),
        Input("horizon", "value"),
        Input("extra", "value"),
    )
    def publish(horizon, extra):
        if horizon not in (2, 10) or extra not in (0, 25):
            return no_update
        return calculate(horizon, extra)
