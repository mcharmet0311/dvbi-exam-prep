"""Step 7: the polished version (same logic as step 6, nicer to read and to look at).

The examinator's reference solution, copied here with the data path adjusted.
Extras over step 6: shared chart styling, fixed colours, small layout helpers, titles and labels.Run: uv run 07_polished.py
"""
import io

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dash_table, dcc, html
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "datasets"

# --- data: fact table + lookup table, merged once ------------------------------
ops = pd.read_csv(DATA_DIR / "site_ops.csv", parse_dates=["date"])
sites = pd.read_csv(DATA_DIR / "sites.csv")

# how="left": GG-09 has operations rows but no lookup row; an inner merge would silently drop it.
df_all = ops.merge(sites, on="site_id", how="left")
df_all["site_name"] = df_all["site_name"].fillna("Unregistered (GG-09)")
df_all["region"] = df_all["region"].fillna("Unregistered")


def add_margin(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df with margin_dkk (discharge revenue minus charging cost)."""
    return df.assign(margin_dkk=df["discharged_mwh"] * df["discharge_price_dkk_mwh"]
                     - df["charged_mwh"] * df["charge_price_dkk_mwh"])


df_all = add_margin(df_all)
df_all["month"] = df_all["date"].dt.month

REGIONS = ["Jutland", "Funen", "Zealand", "Unregistered"]
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
CHART_HEIGHT = 300
REGION_COLOURS = {"Jutland": "#1f77b4", "Funen": "#ff7f0e", "Zealand": "#2ca02c", "Unregistered": "#7f7f7f"}


def df_to_store(df: pd.DataFrame) -> str:
    return df.to_json(orient="split", date_format="iso")


def df_from_store(data: str) -> pd.DataFrame:
    df = pd.read_json(io.StringIO(data), orient="split")
    df["date"] = pd.to_datetime(df["date"])
    return df


def style_chart(fig, zero_baseline=False):
    fig.update_layout(height=CHART_HEIGHT, margin={"l": 40, "r": 10, "t": 40, "b": 30},
                      plot_bgcolor="white", paper_bgcolor="white",
                      legend={"orientation": "h", "y": -0.25, "title": None})
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#eee", zeroline=False, rangemode="tozero" if zero_baseline else "normal")
    return fig


app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])


def kpi_card(title, value_id):
    return dbc.Card(dbc.CardBody([html.Div(title, className="text-muted small"),
                                  html.H5(id=value_id, className="mb-0")]))


shared_controls = dbc.Row([
    dbc.Col([
        html.Label("Months", className="small text-muted mb-0"),
        dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12],
                        marks={i + 1: m for i, m in enumerate(MONTH_NAMES)}),
    ], md=7),
    dbc.Col([
        html.Label("Regions", className="small text-muted mb-0"),
        dcc.Checklist(id="region-check", options=REGIONS, value=REGIONS, inline=True),
    ], md=5),
], className="align-items-end g-3")

kpi_row = dbc.Row([
    dbc.Col(kpi_card("Energy discharged (MWh)", "kpi-discharged"), md=3),
    dbc.Col(kpi_card("Trading margin (DKK)", "kpi-margin"), md=3),
    dbc.Col(kpi_card("Mean availability", "kpi-avail"), md=3),
    dbc.Col(kpi_card("Total alarms", "kpi-alarms"), md=3),
], className="g-3")

section1 = dbc.Card(dbc.CardBody([
    dcc.Checklist(id="s1-weekly", options=[{"label": " Weekly totals", "value": "weekly"}], value=[]),
    dcc.Graph(id="s1-graph", config={"displayModeBar": False}),
    html.P("Total energy discharged per region over time (summed across the sites in that region). "
           "Each line is a region; higher means more energy that day or week.",
           className="small text-muted mb-0"),
]))

section2 = dbc.Card(dbc.CardBody([
    dcc.Checklist(id="s2-points", options=[{"label": " Split by region", "value": "split"}], value=[]),
    dcc.Graph(id="s2-graph", config={"displayModeBar": False}),
    html.P("Each bar counts site-days whose availability falls in that range, so tall bars are typical days "
           "and short bars far out to one side are unusual days. Tick the box to split by region.", className="small text-muted mb-2"),
    dash_table.DataTable(id="s2-table", style_cell={"textAlign": "left", "fontSize": 13},
                         style_as_list_view=True),
]))

app.layout = dbc.Container([
    html.H4("GreenGrid -- Battery Storage Monitor", className="my-2"),
    dcc.Store(id="filtered"),
    shared_controls,
    html.Hr(className="my-2"),
    kpi_row,
    html.Div(className="my-2"),
    dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)], className="g-3"),
], fluid=True)


@callback(Output("filtered", "data"), Input("month-slider", "value"), Input("region-check", "value"))
def filter_data(month_range, regions):
    regions = regions or []
    lo, hi = month_range
    d = df_all.loc[df_all["region"].isin(regions) & df_all["month"].between(lo, hi)]
    return df_to_store(d)


@callback(Output("kpi-discharged", "children"), Output("kpi-margin", "children"),
          Output("kpi-avail", "children"), Output("kpi-alarms", "children"),
          Input("filtered", "data"))
def render_kpis(data):
    d = df_from_store(data)
    return (f"{d['discharged_mwh'].sum():,.0f}", f"{d['margin_dkk'].sum():,.0f}",
            f"{d['availability_pct'].mean():.1f} %", f"{d['alarms'].sum():,.0f}")


@callback(Output("s1-graph", "figure"), Input("filtered", "data"), Input("s1-weekly", "value"))
def render_section1(data, weekly):
    d = df_from_store(data)
    weekly = "weekly" in weekly
    freq = "W" if weekly else "D"
    agg = d.groupby([pd.Grouper(key="date", freq=freq), "region"], as_index=False)["discharged_mwh"].sum()
    fig = px.line(agg, x="date", y="discharged_mwh", color="region", color_discrete_map=REGION_COLOURS,
                  labels={"discharged_mwh": "Discharged (MWh)", "date": ""},
                  title=f"Energy discharged by region ({'weekly' if weekly else 'daily'})")
    return style_chart(fig, zero_baseline=True)


@callback(Output("s2-graph", "figure"), Output("s2-table", "data"), Output("s2-table", "columns"),
          Input("filtered", "data"), Input("s2-points", "value"))
def render_section2(data, split):
    d = df_from_store(data)
    split = "split" in split
    fig = px.histogram(d, x="availability_pct", nbins=30, color="region" if split else None,
                       color_discrete_map=REGION_COLOURS, barmode="stack",
                       labels={"availability_pct": "Availability (%)"},
                       title="Distribution of availability across site-days")
    style_chart(fig)
    top = (d.groupby("site_name", as_index=False)
             .agg(total_alarms=("alarms", "sum"), mean_availability=("availability_pct", "mean"))
             .sort_values("total_alarms", ascending=False).head(3))
    top["mean_availability"] = top["mean_availability"].round(1)
    columns = [{"name": c, "id": c} for c in top.columns]
    return fig, top.to_dict("records"), columns


if __name__ == "__main__":
    app.run(debug=True)
