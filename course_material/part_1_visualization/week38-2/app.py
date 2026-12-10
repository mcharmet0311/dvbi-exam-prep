"""Sales Explorer — a Dash demo app.

A multi-INPUT filter callback writes a dcc.Store; a multi-OUTPUT callback and
two chart callbacks each READ it.

Run it from this folder:

    uv run python app.py

then open http://127.0.0.1:8050 (Ctrl-C to stop). Try clearing all regions or
all products — nothing should crash.
"""
import io

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "datasets"

# --- data -------------------------------------------------------------------
sales = pd.read_csv(DATA_DIR / "sales.csv", parse_dates=["date"])
regions = sorted(sales["region"].unique())
products = sorted(sales["product"].unique())
METRICS = {"revenue_kdkk": "Revenue (kDKK)", "units": "Units"}


def df_to_store(df):
    """DataFrame -> JSON string for dcc.Store."""
    return df.to_json(orient="split", date_format="iso")


def df_from_store(data):
    """What dcc.Store gives back -> DataFrame (with date re-parsed)."""
    df = pd.read_json(io.StringIO(data), orient="split")
    df["date"] = pd.to_datetime(df["date"])
    return df


# --- app ---------------------------------------------------------------------
app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])


def kpi_card(title, value_id):
    """A reusable KPI card."""
    return dbc.Card(
        dbc.CardBody([html.Div(title, className="text-muted"),
                      html.H3(id=value_id, className="mb-0")])
    )


# --- layout (given) ----------------------------------------------------------
controls = dbc.Card(dbc.CardBody([
    html.Label("Regions"),
    dcc.Dropdown(id="region-dd", options=[{"label": r, "value": r} for r in regions],
                 value=regions, multi=True),
    html.Label("Products", className="mt-3"),
    dcc.Checklist(id="product-check",
                  options=[{"label": " " + p, "value": p} for p in products],
                  value=products),
    html.Label("Metric", className="mt-3"),
    dcc.RadioItems(id="metric-radio",
                   options=[{"label": " " + lbl, "value": col} for col, lbl in METRICS.items()],
                   value="revenue_kdkk"),
]))

app.layout = dbc.Container([
    html.H2("Sales Explorer", className="my-3"),
    dcc.Store(id="filtered"),   # shared state: written once, read by several callbacks
    dbc.Row([
        dbc.Col(controls, md=3),
        dbc.Col([
            dbc.Row([
                dbc.Col(kpi_card("Total", "kpi-total"), md=4),
                dbc.Col(kpi_card("Avg / day", "kpi-avg"), md=4),
                dbc.Col(kpi_card("Top region", "kpi-top"), md=4),
            ], className="mb-3 g-3"),
            dcc.Graph(id="line-graph"),
            dcc.Graph(id="bar-graph"),
        ], md=9),
    ], className="g-3"),
], fluid=True)


# --- callback 1: multi-INPUT filter -> WRITES the store --------------------
@callback(
    Output("filtered", "data"),
    Input("region-dd", "value"),
    Input("product-check", "value"),
)
def filter_data(sel_regions, sel_products):
    # empty-selection guard: an emptied multi-select must not crash downstream
    sel_regions = sel_regions or []
    sel_products = sel_products or []
    d = sales.loc[sales["region"].isin(sel_regions) & sales["product"].isin(sel_products)]
    return df_to_store(d)


# --- callback 2: multi-OUTPUT KPI row, READS the store ---------------------
@callback(
    Output("kpi-total", "children"),
    Output("kpi-avg", "children"),
    Output("kpi-top", "children"),
    Input("filtered", "data"),
    Input("metric-radio", "value"),
)
def render_kpis(data, metric):
    d = df_from_store(data)
    if d.empty:
        return "–", "–", "–"
    unit = "kDKK" if metric == "revenue_kdkk" else "units"
    total = d[metric].sum()
    avg = d.groupby("date")[metric].sum().mean()
    top = d.groupby("region")[metric].sum().idxmax()
    return f"{total:,.0f} {unit}", f"{avg:,.0f} {unit}", top


# --- callback 3: line chart, READS the store -------------------------------
@callback(
    Output("line-graph", "figure"),
    Input("filtered", "data"),
    Input("metric-radio", "value"),
)
def render_line(data, metric):
    d = df_from_store(data)
    label = METRICS[metric]
    if d.empty:
        return px.line(title="No data for this selection")
    daily = d.groupby(["date", "region"], as_index=False)[metric].sum()
    return px.line(daily, x="date", y=metric, color="region", title=f"{label} over time")


# --- callback 4: bar chart, READS the same store ---------------------------
@callback(
    Output("bar-graph", "figure"),
    Input("filtered", "data"),
    Input("metric-radio", "value"),
)
def render_bar(data, metric):
    d = df_from_store(data)
    label = METRICS[metric]
    if d.empty:
        return px.bar(title="No data for this selection")
    by_region = d.groupby("region", as_index=False)[metric].sum()
    return px.bar(by_region.sort_values(metric), x=metric, y="region", orientation="h",
                  title=f"{label} by region")


if __name__ == "__main__":
    app.run(debug=True)
