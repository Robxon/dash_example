"""One opt-in producer boundary for an app that already has prior-store State.

In a Dash adapter pass ctx.triggered_id explicitly to publish. The calculation
returns a flat dictionary to Python callers. The demo has no Dash dependency.
"""
from store_contract import InvalidSnapshot, previous_results, rejection, success


def valid_columns(result, metadata):
    return (
        set(result) == {"April"}
        and set(result["April"]) == {"total", "delta"}
        and type(result["April"]["total"]) is int
        and (result["April"]["delta"] is None or type(result["April"]["delta"]) is int)
    )


def valid_event(result, metadata):
    return valid_columns(result, metadata) and metadata == {"column_order": ["April"]}


class InputProblem(ValueError):
    """Only these approved validation messages may be displayed."""


def calculate(quantity, adjustment, last_run, *, triggered_id):
    if type(quantity) is not int:
        raise InputProblem("Enter a whole quantity.")
    if quantity < 0:
        raise InputProblem("Quantity cannot be negative.")
    total = quantity
    if triggered_id == "calculate-button":
        total += adjustment
    delta = None if last_run is None else total - last_run["April"]["total"]
    return {"April": {"total": total, "delta": delta}}


def publish(quantity, adjustment, prior, *, triggered_id, prior_mode="events-v1", revision=True):
    """Demo policy: reject unknown formats and reset history for damaged known records."""
    if prior_mode not in ("flat", "events-v1"):
        raise InvalidSnapshot("Unsupported migration mode")
    retained = prior
    try:
        last_run = previous_results(prior, mode=prior_mode,
                                    validate=valid_event if prior_mode == "events-v1" else valid_columns)
    except InvalidSnapshot:
        # This application explicitly permits discarding untrusted history.
        last_run = retained = None
    if prior_mode == "flat" and last_run is not None:
        retained = success(last_run, {"column_order": ["April"]}, validate=valid_event)
    try:
        result = calculate(quantity, adjustment, last_run, triggered_id=triggered_id)
    except InputProblem as exc:
        return rejection(str(exc), retained, validate=valid_event, revision=revision)
    return success(result, {"column_order": ["April"]}, validate=valid_event, revision=revision)


if __name__ == "__main__":
    import json
    state = None
    for quantity in (10, -1, None, 15):
        state = publish(quantity, 3, state, triggered_id="calculate-button")
        print(json.dumps(state, allow_nan=False))
