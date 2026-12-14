"""Optional dash-results/v1 transport. This module has no Dash dependency."""
from copy import deepcopy
from math import isfinite
from uuid import uuid4

SCHEMA = "dash-results/v1"
FIELDS = frozenset({"schema", "status", "error_message", "results", "metadata"})


class InvalidSnapshot(ValueError):
    """Treat malformed prior data separately from user calculation errors."""


def _json(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if type(key) is not str:
                raise InvalidSnapshot("Non-string JSON key")
            _json(child)
    elif type(value) is list:
        for child in value:
            _json(child)
    elif type(value) is float:
        if not isfinite(value):
            raise InvalidSnapshot("Non-finite number")
    elif value is not None and type(value) not in (str, bool, int):
        raise InvalidSnapshot("Unsupported JSON value")


def _results(value, metadata, validate):
    if not isinstance(value, dict) or not isinstance(metadata, dict):
        raise InvalidSnapshot("Expected results and metadata objects")
    for parameters in value.values():
        if not isinstance(parameters, dict) or any(
            isinstance(v, (dict, list)) for v in parameters.values()
        ):
            raise InvalidSnapshot("Expected columns of scalar parameters")
    if validate(value, metadata) is not True:
        raise InvalidSnapshot("Invalid application fields")


def read_event(event, *, validate):
    """Return a checked copy. Validate must be a total predicate for the app."""
    if not isinstance(event, dict) or set(event) not in (FIELDS, FIELDS | {"revision"}):
        raise InvalidSnapshot("Unexpected fields")
    _json(event)
    if event["schema"] != SCHEMA or event["status"] not in ("success", "error"):
        raise InvalidSnapshot("Unsupported version or status")
    if "revision" in event and not (isinstance(event["revision"], str) and event["revision"].strip()):
        raise InvalidSnapshot("Invalid revision")
    message = event["error_message"]
    if event["status"] == "success":
        if message is not None or event["results"] is None:
            raise InvalidSnapshot("Invalid successful event")
    elif not (isinstance(message, str) and message.strip()):
        raise InvalidSnapshot("Expected a display-safe validation message")
    if event["results"] is None:
        if event["metadata"] != {}:
            raise InvalidSnapshot("Metadata without a retained result")
    else:
        _results(event["results"], event["metadata"], validate)
    return deepcopy(event)


def previous_results(value, *, mode, validate):
    """Explicit format selection prevents collisions with real column names."""
    if mode not in ("flat", "events-v1"):
        raise InvalidSnapshot("Select an explicit migration reader")
    if value is None:
        return None
    if mode == "events-v1":
        return read_event(value, validate=validate)["results"]
    _json(value)
    _results(value, {}, validate)
    return deepcopy(value)


def _publish(status, message, results, metadata, validate, revision):
    event = dict(schema=SCHEMA, status=status, error_message=message,
                 results=results, metadata=metadata)
    if revision:
        event["revision"] = uuid4().hex
    return read_event(event, validate=validate)


def success(results, metadata, *, validate, revision=False):
    return _publish("success", None, results, metadata, validate, revision)


def rejection(message, prior, *, validate, revision=False):
    """Prior is a validated events-v1 candidate or None, never a flat record."""
    previous = None if prior is None else read_event(prior, validate=validate)
    return _publish("error", message,
                    None if previous is None else previous["results"],
                    {} if previous is None else previous["metadata"], validate, revision)
