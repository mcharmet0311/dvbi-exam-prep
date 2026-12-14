# 4 · Dash: layout, components, callbacks

A Dash app has two parts: the **layout** (what the page looks like: a tree of components) and **callbacks** (Python functions that run when the user changes something, and update the page). Dash is *reactive*: you declare what depends on what, Dash decides when to run it.

## Skeleton

```python
import io
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, State, callback, dash_table, dcc, html

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])
app.layout = dbc.Container([...], fluid=True)

# @callback functions here

if __name__ == "__main__":
    app.run(debug=True)          # http://127.0.0.1:8050, Ctrl+C stops
```

Run from the app's folder: `uv run python app.py`. `debug=True`: reload on save, errors shown in the page.

## Where components come from

| Module | What | Examples |
|---|---|---|
| `html` | plain HTML elements | `html.H3("Title")`, `html.P(...)`, `html.Div(...)`, `html.Label(...)`, `html.Hr()` |
| `dcc` | interactive components (hold a value) | `dcc.Dropdown`, `dcc.Checklist`, `dcc.RadioItems`, `dcc.RangeSlider`, `dcc.Graph`, `dcc.Store` |
| `dbc` | Bootstrap layout and styling | `dbc.Container`, `dbc.Row`, `dbc.Col`, `dbc.Card`, `dbc.CardBody`, `dbc.Button` |
| `dash_table` | tables | `dash_table.DataTable` |

`id=` names a component so a callback can find it: no id, no wiring. `className=` adds Bootstrap classes: `my-3` (margin top+bottom), `mb-0`, `mt-2`, `small`, `text-muted`, `g-3` (gap in a Row), `align-items-end`.

## The grid

```python
dbc.Container([
    dbc.Row([dbc.Col(left, md=6), dbc.Col(right, md=6)], className="g-3"),
], fluid=True)
```

12 columns per Row. `md=6` = half the width from medium screens up (stacked on a phone); `width=6` = always half. More than 12 in a Row wraps to a new line (usually a bug).

## Tabs

Put each section's content **inside** a `dbc.Tab` (tested, Dash 4.5):

```python
dbc.Tabs([
    dbc.Tab(section1, label="Over time"),       # section1 = a dbc.Card(...) as usual
    dbc.Tab(section2, label="Centres"),
], className="mt-3")
```

- Replaces `dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)])`: one section visible at a time, a click switches.
- **No callback changes**: the content of every tab is in the layout from the start (the inactive tab is only hidden), so all ids exist and the section callbacks work as before.
- Optional `tab_id="time"` per Tab and `active_tab="time"` on Tabs to choose the start tab.
- Alternative from the course (w38-2): empty Tabs + `html.Div(id="tab-content")` + a callback `Input("tabs", "active_tab")` → `Output("tab-content", "children")` that returns the layout of the chosen tab. More work: the components inside only exist after the callback has run, so Dash reports *ID not found in layout* unless you create the app with `Dash(__name__, suppress_callback_exceptions=True)`. Use the simple version.

## Components

| Component | Gives the callback | Code |
|---|---|---|
| Dropdown (one) | a value | `dcc.Dropdown(id="dd", options=["A", "B"], value="A", clearable=False)` |
| Dropdown (many) | a **list** | `dcc.Dropdown(id="dd", options=OPTS, value=OPTS, multi=True)` |
| Checklist | a **list** (empty = `[]`) | `dcc.Checklist(id="ck", options=OPTS, value=OPTS, inline=True)` |
| Single-option checklist (a toggle) | `[]` or `["weekly"]` | `dcc.Checklist(id="wk", options=[{"label": " Weekly totals", "value": "weekly"}], value=[])` |
| RadioItems | one value | `dcc.RadioItems(id="rb", options=[{"label": " Total", "value": "sum"}, {"label": " Average", "value": "mean"}], value="sum", inline=True)` |
| Slider | a number | `dcc.Slider(id="sl", min=1, max=12, step=1, value=6)` |
| RangeSlider | `[low, high]` | `dcc.RangeSlider(id="rs", min=1, max=12, step=1, value=[1, 12], marks=MONTH_MARKS)` |
| DatePickerRange | two ISO date strings | `dcc.DatePickerRange(id="dp", start_date="2025-01-01", end_date="2025-12-31")` → `start_date`, `end_date` |
| Button | click count | `dbc.Button("Apply", id="btn", n_clicks=0)` → `n_clicks` |
| Text input | text | `dcc.Input(id="txt", type="text", value="")` |
| Graph | (Output) | `dcc.Graph(id="g", config={"displayModeBar": False})` → `figure` |
| Store | (data) | `dcc.Store(id="filtered")` → `data` |
| DataTable | (Output) | `dash_table.DataTable(id="tb", page_size=5, sort_action="native")` → `data`, `columns` |

- `options` is a list of values, or of `{"label": ..., "value": ...}` dicts (label shown, value passed on). A leading space in the label (`" Total"`) separates it from the box.
- Month marks: `MONTH_MARKS = {i: m for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], start=1)}`
- DataTable: `data=df.to_dict("records")`; columns are taken from `data` if you leave out `columns`; to name them: `columns=[{"name": "Total alarms", "id": "alarms"}]`. Dash 4 prints a *DeprecationWarning* for DataTable (it recommends dash-ag-grid): harmless, ignore it.

## KPI cards

