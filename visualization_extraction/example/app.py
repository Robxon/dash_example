"""Run with python app.py or python app.py --original."""
import sys
from dash import Dash, dash_table, dcc, html


def create_app(original=False, *, grouped=False, events=False):
    app = Dash(__name__)
    app.title = "Weekly orders"
    app.layout = html.Main([
        html.H1("Weekly orders", style={"marginBottom": "8px"}),
        html.P("Change the forecast horizon or the number of extra deliveries per week."),
        html.Div([
            html.Div([
                html.Strong("Horizon"),
                dcc.RadioItems(id="horizon", options=[
                    {"label": "2 weeks", "value": 2}, {"label": "10 weeks", "value": 10}
                ], value=2, inline=True, labelStyle={"marginRight": "14px"}),
            ]),
            html.Div([
                html.Strong("Extra deliveries"),
                dcc.RadioItems(id="extra", options=[
                    {"label": "None", "value": 0}, {"label": "+25", "value": 25}
                ] + ([{"label": "Invalid A", "value": -1},
                      {"label": "Invalid B", "value": -2}] if events else []), value=0, inline=True, labelStyle={"marginRight": "14px"}),
            ]),
        ], style={"display": "flex", "gap": "24px", "flexWrap": "wrap"}),
        dcc.Store(id="results-store"),
        html.Div(id="error", role="alert", style={"color": "#942D17"}),
        html.H2(id="total", style={"color": "#135E63"}),
        dash_table.DataTable(
            id="orders-table", style_table={"overflowX": "auto"},
            style_cell={"fontFamily": "inherit", "padding": "8px"},
            style_header={"fontWeight": "bold", "backgroundColor": "#E8F4F2"},
        ),
        dcc.Graph(id="orders-plot", config={"displayModeBar": False}),
    ], style={"fontFamily": "system-ui", "color": "#203540", "maxWidth": "900px",
              "margin": "36px auto", "padding": "0 16px"})
    if original:
        from original import register_original
        register_original(app, events=events)
    else:
        from producer import register_producer
        from render_callbacks import register_render_callbacks
        register_producer(app, events=events)
        register_render_callbacks(app, grouped=grouped, events=events)
    return app


if __name__ == "__main__":
    create_app(original="--original" in sys.argv, grouped="--grouped" in sys.argv,
               events="--events" in sys.argv).run(debug=False)
