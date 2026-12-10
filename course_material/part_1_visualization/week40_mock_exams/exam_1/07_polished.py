"""Step 7: the polished version (same logic as step 6, nicer to read and to look at).

This is the examinator's reference solution, copied here with the data path adjusted.
Run: uv run 07_polished.py
"""
import io

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "datasets"

# --- data: fact table + lookup table, merged once at start-up ---------------------------
departures = pd.read_csv(DATA_DIR / "departures.csv", parse_dates=["date"])
routes = pd.read_csv(DATA_DIR / "routes.csv")

# how="left": keep every departure row, even route R7 which is missing from the lookup table.
# (how="inner" would silently drop R7 and understate every total.)
df = departures.merge(routes, on="route_id", how="left")
df["operator"] = df["operator"].fillna("Unknown")
df["route_name"] = df["route_name"].fillna(df["route_id"])
df["vessel_class"] = df["vessel_class"].fillna("Unknown")
df["month"] = df["date"].dt.month

# NEW: fixed colours per category, so an operator or class keeps its colour whatever the filter.
OPERATORS = sorted(df["operator"].unique())
MONTH_MARKS = {1: "Jan", 3: "Mar", 5: "May", 7: "Jul", 9: "Sep", 11: "Nov", 12: "Dec"}
CHART_HEIGHT = 300
OPERATOR_COLOURS = {"FjordFerry": "#1f77b4", "Kattegat Lines": "#ff7f0e",
                    "Samsoe Sund": "#2ca02c", "Unknown": "#8c8c8c"}
CLASS_COLOURS = {"Catamaran": "#1f77b4", "RoPax": "#ff7f0e",
                 "Conventional": "#2ca02c", "Unknown": "#8c8c8c"}


# dcc.Store only holds JSON, not a DataFrame — round-trip through a JSON string.
def df_to_store(data: pd.DataFrame) -> str:
    return data.to_json(orient="split", date_format="iso")


def df_from_store(stored: str) -> pd.DataFrame:
    data = pd.read_json(io.StringIO(stored), orient="split")
    data["date"] = pd.to_datetime(data["date"])
    return data


# NEW: one shared "declutter" function, so both charts look alike (Knaflic: remove clutter).
def style_chart(fig, zero_baseline=False):
    """Shared declutter pass: no vertical gridlines, faint horizontal ones, legend below."""
    fig.update_layout(height=CHART_HEIGHT, margin={"l": 40, "r": 10, "t": 40, "b": 30},
                      plot_bgcolor="white", paper_bgcolor="white",
                      legend={"orientation": "h", "y": -0.3, "title": None})
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#eee", zeroline=False,
                     rangemode="tozero" if zero_baseline else "normal")
    return fig


def cancellation_rate(data: pd.DataFrame) -> float:
    """Cancelled departures as a percentage of scheduled departures (ratio of sums)."""
    return data["cancelled"].sum() / data["scheduled"].sum() * 100


app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])


# NEW: layout built from small named pieces (card helper, controls row, KPI row, sections).
def kpi_card(title, value_id):
    return dbc.Card(dbc.CardBody([html.Div(title, className="text-muted small"),
                                  html.H5(id=value_id, className="mb-0")]))


shared_controls = dbc.Row([
    dbc.Col([
        html.Label("Months", className="small text-muted mb-0"),
        dcc.RangeSlider(id="month-range", min=1, max=12, step=1, value=[1, 12],
                        marks=MONTH_MARKS, allowCross=False),
    ], md=7),
    dbc.Col([
        html.Label("Operators", className="small text-muted mb-0"),
        dcc.Checklist(id="operator-check",
                      options=[{"label": " " + o, "value": o} for o in OPERATORS],
                      value=OPERATORS, inline=True, className="small"),
    ], md=5),
], className="align-items-end g-3")

kpi_row = dbc.Row([
    dbc.Col(kpi_card("Passengers carried", "kpi-passengers"), md=4),
    dbc.Col(kpi_card("Cancellation rate", "kpi-cancel"), md=4),
    dbc.Col(kpi_card("Average delay", "kpi-delay"), md=4),
], className="g-3")

section1 = dbc.Card(dbc.CardBody([
    html.Strong("Punctuality over the year"),
    dcc.Graph(id="s1-graph", config={"displayModeBar": False}),
    html.P("One line per operator, one point per month. Higher means worse: more minutes late.", className="small text-muted mb-0"),
]))

section2 = dbc.Card(dbc.CardBody([
    html.Strong("Route comparison"),
    dcc.RadioItems(id="s2-agg",
                   options=[{"label": " Total", "value": "sum"},
                            {"label": " Per route-day", "value": "mean"}],
                   value="sum", inline=True, className="small my-2"),
    dcc.Graph(id="s2-graph", config={"displayModeBar": False}),
    html.P("One bar per route, longest at the top, coloured by vessel class. Bars start at "
           "zero, so bar length compares routes fairly.", className="small text-muted mb-0"),
]))

app.layout = dbc.Container([
    html.H4("FjordFerry A/S - Operations Monitor", className="my-2"),
    dcc.Store(id="filtered"),   # shared-controls result, read by KPIs and every section
    shared_controls,
    html.Hr(className="my-2"),
    kpi_row,
    html.Div(className="my-2"),
    dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)],
            className="g-3"),
], fluid=True)


# --- the one filter callback: shared controls -> Store ----------------------------------
@callback(Output("filtered", "data"),
          Input("month-range", "value"),
          Input("operator-check", "value"))
def filter_data(month_range, operators):
    operators = operators or []
    lo, hi = month_range
    d = df.loc[(df["month"] >= lo) & (df["month"] <= hi) & (df["operator"].isin(operators))]
    return df_to_store(d)


# --- KPI row -----------------------------------------------------------------------------
@callback(Output("kpi-passengers", "children"),
          Output("kpi-cancel", "children"),
          Output("kpi-delay", "children"),
          Input("filtered", "data"))
def render_kpis(stored):
    d = df_from_store(stored)
    cancel_rate = cancellation_rate(d)
    return f"{d['passengers'].sum():,.0f}", f"{cancel_rate:.1f} %", f"{d['avg_delay_min'].mean():.1f} min"


# --- Section 1 ---------------------------------------------------------------------------
@callback(Output("s1-graph", "figure"),
          Input("filtered", "data"))
def render_section1(stored):
    d = df_from_store(stored)
    monthly = d.groupby(["month", "operator"], as_index=False).agg(
        delay=("avg_delay_min", "mean"))
    fig = px.line(monthly, x="month", y="delay", color="operator", markers=True,
                  color_discrete_map=OPERATOR_COLOURS,
                  labels={"delay": "Average delay (min)", "month": "Month"},
                  title="Average delay (min) by month")
    return style_chart(fig, zero_baseline=True)


# --- Section 2 ---------------------------------------------------------------------------
@callback(Output("s2-graph", "figure"),
          Input("filtered", "data"),
          Input("s2-agg", "value"))
def render_section2(stored, agg):
    d = df_from_store(stored)
    per_route = (d.groupby(["route_name", "vessel_class"], as_index=False)["passengers"]
                 .agg(agg).sort_values("passengers"))
    label = "Passengers" + (" (total)" if agg == "sum" else " (per route-day)")
    fig = px.bar(per_route, x="passengers", y="route_name", color="vessel_class", orientation="h",
                 color_discrete_map=CLASS_COLOURS, labels={"passengers": label, "route_name": ""},
                 title=label + " by route")
    return style_chart(fig, zero_baseline=True)


if __name__ == "__main__":
    app.run(debug=True)
