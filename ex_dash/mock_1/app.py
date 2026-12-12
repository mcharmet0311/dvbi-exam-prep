"""Q4 dashboard template: copy to app.py, fill in the TODOs, run with
uv run python app.py   ->   http://127.0.0.1:8050   (Ctrl+C stops)
"""
import io
from pathlib import Path
 
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dash_table, dcc, html
 
# --- 1. Data ------------------------------------------------------------------
DATA = Path(__file__).resolve().parent.parent / "data"
fact = pd.read_csv(DATA / "departures.csv", parse_dates=["date"])      # TODO file
lookup = pd.read_csv(DATA / "routes.csv")                          # TODO file
KEY = "route_id"                                                   # TODO key
 
df = fact.merge(lookup, on=KEY, how="left")        # left: no fact row may vanish
df["operator"] = df["operator"].fillna("Unknown")  # TODO the task's label
df["route_name"] = df["route_name"].fillna(df[KEY])
df["vessel_class"] = df["vessel_class"].fillna("Unknown")
df["month"] = df["date"].dt.month
assert len(df) == len(fact), "the merge changed the number of rows"
 
GROUP = "operator"                                    # TODO the checklist column
GROUPS = sorted(df[GROUP].unique())
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = 300
 
 
# --- 2. Helpers -----------------------------------------------------------------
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

def cancellation_rate(data: pd.DataFrame) -> float:
    """cancelled departures as a percentage of scheduled departures. Use it wherever you need that number."""
    total=data["scheduled"].sum()
    if total==0:
        return 0
    else:
        return (data["cancelled"].sum()/total)*100
 
 
# --- 3. Layout --------------------------------------------------------------------
app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])
 
controls = dbc.Row([
    dbc.Col([html.Label("Months", className="small text-muted"),
             dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12],
                             marks={i: m for i, m in enumerate(MONTHS, start=1)})],
            md=8),
    dbc.Col([html.Label("Operators", className="small text-muted"),           # TODO
             dcc.Checklist(id="operators-check", options=GROUPS, value=GROUPS,
                           inline=True, inputStyle={"margin": "0 4px 0 10px"})],
            md=4),
], className="g-3 align-items-end")
 
kpis = dbc.Row([
    dbc.Col(kpi_card("Total Passengers", "kpi-1"), md=4),                      # TODO titles
    dbc.Col(kpi_card("Cancellation Rate", "kpi-2"), md=4),
    dbc.Col(kpi_card("Avg. Delay (minutes)", "kpi-3"), md=4)
], className="g-3")
 
section1 = dbc.Card(dbc.CardBody([
    html.H5("Punctuality over the year"),                                                   # TODO
    dcc.Graph(id="s1-graph"),
    html.P("""A line chart of average delay (minutes) by month, one line per
            operator""",
           className="small text-muted"),
]))
 
section2 = dbc.Card(dbc.CardBody([
    html.H5("Route Comparison"),                                                   # TODO
    dcc.RadioItems(id="s2-radio", options=[{"label": " Total", "value": "sum"}, 
    {"label": " Average", "value": "mean"}], value="sum", inline=True),
    dcc.Graph(id="s2-graph"),
    html.P("Shows either the total or the average passengers per route coloured by the vessel class",
     className="small text-muted"),
    dash_table.DataTable(id="s2-table", page_size=5,
                         style_cell={"textAlign": "left"}),
]))
 
app.layout = dbc.Container([
    html.H3("FjordFerry A/S Operations Monitor", className="my-3"),
    dcc.Store(id="filtered"),
    controls,
    html.Hr(),
    kpis,
    dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)], className="g-3 mt-1"),
], fluid=True)
 
 
# --- 4. Callbacks -----------------------------------------------------------------
@callback(Output("filtered", "data"),
          Input("month-slider", "value"), Input("operators-check", "value"))
def filter_data(months, operators):
    mask = (df["month"].between(months[0], months[1])
            & df[GROUP].isin(operators or []))
    return to_store(df[mask])
 
 
@callback(Output("kpi-1", "children"), Output("kpi-2", "children"),
          Output("kpi-3", "children"),
          Input("filtered", "data"))
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–"
    return (f"{d['passengers'].sum():,.0f}",                                     # TODO
            f"{cancellation_rate(d):,.1f} %",
            f"{d['avg_delay_min'].mean():,.1f}")
 
 
@callback(Output("s1-graph", "figure"),
          Input("filtered", "data"))
def update_section1(stored):
    d = from_store(stored)
    if d.empty:
        return empty_fig()
    by_month = d.groupby(["month", GROUP], as_index=False)["avg_delay_min"].mean()    # TODO
    fig = px.line(by_month, x="month", y="avg_delay_min", color=GROUP
    ,labels={"month": "Month", "avg_delay_min": "Avg. Delay", "operator": "Operator"})
    fig.update_xaxes(tickvals=list(range(1, 13)), ticktext=MONTHS)
    return fig.update_layout(height=HEIGHT, margin={"t": 20})
 
 
@callback(Output("s2-graph", "figure"),
          Input("filtered", "data"), Input("s2-radio", "value"))
def update_section2(stored, selection):
    d = from_store(stored)
    if d.empty:
        return empty_fig()
    if selection=="sum":
        df = d.groupby(["route_name","vessel_class"],as_index=False)["passengers"].sum().sort_values("passengers",ascending= False)
    else:
        df = d.groupby(["route_name","vessel_class"],as_index=False)["passengers"].mean().sort_values("passengers",ascending= False)
    fig = px.bar(df, x="route_name", y="passengers", color="vessel_class"
    ,labels={"route_name": "", "passengers": "Passengers", "vessel_class": "Vessel Class"})       # TODO
    fig.update_layout(height=HEIGHT, margin={"t": 20},yaxis={"categoryorder": "total ascending"})
    return fig
 
 
if __name__ == "__main__":
    app.run(debug=True)
