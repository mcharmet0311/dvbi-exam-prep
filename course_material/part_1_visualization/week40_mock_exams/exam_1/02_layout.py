"""Step 2: layout only - shared controls and KPI placeholders. Run: uv run 02_layout.py"""
import dash_bootstrap_components as dbc
import pandas as pd
from dash import Dash, dcc, html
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


# NEW: the operator list comes from the data, so "Unknown" is included automatically.
OPERATORS = sorted(df["operator"].unique())

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

# NEW: shared controls row (month window + operator checklist) and KPI row (placeholders).
app.layout = dbc.Container([
    html.H4("FjordFerry A/S - Operations Monitor"),
    dbc.Row([
        dbc.Col(dcc.RangeSlider(id="month-range", min=1, max=12, step=1, value=[1, 12],
                                marks={m: str(m) for m in range(1, 13)}), md=7),
        dbc.Col(dcc.Checklist(id="operator-check", options=OPERATORS, value=OPERATORS,
                              inline=True), md=5),
    ]),
    dbc.Row([
        dbc.Col(html.H5("Passengers: -", id="kpi-passengers"), md=4),
        dbc.Col(html.H5("Cancellation rate: -", id="kpi-cancel"), md=4),
        dbc.Col(html.H5("Average delay: -", id="kpi-delay"), md=4),
    ]),
], fluid=True)

if __name__ == "__main__":
    app.run(debug=True)
