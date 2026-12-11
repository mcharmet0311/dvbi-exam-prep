"""Q4 dashboard template: copy to app.py, fill in the TODOs, run with
uv run python app.py   ->   http://127.0.0.1:8050   (Ctrl+C stops)
"""
import io
from pathlib import Path
 
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dash_table, dcc, html, State
 
# --- 1. Data ------------------------------------------------------------------
DATA = Path(__file__).resolve().parent / "data"
fact = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])      # TODO file
lookup = pd.read_csv(DATA / "centers.csv")                          # TODO file
KEY = "center_id"                                                   # TODO key
 
df = fact.merge(lookup, on=KEY, how="left")        # left: no fact row may vanish
df["region"] = df["region"].fillna("Unregistered")  # TODO the task's label
df["format"] = df["format"].fillna("Unknown")
df["center_name"] = df["center_name"].fillna(df[KEY])
df["month"] = df["date"].dt.month
assert len(df) == len(fact), "the merge changed the number of rows"
 
GROUP = "region"                                    # TODO the checklist column
GROUPS = sorted(df[GROUP].unique())
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = 400
 
 
# --- 2. Helpers -----------------------------------------------------------------
def my_metric(data: pd.DataFrame) -> float:
    """TODO: say what it returns. Returns 0.0 for an empty selection."""
    if data.empty:
        return 0.0
    return data["revenue_dkk"].sum() / data["visits"].sum()        # TODO formula
 
 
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
             dcc.DatePickerRange(id="month-slider",start_date="2025-01-01", end_date="2025-12-31")],
            md=6),
    dbc.Col([html.Label("Regions", className="small text-muted"),           # TODO
             dcc.Checklist(id="group-check", options=GROUPS, value=GROUPS,
                           inline=True, inputStyle={"margin": "0 4px 0 10px"})],
            md=4),
    dbc.Col([
             dcc.Button("Apply",id="apply",n_clicks=0)],
            md=2),
], className="g-3 align-items-end")
 
kpis = dbc.Row([
    dbc.Col(kpi_card("Visits", "kpi-1"), md=3),                      # TODO titles
    dbc.Col(kpi_card("Revenue (DKK)", "kpi-2"), md=3),
    dbc.Col(kpi_card("Revenue per visit (DKK)", "kpi-3"), md=3),
    dbc.Col(kpi_card("New Members", "kpi-4"), md=3),
], className="g-3")
 
section1 = dbc.Card(dbc.CardBody([
    html.H5("Visits Over Time"),                                                   # TODO
    dcc.RadioItems(id="s1-control", inline=True, value="month",                 # TODO
                   options=[{"label": "Monthly", "value": "month"},
                            {"label": "Weekly", "value": "week"}],
                   inputStyle={"margin": "0 4px 0 10px"}),
    dcc.Graph(id="s1-graph"),
    html.P("The visits over time either weekly or monthly",
           className="small text-muted"),
]))
 
section2 = dbc.Card(dbc.CardBody([
    html.H5("Centres compared"),
    dcc.RadioItems(id="s2-control", inline=True, value="visits",                 # TODO
                   options=[{"label": "Visits", "value": "visits"},
                            {"label": "Revenue", "value": "revenue_dkk"}],
                   inputStyle={"margin": "0 4px 0 10px"}),         # TODO
    dcc.Graph(id="s2-graph"),
    html.P("The centers compared on either visits or revenue", className="small text-muted"),
    dash_table.DataTable(id="s2-table", page_size=5,
                         style_cell={"textAlign": "left"}),
]))
tabs = dbc.Tabs(
    [
        dbc.Tab(section1, label= "Visits Over Time", tab_id="tab-1"),
        dbc.Tab(section2, label= "Centres compared", tab_id="tab-2")
    ],
    active_tab="tab-1"

) 

app.layout = dbc.Container([
    html.H3("FitHub Monitor", className="my-3"),
    dcc.Store(id="filtered"),
    controls,
    html.Hr(),
    kpis,
    tabs
    #dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)], className="g-3 mt-1"),
], fluid=True)
 
 
# --- 4. Callbacks -----------------------------------------------------------------
@callback(Output("filtered", "data"),
          Input("apply","n_clicks"),
          State("month-slider", "start_date"),
          State("month-slider", "end_date"), 
          State("group-check", "value"))
def filter_data(n_clicks,start_date,end_date, groups):
        mask = (df["date"].between(start_date,end_date)
                & df[GROUP].isin(groups or []))
        return to_store(df[mask])
 
 
@callback(Output("kpi-1", "children"), Output("kpi-2", "children"),
          Output("kpi-3", "children"), Output("kpi-4", "children"),
          Input("filtered", "data"))
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–", "–"
    total_visits=d["visits"].sum()
    if total_visits==0:
        rev_per_visit=0
    else:
        rev_per_visit= d["revenue_dkk"].sum()/total_visits
    no_of_new_members=d['new_members'].sum()
    if no_of_new_members>=0:
        new_members= f"+{no_of_new_members}"
    else:
        new_members= f"-{no_of_new_members}"

    return (f"{d['visits'].sum():,.0f}",                                     # TODO
            f"{d['revenue_dkk'].sum():,.0f}",
            f"{rev_per_visit:,.1f}",
            f"{new_members} Memb.")
 
 
@callback(Output("s1-graph", "figure"),
          Input("filtered", "data"), 
          Input("s1-control", "value"))
def update_section1(stored, choice):
    d = from_store(stored)
    if d.empty:
        return empty_fig()
    if choice=="month":
        by_month = d.groupby([pd.Grouper(key="date", freq="MS"), GROUP], as_index=False)["visits"].sum()    # TODO
        fig = px.line(by_month, x="date", y="visits", color=GROUP,title="Visits per month")
    else:
        by_week = d.groupby([pd.Grouper(key="date", freq="W"), GROUP],
                    as_index=False)["visits"].sum()
        fig = px.line(by_week, x="date", y="visits", color=GROUP, title="Visits per week")
    return fig.update_layout(height=HEIGHT, margin={"t": 50})
 
 
@callback(Output("s2-graph", "figure"),
          Output("s2-table", "data"),
          Output("s2-table", "columns"), 
          Input("filtered", "data"),
          Input("s2-control", "value"))
def update_section2(stored, choice):
    d = from_store(stored)
    if d.empty:
        return empty_fig(),[],[]
    
    df_figure= d.groupby(["center_name","format"],as_index=False)[choice].sum().sort_values(choice,ascending=True)
    fig = px.bar(df_figure, x=choice,y="center_name", color="format",title="Chosen variable per center") 
    fig.update_layout(height=HEIGHT, margin={"t": 50},yaxis={"categoryorder": "total ascending"})
    top = (d.groupby("center_name", as_index=False)                           # TODO
             .agg(total=("new_members", "sum"),
                avg_session = ("avg_session_min","mean")).nlargest(3, "total").round({"avg_session": 1}))
    columns = [{"name": c, "id": c} for c in top.columns]
    return fig, top.to_dict("records"), columns 
 
 
if __name__ == "__main__":
    app.run(debug=True)
