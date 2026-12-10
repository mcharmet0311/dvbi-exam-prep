"""Step 2: layout only: shared controls and KPI placeholders. Run: uv run 02_layout.py"""
import dash_bootstrap_components as dbc
import pandas as pd
from dash import Dash, dcc, html
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "datasets"

ops = pd.read_csv(DATA_DIR / "site_ops.csv", parse_dates=["date"])
sites = pd.read_csv(DATA_DIR / "sites.csv")
df = ops.merge(sites, on="site_id", how="left")
df["site_name"] = df["site_name"].fillna("Unregistered (GG-09)")
df["region"] = df["region"].fillna("Unregistered")


def add_margin(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df with margin_dkk (discharge revenue minus charging cost)."""
    return df.assign(margin_dkk=df["discharged_mwh"] * df["discharge_price_dkk_mwh"]
                     - df["charged_mwh"] * df["charge_price_dkk_mwh"])


df = add_margin(df)
df["month"] = df["date"].dt.month

# NEW: constants for the controls (fixed list, so "Unregistered" is always offered).
REGIONS = ["Jutland", "Funen", "Zealand", "Unregistered"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

# NEW: shared controls, then four KPI boxes that only show "-" for now.
app.layout = dbc.Container([
    html.H4("GreenGrid -- Battery Storage Monitor"),
    dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12],
                    marks={i + 1: m for i, m in enumerate(MONTHS)}),
    dcc.Checklist(id="region-check", options=REGIONS, value=REGIONS, inline=True),
    dbc.Row([
        dbc.Col([html.Div("Energy discharged (MWh)"), html.H5("-", id="kpi-discharged")], md=3),
        dbc.Col([html.Div("Trading margin (DKK)"), html.H5("-", id="kpi-margin")], md=3),
        dbc.Col([html.Div("Mean availability"), html.H5("-", id="kpi-avail")], md=3),
        dbc.Col([html.Div("Total alarms"), html.H5("-", id="kpi-alarms")], md=3),
    ]),
], fluid=True)

if __name__ == "__main__":
    app.run(debug=True)
