"""Regional Sales Explorer — the w38-1 demo app (complete).

The minimal Dash app the lecture builds up: a layout (html + dcc + dash-bootstrap-
components, including a static KPI stat row built with a Card helper function)
and ONE callback wiring a dropdown to a chart.

Run it from the course environment:

    uv run --project ../../../project python app.py

then open the URL it prints (http://127.0.0.1:8050). Stop it with Ctrl-C.
"""
from pathlib import Path

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html

# --- data -----------------------------------------------------------------
DATA = Path(__file__).resolve().parents[1] / "datasets" / "sales.csv"
sales = pd.read_csv(DATA, parse_dates=["date"])
regions = sorted(sales["region"].unique())

# --- app ------------------------------------------------------------------
# external_stylesheets pulls in Bootstrap so dbc components are styled.
# (Swap BOOTSTRAP for e.g. dbc.themes.FLATLY to restyle the whole app for free.)
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])


def kpi_card(title, value):
    """A reusable KPI card: a label + a big number. The recurring dbc.Card pattern."""
    return dbc.Card(
        dbc.CardBody(
            [
                html.Div(title, className="text-muted"),
                html.H3(value, className="mb-0"),
            ]
        )
    )


# Headline KPIs, computed ONCE at startup — not reactive yet.
_total_rev = sales["revenue_kdkk"].sum()
_total_units = int(sales["units"].sum())
_avg_daily = sales.groupby("date")["revenue_kdkk"].sum().mean()

# --- layout ---------------------------------------------------------------
# The layout is a TREE of components. dbc.Container/Row/Col give a responsive
# 12-column grid (md= widths, stacking on narrow screens); dcc.Dropdown and
# dcc.Graph are the interactive pieces.
app.layout = dbc.Container(
    [
        html.H2("Regional Sales Explorer", className="my-3"),
        dbc.Row(
            [
                dbc.Col(kpi_card("Total revenue", f"{_total_rev:,.0f} kDKK"), md=4),
                dbc.Col(kpi_card("Total units", f"{_total_units:,}"), md=4),
                dbc.Col(kpi_card("Avg revenue / day", f"{_avg_daily:,.0f} kDKK"), md=4),
            ],
            className="mb-3 g-3",
        ),
        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.Label("Region"),
                                dcc.Dropdown(
                                    id="region-dd",
                                    options=[{"label": r, "value": r} for r in regions],
                                    value=regions[0],
                                    clearable=False,
                                ),
                            ]
                        )
                    ),
                    width=3,
                ),
                dbc.Col(dcc.Graph(id="revenue-graph"), width=9),
            ]
        ),
    ],
    fluid=True,
)


# --- callback -------------------------------------------------------------
# @callback wires inputs to outputs. Read it as: "when region-dd's `value`
# changes, call this function and put what it RETURNS into revenue-graph's
# `figure`." Dash calls the function for you — you never call it yourself.
@callback(
    Output("revenue-graph", "figure"),
    Input("region-dd", "value"),
)
def update_graph(region):
    """Return a daily-revenue line chart for the chosen region."""
    d = sales.loc[sales["region"] == region]
    daily = d.groupby("date", as_index=False)["revenue_kdkk"].sum()
    fig = px.line(
        daily,
        x="date", y="revenue_kdkk",
        title=f"Daily revenue — {region}",
        labels={"revenue_kdkk": "Revenue (kDKK)", "date": ""},
    )
    return fig


if __name__ == "__main__":
    app.run(debug=True)   # debug=True → hot reload + in-browser error overlay
