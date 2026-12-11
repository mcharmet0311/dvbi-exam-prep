# 7 · The app template

A complete, runnable skeleton of the exam app: data with a left merge, a helper, the Store helpers, the layout (controls → KPIs → two sections side by side), the filter callback and one callback per part. Copy it to `app.py` next to the `data` folder, run it **first** (it must start before you change anything), then replace each `TODO` with the task's columns, labels and charts. Tested with the exercise data (chapter 0 of the exercises).

Order of work: data and helper → run → KPIs → run → section 1 → run → section 2 → run → captions → empty-selection test.

```python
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
DATA = Path(__file__).resolve().parent / "data"
fact = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])      # TODO file
lookup = pd.read_csv(DATA / "centers.csv")                          # TODO file
KEY = "center_id"                                                   # TODO key

df = fact.merge(lookup, on=KEY, how="left")        # left: no fact row may vanish
df["region"] = df["region"].fillna("Unregistered")  # TODO the task's label
df["center_name"] = df["center_name"].fillna(df[KEY])
df["month"] = df["date"].dt.month
assert len(df) == len(fact), "the merge changed the number of rows"

GROUP = "region"                                    # TODO the checklist column
GROUPS = sorted(df[GROUP].unique())
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = 300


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
             dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12],
                             marks={i: m for i, m in enumerate(MONTHS, start=1)})],
            md=8),
    dbc.Col([html.Label("Regions", className="small text-muted"),           # TODO
             dcc.Checklist(id="group-check", options=GROUPS, value=GROUPS,
                           inline=True, inputStyle={"margin": "0 4px 0 10px"})],
            md=4),
], className="g-3 align-items-end")

kpis = dbc.Row([
    dbc.Col(kpi_card("KPI 1", "kpi-1"), md=3),                      # TODO titles
    dbc.Col(kpi_card("KPI 2", "kpi-2"), md=3),
    dbc.Col(kpi_card("KPI 3", "kpi-3"), md=3),
    dbc.Col(kpi_card("KPI 4", "kpi-4"), md=3),
], className="g-3")

section1 = dbc.Card(dbc.CardBody([
    html.H5("Section 1"),                                                   # TODO
    dcc.RadioItems(id="s1-control", inline=True, value="a",                 # TODO
                   options=[{"label": " Option A", "value": "a"},
                            {"label": " Option B", "value": "b"}],
                   inputStyle={"margin": "0 4px 0 10px"}),
    dcc.Graph(id="s1-graph"),
    html.P("TODO caption: what the chart shows, and how to read it.",
           className="small text-muted"),
]))

section2 = dbc.Card(dbc.CardBody([
    html.H5("Section 2"),                                                   # TODO
    dcc.Checklist(id="s2-control", value=[],                                # TODO
                  options=[{"label": " Toggle", "value": "on"}]),
    dcc.Graph(id="s2-graph"),
    html.P("TODO caption.", className="small text-muted"),
    dash_table.DataTable(id="s2-table", page_size=5,
                         style_cell={"textAlign": "left"}),
]))

app.layout = dbc.Container([
    html.H3("TODO dashboard title", className="my-3"),
    dcc.Store(id="filtered"),
    controls,
    html.Hr(),
    kpis,
    dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)], className="g-3 mt-1"),
], fluid=True)


# --- 4. Callbacks -----------------------------------------------------------------
@callback(Output("filtered", "data"),
          Input("month-slider", "value"), Input("group-check", "value"))
def filter_data(months, groups):
    mask = (df["month"].between(months[0], months[1])
            & df[GROUP].isin(groups or []))
    return to_store(df[mask])


@callback(Output("kpi-1", "children"), Output("kpi-2", "children"),
          Output("kpi-3", "children"), Output("kpi-4", "children"),
          Input("filtered", "data"))
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–", "–"
    return (f"{d['visits'].sum():,.0f}",                                     # TODO
            f"{d['revenue_dkk'].sum():,.0f}",
            f"{my_metric(d):,.1f}",
            f"{len(d):,}")


@callback(Output("s1-graph", "figure"),
          Input("filtered", "data"), Input("s1-control", "value"))
def update_section1(stored, choice):
    d = from_store(stored)
    if d.empty:
        return empty_fig()
    by_month = d.groupby(["month", GROUP], as_index=False)["visits"].sum()    # TODO
    fig = px.line(by_month, x="month", y="visits", color=GROUP)
    return fig.update_layout(height=HEIGHT, margin={"t": 20})


@callback(Output("s2-graph", "figure"), Output("s2-table", "data"),
          Output("s2-table", "columns"),
          Input("filtered", "data"), Input("s2-control", "value"))
def update_section2(stored, toggle):
    d = from_store(stored)
    if d.empty:
        return empty_fig(), [], []
    fig = px.histogram(d, x="visits", color=GROUP if toggle else None)       # TODO
    top = (d.groupby("center_name", as_index=False)                           # TODO
             .agg(total=("visits", "sum")).nlargest(3, "total"))
    columns = [{"name": c, "id": c} for c in top.columns]
    fig.update_layout(height=HEIGHT, margin={"t": 20})
    return fig, top.to_dict("records"), columns


if __name__ == "__main__":
    app.run(debug=True)
```

## Adapting it

| Task says | Change |
|---|---|
| Other files / key | `fact`, `lookup`, `KEY`; the `fillna` lines with the task's label ("Unknown", "Unregistered") |
| A Dropdown instead of the Checklist | `dcc.Dropdown(id="group-check", options=GROUPS, value=GROUPS, multi=True)`: same callback |
| No month slider, but dates | `dcc.DatePickerRange` and `df["date"].between(start, end)` |
| 3 KPIs | delete one `dbc.Col`, one `Output` and one returned value (and use `md=4`) |
| Weekly vs daily toggle | `d.set_index("date").groupby(GROUP)["x"].resample("W" if toggle else "D").sum().reset_index()` |
| Total vs average | `d.groupby("name", as_index=False)["x"].agg(choice)` with RadioItems values `"sum"` / `"mean"` |
| Sorted bars | `.sort_values("x", ascending=False)` + `fig.update_layout(xaxis={"categoryorder": "total descending"})` |
| Table of the top 3 | named aggregation + `nlargest(3, ...)`, `columns=[{"name": ..., "id": ...}]` |
| A caption that depends on the selection | add `Output("s1-caption", "children")` and return the text as a second value |

Before you hand in: tick off every task in the text; clear every checklist and move the sliders to the ends (no error overlay); check the numbers in the KPIs against a quick `groupby` in the console; screenshots of the whole page and of each section.
