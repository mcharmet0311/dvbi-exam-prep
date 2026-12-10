"""Step 3: one filter callback writes a Store, KPIs read it. Run: uv run 03_filter_store.py"""
import io

import dash_bootstrap_components as dbc
import pandas as pd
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
], fluid=True)


# NEW: dcc.Store holds JSON only, so the DataFrame is converted to a string here and parsed back in readers.
def from_store(stored):
    return pd.read_json(io.StringIO(stored), orient="split")


# NEW: the ONE filter callback. Boolean masks need brackets around each comparison.
@callback(Output("filtered", "data"),
          Input("month-range", "value"),
          Input("operator-check", "value"))
def filter_data(month_range, operators):
    low, high = month_range
    mask = (df["month"] >= low) & (df["month"] <= high) & (df["operator"].isin(operators))
    return df[mask].to_json(orient="split", date_format="iso")


# NEW: KPIs read the Store, never the raw controls.
@callback(Output("kpi-passengers", "children"),
          Output("kpi-cancel", "children"),
          Output("kpi-delay", "children"),
          Input("filtered", "data"))
def show_kpis(stored):
    data = from_store(stored)
    return (f"Passengers: {data['passengers'].sum():,.0f}",
            f"Cancellation rate: {cancellation_rate(data):.1f} %",
            f"Average delay: {data['avg_delay_min'].mean():.1f} min")


if __name__ == "__main__":
    app.run(debug=True)
