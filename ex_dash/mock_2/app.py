import io
from pathlib import Path
 
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dash_table, dcc, html
 
# --- 1. Data ------------------------------------------------------------------
DATA = Path(__file__).resolve().parent.parent / "data"
fact = pd.read_csv(DATA / "site_ops.csv", parse_dates=["date"])      
lookup = pd.read_csv(DATA / "sites.csv")                          
KEY = "site_id"                                                   
 
df = fact.merge(lookup, on=KEY, how="left")        # left: no fact row may vanish
df["region"] = df["region"].fillna("Unregistered")  
df["site_name"] = df["site_name"].fillna(df[KEY])
df["month"] = df["date"].dt.month
assert len(df) == len(fact), "the merge changed the number of rows"
 
GROUP = "region"                                    
GROUPS = sorted(df[GROUP].unique())
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = 300
 
 
# --- 2. Helpers -----------------------------------------------------------------
def add_margin(data: pd.DataFrame) -> pd.DataFrame:
    """Returns the copy of the df with the column margin_dkk"""
    if data.empty:
        return data
    out=data.copy()
    out["margin_dkk"]=out["discharged_mwh"] * out["discharge_price_dkk_mwh"] - out["charged_mwh"] * out["charge_price_dkk_mwh"]
    return data     
 
 
def to_store(data: pd.DataFrame) -> str:
    """DataFrame -> JSON text for dcc.Store."""
    return data.to_json(orient="split", date_format="iso")
 
 
def from_store(stored: str) -> pd.DataFrame:
    """JSON text from dcc.Store -> DataFrame, with the dates parsed again."""
    data = pd.read_json(io.StringIO(stored), orient="split")
    data["date"] = pd.to_datetime(data["date"])
    return data
 
 
def empty_fig(text: str = "No data for this selection"):
    return px.scatter(title=text).update_layout(height=HEIGHT)
 
 
def kpi_card(title: str, value_id: str) -> dbc.Card:
    return dbc.Card(dbc.CardBody([html.Div(title, className="small text-muted"),
                                  html.H4(id=value_id, className="mb-0")]))
 
 
# --- 3. Layout --------------------------------------------------------------------
app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])
 
controls = dbc.Row([
    dbc.Col([html.Label("Months", className="small text-muted"),
             dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12],
                             marks={i: m for i, m in enumerate(MONTHS, start=1)})],
            md=8),
    dbc.Col([html.Label("Regions", className="small text-muted"),           
             dcc.Checklist(id="region-check", options=GROUPS, value=GROUPS,
                           inline=True, inputStyle={"margin": "0 4px 0 10px"})],
            md=4),
], className="g-3 align-items-end")
 
kpis = dbc.Row([
    dbc.Col(kpi_card("Total Energy Discharged (MWH)", "kpi-1"), md=4),                      
    dbc.Col(kpi_card("Total Margin (DKK)", "kpi-2"), md=4),
    dbc.Col(kpi_card("Mean Availability (%)", "kpi-3"), md=4),
], className="g-3")
 
section1 = dbc.Card(dbc.CardBody([
    html.H5("Energy over time"),                                                   
    dcc.Checklist(id="s1-control", value=[],                                
                  options=[{"label": "Weekly totals", "value": "on"}]),
    dcc.Graph(id="s1-graph"),
    html.P("Shows either the weekly or daily totals of the energy discharged over time. The higher the line, the more energy we discharged. The colours represent the regions",
           className="small text-muted"),
]))
 
section2 = dbc.Card(dbc.CardBody([
    html.H5("Site reliability"),                                                   
    dcc.Checklist(id="s2-control", value=[],                                
                  options=[{"label": "Split by region", "value": "on"}]),
    dcc.Graph(id="s2-graph"),
    html.P("The table shows the distribution of availability across all days. If the bars are higher on the right of the chart, we had more availability usually.", className="small text-muted"),
    dash_table.DataTable(id="s2-table", page_size=5,
                         style_cell={"textAlign": "left"}),
]))
 
app.layout = dbc.Container([
    html.H3("GreenGrid Battery Storage Monitor", className="my-3"),
    dcc.Store(id="filtered"),
    controls,
    html.Hr(),
    kpis,
    dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)], className="g-3 mt-1"),
], fluid=True)
 
 
# --- 4. Callbacks -----------------------------------------------------------------
@callback(Output("filtered", "data"),
          Input("month-slider", "value"), Input("region-check", "value"))
def filter_data(months, groups):
    mask = (df["month"].between(months[0], months[1])
            & df[GROUP].isin(groups or []))
    return to_store(df[mask])
 
 
@callback(Output("kpi-1", "children"), Output("kpi-2", "children"),
          Output("kpi-3", "children"),
          Input("filtered", "data"))
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–"
    return (f"{d['discharged_mwh'].sum():,.0f}",                                    
            f"{add_margin(d)['margin_dkk'].sum():,.1f}",
            f"{d['availability_pct'].mean():,.1f}")
 
 
@callback(Output("s1-graph", "figure"),
          Input("filtered", "data"), Input("s1-control", "value"))
def update_section1(stored, choice):
    d = from_store(stored)
    if d.empty:
        return empty_fig()
    if choice:
        by_period =  d.groupby([pd.Grouper(key="date", freq="W"), GROUP],
                    as_index=False)["discharged_mwh"].sum()
    else:
        by_period = d.groupby(["date", GROUP], as_index=False)["discharged_mwh"].sum()    
    fig = px.line(by_period, x="date", y="discharged_mwh", color=GROUP,
    labels={"date": "" , "discharged_mwh": "Discharged (Mwh)", "region": "Region"})
    return fig.update_layout(height=HEIGHT, margin={"t": 20})
 
 
@callback(Output("s2-graph", "figure"), Output("s2-table", "data"),
          Output("s2-table", "columns"),
          Input("filtered", "data"), Input("s2-control", "value"))
def update_section2(stored, toggle):
    d = from_store(stored)
    if d.empty:
        return empty_fig(), [], []
    fig = px.histogram(d, x="availability_pct", color=GROUP if toggle else None,
    labels={"availability_pct": "Availability %", "region": "Region"})       
    top = (d.groupby("site_name", as_index=False)                           
             .agg(total_alarms=("alarms", "sum"),
                  mean_availability=("availability_pct", "mean")).nlargest(3, "total_alarms").round({"mean_availability": 2}))
    columns = [{"name": "Site Name", "id": "site_name"},
    {"name": "Total Alarms", "id": "total_alarms"},
    {"name": "Mean Availability", "id": "mean_availability"}]
    fig.update_layout(height=HEIGHT, margin={"t": 20})
    return fig, top.to_dict("records"), columns
 
 
if __name__ == "__main__":
    app.run(debug=True)
