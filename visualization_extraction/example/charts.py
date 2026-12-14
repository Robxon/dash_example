"""The original presentation helper, retained by both versions."""


def orders_chart(weekly):
    return {
        "data": [
            {
                "type": "bar",
                "name": label,
                "x": [record["week"] for record in weekly],
                "y": [record[key] for record in weekly],
                "marker": {"color": color},
                "hovertemplate": "%{x} · " + label + " %{y}<extra></extra>",
            }
            for key, label, color in (
                ("pickup", "Pickup", "#135E63"),
                ("delivery", "Delivery", "#F5AB63"),
            )
        ],
        "layout": {
            "barmode": "stack",
            "xaxis": {"type": "category"},
            "yaxis": {"title": {"text": "Orders"}, "rangemode": "tozero"},
            "legend": {"orientation": "h"},
            "margin": {"l": 60, "t": 24, "r": 18, "b": 30},
            "height": 320,
        },
    }