```python
def kpi_card(title: str, value_id: str) -> dbc.Card:
    return dbc.Card(dbc.CardBody([
        html.Div(title, className="small text-muted"),
        html.H4(id=value_id, className="mb-0"),      # a callback fills this
    ]))

kpi_row = dbc.Row([dbc.Col(kpi_card("Visits", "kpi-visits"), md=3),
                   dbc.Col(kpi_card("Revenue (DKK)", "kpi-revenue"), md=3)],
                  className="g-3")
```

## Callbacks

```python
@callback(
    Output("graph", "figure"),           # where the return value goes
    Input("region-dd", "value"),         # change it -> the function runs
    Input("metric-rb", "value"),
)
def update_graph(region, metric):        # one argument per Input, same order
    d = df[df["region"] == region]
    return px.line(d, x="date", y=metric)
```

- One argument per `Input`/`State`, in the order declared. Several `Output`s: return a **tuple** in the same order (`return fig, caption`).
- Every callback runs **once when the page loads**, then whenever one of its Inputs changes (with the current values of all Inputs).
- An Output (id + property) can belong to only **one** callback.
- `State("txt", "value")`: passes the current value **without** triggering. Typical: a button is the Input, the text box and dropdowns are State.
- Don't update: `raise PreventUpdate` (`from dash.exceptions import PreventUpdate`) or return `no_update` (`from dash import no_update`) for one of several Outputs.
- `prevent_initial_call=True` in `@callback(...)`: skip the run on page load (e.g. for a button).
- Which Input fired: `from dash import ctx` → `ctx.triggered_id`.
- Callbacks must not change global variables: share data through a `dcc.Store`.

## The shared filter: one callback → Store → every section

```python
def to_store(data: pd.DataFrame) -> str:
    return data.to_json(orient="split", date_format="iso")

def from_store(stored: str) -> pd.DataFrame:
    data = pd.read_json(io.StringIO(stored), orient="split")
    data["date"] = pd.to_datetime(data["date"])
    return data

# in the layout: dcc.Store(id="filtered")

@callback(Output("filtered", "data"),
          Input("month-slider", "value"), Input("region-check", "value"))
def filter_data(months, regions):
    mask = (df["month"].between(months[0], months[1])
            & df["region"].isin(regions or []))
    return to_store(df[mask])

@callback(Output("kpi-visits", "children"), Input("filtered", "data"))
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–"
    return f"{d['visits'].sum():,.0f}"
```

- The filter is written **once**: all KPIs and sections show the same selection, and a change is made in one place.
- A Store holds JSON: a DataFrame returned directly gives *InvalidCallbackReturnValue … not JSON serializable*. Dates come back as text: parse them again.
- `io.StringIO(...)` around the string: pandas 3 no longer accepts a JSON string directly in `read_json`.
- Each section callback: Inputs = the Store **plus** its own section control.

## Time window: "last 30 days", "last 90 days", "full year"

Measured back from the **last date in the data** (not from today). The dropdown's values are numbers of days, and `"all"` for the full year (an option value can't be `None`).

```python
MAX_DATE = df["date"].max()

dcc.Dropdown(id="window-dd", value="all", clearable=False,
             options=[{"label": "Last 30 days", "value": 30},
                      {"label": "Last 90 days", "value": 90},
                      {"label": "Full year",    "value": "all"}])

@callback(Output("filtered", "data"),
          Input("window-dd", "value"), Input("farm-check", "value"))
def filter_data(days, farms):
    mask = df["farm"].isin(farms or [])
    if days != "all":
        mask = mask & (df["date"] > MAX_DATE - pd.Timedelta(days=days))
    return to_store(df[mask])
```

- `MAX_DATE - 30` fails (*TypeError … Addition/subtraction of integers and integer-arrays with Timestamp is no longer supported*): a date minus a number needs `pd.Timedelta(days=30)`.
- `>` gives exactly 30 days (with 3 farms: 90 rows); `>=` gives 31. Either is fine: say which in a caption.
- Months instead of days: `MAX_DATE - pd.DateOffset(months=3)`.
- A fixed period (e.g. Q3): `df["date"].between("2025-07-01", "2025-09-30")`.

## A dropdown whose options follow another control

E.g. "a dropdown to select one farm (from the currently checked farms)". One callback sets **both** `options` and `value`: setting only the options leaves an old value that is no longer offered.

```python
dcc.Dropdown(id="farm-dd")                  # no options in the layout: the callback fills them

@callback(Output("farm-dd", "options"), Output("farm-dd", "value"),
          Input("farm-check", "value"), State("farm-dd", "value"))
def farm_choices(farms, current):
    farms = farms or []
    value = current if current in farms else (farms[0] if farms else None)
    return farms, value                     # a list of strings is valid options

@callback(Output("s2-graph", "figure"),
          Input("filtered", "data"), Input("farm-dd", "value"))
def update_section2(stored, farm):
    d = from_store(stored)
    d = d[d["farm"] == farm]
    if d.empty:                             # also covers farm = None
        return empty_fig()
    return px.histogram(d, x="downtime_hours").update_layout(height=300)
```

- Input = the checklist's `value`; State = the dropdown's own `value`: it is only read (to keep the current choice if that farm is still ticked), and picking a farm doesn't need to rerun this callback.
- The section callback gets `None` while nothing is ticked: guard it.

## Empty selection

```python
regions = regions or []          # None or [] -> []
if d.empty:                      # nothing ticked / nothing in range
    return "–", px.bar(title="No data for this selection")
```

Click "deselect all" on every multi-select before you hand in: the grader will.
