"""Step 3: dcc.Store + one filter callback + live KPIs. Run: uv run 03_store_kpis.py"""
import io

import dash_bootstrap_components as dbc
import pandas as pd
from dash import Dash, Input, Output, callback, dcc, html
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

# Controls: fixed region list so "Unregistered" is always offered.
REGIONS = ["Jutland", "Funen", "Zealand", "Unregistered"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
LABELS = {"discharged_mwh": "Discharged (MWh)", "charged_mwh": "Charged (MWh)", "margin_dkk": "Margin (DKK)",
          "availability_pct": "Availability (%)", "alarms": "Alarms per day", "soc_avg_pct": "State of charge (%)"}


# NEW: a Store only holds JSON; filter_data writes it, this rebuilds the DataFrame (dates come back as text).
def from_store(data):
    """Rebuild the DataFrame (with real dates) from the JSON held in the Store."""
    d = pd.read_json(io.StringIO(data), orient="split")
    d["date"] = pd.to_datetime(d["date"])
    return d

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

app.layout = dbc.Container([
    html.H4("GreenGrid -- Battery Storage Monitor"),
    dcc.Store(id="filtered"),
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


# NEW: ONE filter callback. Boolean mask on month and region, result goes into the Store.
# `regions or []` keeps an empty checklist (None) from crashing.
@callback(Output("filtered", "data"), Input("month-slider", "value"), Input("region-check", "value"))
def filter_data(month_range, regions):
    low, high = month_range
    mask = df["region"].isin(regions or []) & df["month"].between(low, high)
    return df[mask].to_json(orient="split", date_format="iso")


# NEW: KPIs read the Store, not the raw data.
@callback(Output("kpi-discharged", "children"), Output("kpi-margin", "children"),
          Output("kpi-avail", "children"), Output("kpi-alarms", "children"),
          Input("filtered", "data"))
def update_kpis(data):
    d = from_store(data)
    return (f"{d['discharged_mwh'].sum():,.0f}", f"{d['margin_dkk'].sum():,.0f}",
            f"{d['availability_pct'].mean():.1f} %", f"{d['alarms'].sum():,.0f}")


if __name__ == "__main__":
    app.run(debug=True)
