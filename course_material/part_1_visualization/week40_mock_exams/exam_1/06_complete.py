"""Step 6: captions = complete app. Run: uv run 06_complete.py"""
import io

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "datasets"

departures = pd.read_csv(DATA_DIR / "departures.csv", parse_dates=["date"])
routes = pd.read_csv(DATA_DIR / "routes.csv")
df = departures.merge(routes, on="route_id", how="left")
df["operator"] = df["operator"].fillna("Unknown")
df["route_name"] = df["route_name"].fillna(df["route_id"])
df["vessel_class"] = df["vessel_class"].fillna("Unknown")
df["month"] = df["date"].dt.month


def cancellation_rate(data: pd.DataFrame) -> float:
    """Cancelled departures as a percentage of scheduled departures."""
    return data["cancelled"].sum() / data["scheduled"].sum() * 100


OPERATORS = sorted(df["operator"].unique())

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

app.layout = dbc.Container([
    html.H4("FjordFerry A/S - Operations Monitor"),
    dcc.Store(id="filtered"),
    dbc.Row([
        dbc.Col(dcc.RangeSlider(id="month-range", min=1, max=12, step=1, value=[1, 12],
                                marks={m: str(m) for m in range(1, 13)}), md=7),
        dbc.Col(dcc.Checklist(id="operator-check", options=OPERATORS, value=OPERATORS,
                              inline=True), md=5),
    ]),
    dbc.Row([
        dbc.Col(html.H5(id="kpi-passengers"), md=4),
        dbc.Col(html.H5(id="kpi-cancel"), md=4),
        dbc.Col(html.H5(id="kpi-delay"), md=4),
    ]),
    dbc.Row([
        dbc.Col([
            dcc.Graph(id="s1-graph"),
            # NEW: caption under the chart: says what one line/point means and which direction is bad.
            html.P("One line per operator, one point per month. Higher is worse: more minutes late, or more sailings cancelled."),
        ], md=6),
        dbc.Col([
            dcc.RadioItems(id="s2-agg", options={"sum": "Total", "mean": "Per route-day"},
                           value="sum", inline=True),
            dcc.Graph(id="s2-graph"),
            # NEW: caption under the chart: says what one bar means and why zero-based bars compare fairly.
            html.P("One bar per route, coloured by vessel class. Bars start at zero, so length compares routes fairly."),
        ], md=6),
    ]),
], fluid=True)


# dcc.Store holds JSON only, so the DataFrame is converted to a string here and parsed back in readers.
def from_store(stored):
    return pd.read_json(io.StringIO(stored), orient="split")


# the ONE filter callback. Boolean masks need brackets around each comparison.
@callback(Output("filtered", "data"),
          Input("month-range", "value"),
          Input("operator-check", "value"))
def filter_data(month_range, operators):
    low, high = month_range
    mask = (df["month"] >= low) & (df["month"] <= high) & (df["operator"].isin(operators))
    return df[mask].to_json(orient="split", date_format="iso")


# KPIs read the Store, never the raw controls.
@callback(Output("kpi-passengers", "children"),
          Output("kpi-cancel", "children"),
          Output("kpi-delay", "children"),
          Input("filtered", "data"))
def show_kpis(stored):
    data = from_store(stored)
    return (f"Passengers: {data['passengers'].sum():,.0f}",
            f"Cancellation rate: {cancellation_rate(data):.1f} %",
            f"Average delay: {data['avg_delay_min'].mean():.1f} min")


# Section 1 - monthly figures per operator with groupby + named aggregation.
@callback(Output("s1-graph", "figure"),
          Input("filtered", "data"))
def show_section1(stored):
    data = from_store(stored)
    monthly = data.groupby(["month", "operator"], as_index=False).agg(
        delay=("avg_delay_min", "mean"))
    fig = px.line(monthly, x="month", y="delay", color="operator", markers=True)
    fig.update_layout(height=300)
    return fig


# Section 2 - one bar per route, sorted, coloured by vessel class.
@callback(Output("s2-graph", "figure"),
          Input("filtered", "data"),
          Input("s2-agg", "value"))
def show_section2(stored, agg):
    data = from_store(stored)
    per_route = (data.groupby(["route_name", "vessel_class"], as_index=False)["passengers"]
                 .agg(agg).sort_values("passengers"))
    fig = px.bar(per_route, x="passengers", y="route_name", color="vessel_class", orientation="h")
    fig.update_layout(height=300)
    return fig


if __name__ == "__main__":
    app.run(debug=True)
