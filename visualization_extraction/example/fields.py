"""Schema checks shared by the demo producer and readers. No Dash imports."""


def valid_result(results, metadata):
    first = results.get("W1")
    if not isinstance(first, dict):
        return False
    n = first.get("weeks")
    if type(n) is not int or n not in (2, 10):
        return False
    keys = [f"W{i}" for i in range(1, n + 1)]
    if set(keys) != set(results) or metadata != {"column_order": keys}:
        return False
    for key in keys:
        fields = {"pickup", "delivery", "total"}
        if key == "W1":
            fields.update(("weeks", "run_total"))
        if set(results[key]) != fields or any(type(v) is not int for v in results[key].values()):
            return False
    return True
