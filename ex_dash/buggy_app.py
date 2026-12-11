"""Exercise 8: this app has 7 bugs. Run it with  uv run python buggy_app.py  -> http://127.0.0.1:8051"""
import io
from pathlib import Path

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html

DATA = Path(__file__).resolve().parent / "data"
visits = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])
centers = pd.read_csv(DATA / "centers.csv")
df = visits.merge(centers, on="center_id", how="left")
df["region"] = df["region"].fillna("Unregistered")
df["format"] = df["format"].fillna("Unknown")
df["center_name"] = df["center_name"].fillna(df["center_id"])
df["month"] = df["date"].dt.month
REGIONS = ["Central", "North", "South", "Unregistered"]

def from_store(stored: str) -> pd.DataFrame:
    """JSON text from dcc.Store -> DataFrame, with the dates parsed again."""
    data = pd.read_json(io.StringIO(stored), orient="split")
    data["date"] = pd.to_datetime(data["date"])
    return data

def to_store(data: pd.DataFrame) -> str:
    """DataFrame -> JSON text for dcc.Store."""
    return data.to_json(orient="split", date_format="iso")


app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])
app.layout = dbc.Container([
    html.H3("FitHub (buggy)", className="my-3"),
    dcc.Store(id="filtered"),
    dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12]),
    dcc.Checklist(id="region-check", options=REGIONS, value=REGIONS, inline=True),
    dbc.Row([
        dbc.Col(html.H4(id="kpi-visits"), md=4),
        dbc.Col(html.H4(id="kpi-revenue"), md=4),
        dbc.Col(html.H4(id="kpi-busiest"), md=4),
    ]),
    dcc.Graph(id="bar"),
], fluid=True)


@callback(Output("filtered", "data"),
          Input("month-slider", "value"), Input("region-check", "value"))
def filter_data(months, regions):
    mask = df["month"].between(months[0], months[1]) & df["region"].isin(regions or [])
    return to_store(df[mask])


@callback(Output("kpi-visits", "children"), Output("kpi-revenue", "children"),
          Output("kpi-busiest", "children"),
          Input("filtered", "data"))
def update_kpis(stored):
    d = from_store(stored)
    busiest = d.groupby("center_name")["visits"].sum().idxmax()
    return f"{d['visits'].sum():,}",f"{d['revenue_dkk'].sum():,}", f"Busiest: {busiest}"


@callback(Output("bar", "figure"), Input("filtered", "data"))
def update_bar(stored):
    d = from_store(stored)
    per_region = d.groupby("region", as_index=False)["visits"].sum()
    return px.bar(per_region, x="region", y="visits").update_layout(height=300)


if __name__ == "__main__":
    app.run(debug=True, port=8051)   # 8051: can run next to app.py
