# 4 · Answers

All code tested on 11 Dec 2026 (Windows, Dash 4.5.2, pandas 3.1.2, plotly 7.2) with the exercise data; the numbers are the real output. Your code may differ and still be right: compare the **numbers** and the behaviour.

## Exercise 1 and 2: prep.py

```python
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent / "data"
visits = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])
centers = pd.read_csv(DATA / "centers.csv")
print(visits.shape, centers.shape)
print(set(visits["center_id"]) - set(centers["center_id"]))
inner = visits.merge(centers, on="center_id")
df = visits.merge(centers, on="center_id", how="left")
print("inner", len(inner), "left", len(df))
df["region"] = df["region"].fillna("Unregistered")
df["format"] = df["format"].fillna("Unknown")
df["center_name"] = df["center_name"].fillna(df["center_id"])
df["month"] = df["date"].dt.month


def revenue_per_visit(data: pd.DataFrame) -> float:
    """Return total revenue divided by total visits (DKK per visit).

    Returns 0.0 when there are no visits, so an empty selection doesn't crash.
    """
    total_visits = data["visits"].sum()
    if total_visits == 0:
        return 0.0
    return data["revenue_dkk"].sum() / total_visits


print(f"{df['visits'].sum():,} visits, {revenue_per_visit(df):.2f} DKK/visit,",
      "empty ->", revenue_per_visit(df.iloc[0:0]))
# E2
print(df.groupby("region")["visits"].sum().sort_values(ascending=False))
m = df.groupby("month")["visits"].sum()
print("busiest", m.idxmax(), m.max(), "quietest", m.idxmin(), m.min())
mask = ((df["region"] == "Central") & (df["month"].between(6, 8))
        & (df["campaign"] == "Summer"))
print("mask rows", mask.sum(), "visits", df.loc[mask, "visits"].sum())
summary = (df.groupby("center_name", as_index=False)
             .agg(total_visits=("visits", "sum"),
                  mean_session=("avg_session_min", "mean"),
                  days=("visits", "count")))
print(summary.nlargest(3, "total_visits").round(1).to_string(index=False))
print(summary.sort_values("days").head(2).to_string(index=False))
weekly = df.groupby("date")["visits"].sum().resample("W").sum()
print("best week", weekly.idxmax().date(), weekly.max(), "n weeks", len(weekly))
net = (df.groupby("region")[["new_members", "cancellations"]].sum()
         .assign(net=lambda t: t["new_members"] - t["cancellations"]))
print(net)
print(df.groupby("campaign")["visits"].mean().round(1))
```

Output and answers:

- 1a) `(2861, 8) (7, 6)`.
- 1b) `{'C8'}`: C8 has visits but no row in centers.csv.
- 1c) inner **2555** rows, left **2861**. The default `how="inner"` drops all 306 rows of C8, so every total in the dashboard would be too low and the "Unregistered" region wouldn't exist. A left merge keeps every fact row; the lookup columns are NaN for C8, which `fillna` then labels.
- 1e) `773,616 visits, 80.99 DKK/visit, empty -> 0.0`. Without the `if`, an empty frame gives `0 / 0` → `nan` (pandas sums are 0), not a crash, but "nan" in a KPI card looks broken.
- 2a) Central 334,574 · South 291,527 · North 97,575 · Unregistered 49,940.
- 2b) Busiest January (81,470: new-year resolutions), quietest July (45,561: summer holidays).
- 2c) 27 rows, 8,015 visits: `(df["region"] == "Central") & (df["month"].between(6, 8)) & (df["campaign"] == "Summer")`.
- 2d) Aarhus Harbour 180,910 (mean session 53.7, 365 days) · Odense City 155,358 (53.9) · Aarhus North 108,246 (54.3). **C8** has only 306 days: it opened on 1 March.
- 2e) 53 weeks (`"W"` = weeks ending on Sunday; 1 Jan 2025 is a Wednesday, so the first and last weeks are partial). Busiest: the week ending **12 Jan 2025**, 18,509 visits.
- 2f) Central +1,326 · South +1,010 · North +319 · Unregistered +131 (total +2,786).

Note: the campaign column says `No campaign`, not `None`, on purpose: pandas reads the text `None` (and `NA`, `null`, empty) as **missing**, and `groupby("campaign")` would silently drop those rows.

## Exercise 3: charts.py

```python
import plotly.express as px
from prep import df

monthly = (df.set_index("date").groupby("region")["visits"]
             .resample("MS").sum().reset_index())
fig_a = px.line(monthly, x="date", y="visits", color="region",
                labels={"date": "", "visits": "Visits", "region": "Region"})

per_center = (df.groupby(["center_name", "format"], as_index=False)["visits"].sum()
                .sort_values("visits", ascending=False))
fig_b = px.bar(per_center, x="center_name", y="visits", color="format", height=300,
               labels={"center_name": "", "visits": "Visits", "format": "Format"})
fig_b.update_layout(xaxis={"categoryorder": "total descending"})

fig_c = px.histogram(df, x="avg_session_min", nbins=30,
                     labels={"avg_session_min": "Average session (min)"})
fig_d = px.box(df, x="format", y="visits",
               labels={"format": "", "visits": "Visits per day"})

weekly = (df.set_index("date").groupby("region")["visits"]
            .resample("W").sum().reset_index())
fig_e = px.line(weekly, x="date", y="visits", color="region",
                labels={"date": "", "visits": "Visits", "region": "Region"})

if __name__ == "__main__":
    for f in (fig_a, fig_b, fig_c, fig_d, fig_e):
        f.show()
```

- c) Typical session: median **55.9 min**; 80 % of the days lie between 47 and 65 minutes.
- d) **Premium** varies most (from 207 to 825 visits a day, standard deviation 112); Studio least (54–248). Bigger centres have bigger swings in absolute numbers.
- e) Monthly is smoother and shows the season (January peak, July dip) at a glance; weekly shows short events (a campaign week, a holiday week) but is noisier. In a dashboard: monthly by default, weekly as an option (exercise 6a).

## Exercise 4: first_app.py

```python
from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html

DATA = Path(__file__).resolve().parent / "data"
visits = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])
centers = pd.read_csv(DATA / "centers.csv")
df = visits.merge(centers, on="center_id", how="left")
df["center_name"] = df["center_name"].fillna(df["center_id"])
NAMES = sorted(df["center_name"].unique())

app = Dash(__name__)
app.layout = html.Div([
    html.H3("FitHub"),
    dcc.Dropdown(id="center-dd", options=NAMES, value=NAMES[0], clearable=False),
    dcc.Graph(id="visits-graph"),
])


@callback(Output("visits-graph", "figure"), Input("center-dd", "value"))
def update_graph(center):
    d = df[df["center_name"] == center]
    return px.line(d, x="date", y="visits", title=f"Daily visits: {center}",
                   labels={"date": "", "visits": "Visits"})


if __name__ == "__main__":
    app.run(debug=True)
```

At start-up the chart already shows **Aalborg Centre** (the first name alphabetically): Dash runs every callback once when the page loads, with the components' initial values. `sorted(...)` puts "C8" between the names: acceptable, or label it "C8 (unregistered)" with `fillna("C8 (unregistered)")`.

## Exercises 5–7: app.py

```python
import io
from pathlib import Path

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dash_table, dcc, html

DATA = Path(__file__).resolve().parent / "data"

# --- Data: load, left merge, fill the unregistered centre ---------------------
visits = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])
centers = pd.read_csv(DATA / "centers.csv")
df = visits.merge(centers, on="center_id", how="left")
df["region"] = df["region"].fillna("Unregistered")
df["format"] = df["format"].fillna("Unknown")
df["center_name"] = df["center_name"].fillna(df["center_id"])
df["month"] = df["date"].dt.month

REGIONS = ["Central", "North", "South", "Unregistered"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = 300


def revenue_per_visit(data: pd.DataFrame) -> float:
    """Return total revenue divided by total visits (DKK per visit).

    Returns 0.0 when there are no visits, so an empty selection doesn't crash.
    """
    total_visits = data["visits"].sum()
    if total_visits == 0:
        return 0.0
    return data["revenue_dkk"].sum() / total_visits


def to_store(data: pd.DataFrame) -> str:
    return data.to_json(orient="split", date_format="iso")


def from_store(stored: str) -> pd.DataFrame:
    data = pd.read_json(io.StringIO(stored), orient="split")
    data["date"] = pd.to_datetime(data["date"])
    return data


def kpi_card(title: str, value_id: str) -> dbc.Card:
    return dbc.Card(dbc.CardBody([
        html.Div(title, className="small text-muted"),
        html.H4(id=value_id, className="mb-0"),
    ]))


app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

controls = dbc.Row([
    dbc.Col([
        html.Label("Months", className="small text-muted"),
        dcc.RangeSlider(id="month-slider", min=1, max=12, step=1, value=[1, 12],
                        marks={i + 1: m for i, m in enumerate(MONTHS)}),
    ], md=8),
    dbc.Col([
        html.Label("Regions", className="small text-muted"),
        dcc.Checklist(id="region-check", options=REGIONS, value=REGIONS,
                      inline=True, inputStyle={"margin-right": "4px",
                                               "margin-left": "10px"}),
    ], md=4),
], className="g-3 align-items-end")

kpis = dbc.Row([
    dbc.Col(kpi_card("Visits", "kpi-visits"), md=3),
    dbc.Col(kpi_card("Revenue (DKK)", "kpi-revenue"), md=3),
    dbc.Col(kpi_card("Revenue per visit (DKK)", "kpi-rpv"), md=3),
    dbc.Col(kpi_card("Net new members", "kpi-net"), md=3),
], className="g-3")

section1 = dbc.Card(dbc.CardBody([
    html.H5("Visits over time"),
    dcc.RadioItems(id="s1-freq", inline=True,
                   options=[{"label": " Monthly", "value": "MS"},
                            {"label": " Weekly", "value": "W"}],
                   value="MS", inputStyle={"margin-left": "10px"}),
    dcc.Graph(id="s1-graph"),
    html.P("Total visits per region in each month (or week). Each line is a region: "
           "the higher the line, the busier the region; dips show quiet periods "
           "such as the summer holidays.", className="small text-muted"),
]))

section2 = dbc.Card(dbc.CardBody([
    html.H5("Centres compared"),
    dcc.RadioItems(id="s2-metric", inline=True,
                   options=[{"label": " Visits", "value": "visits"},
                            {"label": " Revenue", "value": "revenue_dkk"}],
                   value="visits", inputStyle={"margin-left": "10px"}),
    dcc.Graph(id="s2-graph"),
    html.P("One bar per centre, sorted from highest to lowest, coloured by format. "
           "Compare bar lengths to see which centres carry the chain.",
           className="small text-muted"),
    dash_table.DataTable(id="s2-table", page_size=5,
                         style_cell={"textAlign": "left"}),
]))

app.layout = dbc.Container([
    html.H3("FitHub Monitor", className="my-3"),
    dcc.Store(id="filtered"),
    controls,
    html.Hr(),
    kpis,
    dbc.Row([dbc.Col(section1, md=6), dbc.Col(section2, md=6)], className="g-3 mt-1"),
], fluid=True)


@callback(
    Output("filtered", "data"),
    Input("month-slider", "value"),
    Input("region-check", "value"),
)
def filter_data(months, regions):
    mask = (df["month"].between(months[0], months[1])
            & df["region"].isin(regions or []))
    return to_store(df[mask])


@callback(
    Output("kpi-visits", "children"),
    Output("kpi-revenue", "children"),
    Output("kpi-rpv", "children"),
    Output("kpi-net", "children"),
    Input("filtered", "data"),
)
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–", "–"
    net = d["new_members"].sum() - d["cancellations"].sum()
    return (f"{d['visits'].sum():,.0f}", f"{d['revenue_dkk'].sum():,.0f}",
            f"{revenue_per_visit(d):,.1f}", f"{net:+,}")


@callback(Output("s1-graph", "figure"), Input("filtered", "data"),
          Input("s1-freq", "value"))
def update_section1(stored, freq):
    d = from_store(stored)
    if d.empty:
        fig = px.line(title="No data for this selection")
        return fig.update_layout(height=HEIGHT)
    by_time = (d.set_index("date").groupby("region")["visits"]
                .resample(freq).sum().reset_index())
    fig = px.line(by_time, x="date", y="visits", color="region",
                  labels={"date": "", "visits": "Visits", "region": "Region"})
    fig.update_layout(height=HEIGHT, margin={"t": 20})
    return fig


@callback(Output("s2-graph", "figure"), Output("s2-table", "data"),
          Input("filtered", "data"), Input("s2-metric", "value"))
def update_section2(stored, metric):
    d = from_store(stored)
    if d.empty:
        return px.bar(title="No data").update_layout(height=HEIGHT), []
    per_center = (d.groupby(["center_name", "format"], as_index=False)[metric].sum()
                    .sort_values(metric, ascending=False))
    label = "Visits" if metric == "visits" else "Revenue (DKK)"
    fig = px.bar(per_center, x="center_name", y=metric, color="format",
                 labels={"center_name": "", metric: label, "format": "Format"})
    fig.update_layout(height=HEIGHT, margin={"t": 20},
                      xaxis={"categoryorder": "total descending"})
    top3 = (d.groupby("center_name", as_index=False)
              .agg(new_members=("new_members", "sum"),
                   avg_session=("avg_session_min", "mean"))
              .nlargest(3, "new_members")
              .round({"avg_session": 1}))
    return fig, top3.to_dict("records")


if __name__ == "__main__":
    app.run(debug=True)
```

- 5d) Whole year, all regions: **773,616** visits · **62,657,779** DKK · **81.0** DKK per visit · **+2,786** net members. June–August, South: **56,848** · **4,845,950** · **85.2** · **+124**.
- 6c) Aarhus Harbour 2,408 new members (53.7 min) · Odense City 2,030 (53.9) · Aarhus North 1,477 (54.3).
- 7c) Unticking every region: the filter writes an empty frame to the Store (`isin([])` matches nothing, `regions or []` handles `None`), every callback checks `d.empty` and returns "–" or a titled empty figure, and the table gets `[]`.
- The bar chart uses `xaxis={"categoryorder": "total descending"}`: with `color=` each format is its own trace, and without it plotly would group the bars by format instead of sorting them all.

## Exercise 8: the seven bugs

In the order the Errors list shows them (each fix reveals the next). Line numbers of `buggy_app.py`.

| # | Message / symptom | Line | Fix |
|---|---|---|---|
| 1 | `Callback error updating filtered.data` · `ValueError: The truth value of a Series is ambiguous` | 43 (mask) | brackets: `(df["month"] >= months[0]) & (df["month"] <= months[1]) & (df["region"].isin(regions))` |
| 2 | `ID not found in layout`: *…connect a callback Output item to component: "kpi-revenu" but no components with that id exist in the layout* | 47 | `"kpi-revenue"` |
| 3 | `InvalidCallbackReturnValue: The callback for <Output filtered.data> returned a value having type DataFrame which is not JSON serializable` | 44 | `return df[mask].to_json(orient="split", date_format="iso")` |
| 4 | `Callback error updating bar.figure` (and the KPIs) · `FileNotFoundError: [Errno 2] No such file or directory: '{"columns": …` | 20 | `pd.read_json(io.StringIO(stored), orient="split")` (`io` is already imported) |
| 5 | `SchemaLengthValidationError: … Expected length: 3, Received value of length 2: ['723,676', 'Busiest: Aarhus Harbour']` | 53 | return three values: `f"{d['visits'].sum():,}", f"{d['revenue_dkk'].sum():,.0f}", f"Busiest: {busiest}"` |
| 6 | **No error**: the bar chart has no "Unregistered" bar, and visits are 723,676 instead of 773,616 | 13 | `merge(centers, on="center_id", how="left")`: the `fillna` on line 14 had nothing to fill |
| 7 | **Only when every region is unticked**: `ValueError: attempt to get argmax of an empty sequence` in `update_kpis`; the KPIs keep showing the **previous** selection's numbers | 52 | `if d.empty: return "–", "–", "–"` before the `idxmax`; also `regions or []` in the filter |

The fixed KPI callback:

```python
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–"
    busiest = d.groupby("center_name")["visits"].sum().idxmax()
    return (f"{d['visits'].sum():,}", f"{d['revenue_dkk'].sum():,.0f}",
            f"Busiest: {busiest}")
```

Lessons: an error in the filter callback stops everything downstream (the Store stays empty); a failed callback leaves its Outputs at their **old** values; the most expensive bugs (6, 7) give no message at all, so check totals and click "deselect all".

## Exercise 9: Part B

**a)** Start: `Vejle Fjord – ok` (every callback runs once at load). 1) still `Vejle Fjord – ok`: the note is State, typing doesn't trigger. 2) `Esbjerg West – crowded`: the Dropdown is an Input, and the callback reads the note's *current* value. 3) unchanged, `Esbjerg West – crowded`. 4) `Vejle Fjord – quiet`. An Input triggers the callback and passes its value; a State only passes its current value when something else triggers. Use State for values that should count only at a chosen moment, e.g. form fields with a Submit button.

**b)** `@callback(...)` is a decorator: it hands the function to Dash and registers it with its Outputs and Inputs. Dash then calls it, at page load and whenever an Input changes, with the Input values as arguments, and writes the return values into the Outputs. I never call it myself. Without the line, `update_kpis` is an ordinary function that nobody calls: the four KPI cards stay empty, while the rest of the app works.

**c)** One filter callback writes the selected rows to the Store, and all KPIs and sections read them: the filter logic exists once, every part shows the same selection, and the sections don't each filter the full table again. A global variable is unsafe: callbacks run at unpredictable times, possibly in parallel and for several users at once, so one user's selection could overwrite another's; the Store keeps the state per browser. A Store holds JSON only (text, numbers, lists, dicts). In exercise 8, returning the DataFrame gave *InvalidCallbackReturnValue … DataFrame which is not JSON serializable*; the fix is `to_json` in, `read_json(io.StringIO(...))` out, and parsing the dates again.

**d)** Output, tested:

- `50% above 50`: two of four values (55, 70) are above 50; `:.0%` formats 0.5 as 50%.
- `50% above 60`: `limit=60` overrides the default; 60.5 is above, 20 isn't.
- `TypeError: '>' not supported between instances of 'str' and 'int'`: the type hint says `list[float]`, but Python doesn't check hints. The call runs until `"80" > 50` actually compares text with a number.
- `ZeroDivisionError: division by zero`: an empty list gives `0 / 0`. The hint allows an empty list, so the function should check `if not values:` first.

**e)** The callback `update_kpis` (it updates the KPI outputs, `kpi-visits` … `kpi-net`) failed on line 131 of app.py: it asks for a column `'visit'` that doesn't exist (the column is `visits`: a typo, or a column lost in a `groupby`). Fix the name; `print(d.columns)` confirms. The charts still work because each callback runs on its own: only the Outputs of the failed callback aren't updated, and the charts are filled by other callbacks that read the same Store.

**f)** Colour (hue) shows the format: a categorical attribute the eye groups at once (Gestalt similarity). The value itself is encoded as **bar length**, the most precise channel after position; sorting makes the ranking readable without reading numbers. A pie would encode the same totals as angles, which we judge badly, and with eight slices it is unreadable. Declutter: drop the legend title "Format" or the colour altogether if the format isn't part of the question; remove the grey background (`plot_bgcolor="white"`); shorter labels instead of rotated ones.

## Extras 10–13: app_extra.py

Exercises 10–13 in one file, tested in the browser: the KPIs stay at 773,616 when South is unticked, and change to **482,089** visits after clicking Apply.

```python
import io
from pathlib import Path

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, State, callback, dash_table, dcc, html

DATA = Path(__file__).resolve().parent / "data"

# --- Data: load, left merge, fill the unregistered centre ---------------------
visits = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])
centers = pd.read_csv(DATA / "centers.csv")
df = visits.merge(centers, on="center_id", how="left")
df["region"] = df["region"].fillna("Unregistered")
df["format"] = df["format"].fillna("Unknown")
df["center_name"] = df["center_name"].fillna(df["center_id"])
df["month"] = df["date"].dt.month

REGIONS = ["Central", "North", "South", "Unregistered"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
HEIGHT = 300
REGION_COLORS = {"Central": "#1f77b4", "North": "#2ca02c", "South": "#ff7f0e",
                 "Unregistered": "#999999"}


def revenue_per_visit(data: pd.DataFrame) -> float:
    """Return total revenue divided by total visits (DKK per visit).

    Returns 0.0 when there are no visits, so an empty selection doesn't crash.
    """
    total_visits = data["visits"].sum()
    if total_visits == 0:
        return 0.0
    return data["revenue_dkk"].sum() / total_visits


def to_store(data: pd.DataFrame) -> str:
    return data.to_json(orient="split", date_format="iso")


def from_store(stored: str) -> pd.DataFrame:
    data = pd.read_json(io.StringIO(stored), orient="split")
    data["date"] = pd.to_datetime(data["date"])
    return data


def kpi_card(title: str, value_id: str) -> dbc.Card:
    return dbc.Card(dbc.CardBody([
        html.Div(title, className="small text-muted"),
        html.H4(id=value_id, className="mb-0"),
    ]))


app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

controls = dbc.Row([
    dbc.Col([
        html.Label("Period", className="small text-muted"),
        dcc.DatePickerRange(id="date-range", start_date="2025-01-01",
                            end_date="2025-12-31", display_format="D MMM YYYY"),
    ], md=5),
    dbc.Col([
        html.Label("Regions", className="small text-muted"),
        dcc.Checklist(id="region-check", options=REGIONS, value=REGIONS,
                      inline=True, inputStyle={"margin-right": "4px",
                                               "margin-left": "10px"}),
    ], md=5),
    dbc.Col(dbc.Button("Apply", id="apply", n_clicks=0), md=2),
], className="g-3 align-items-end")

kpis = dbc.Row([
    dbc.Col(kpi_card("Visits", "kpi-visits"), md=3),
    dbc.Col(kpi_card("Revenue (DKK)", "kpi-revenue"), md=3),
    dbc.Col(kpi_card("Revenue per visit (DKK)", "kpi-rpv"), md=3),
    dbc.Col(kpi_card("Net new members", "kpi-net"), md=3),
], className="g-3")

section1 = dbc.Card(dbc.CardBody([
    html.H5("Visits over time"),
    dcc.RadioItems(id="s1-freq", inline=True,
                   options=[{"label": " Monthly", "value": "MS"},
                            {"label": " Weekly", "value": "W"}],
                   value="MS", inputStyle={"margin-left": "10px"}),
    dcc.Graph(id="s1-graph"),
    html.P("Total visits per region in each month (or week). Each line is a region: "
           "the higher the line, the busier the region; dips show quiet periods "
           "such as the summer holidays.", className="small text-muted"),
]))

section2 = dbc.Card(dbc.CardBody([
    html.H5("Centres compared"),
    dcc.RadioItems(id="s2-metric", inline=True,
                   options=[{"label": " Visits", "value": "visits"},
                            {"label": " Revenue", "value": "revenue_dkk"}],
                   value="visits", inputStyle={"margin-left": "10px"}),
    dcc.Graph(id="s2-graph"),
    html.P("One bar per centre, sorted from highest to lowest, coloured by format. "
           "Compare bar lengths to see which centres carry the chain.",
           className="small text-muted"),
    dash_table.DataTable(id="s2-table", page_size=5,
                         style_cell={"textAlign": "left"}),
]))

app.layout = dbc.Container([
    html.H3("FitHub Monitor", className="my-3"),
    dcc.Store(id="filtered"),
    controls,
    html.Hr(),
    kpis,
    dbc.Tabs([dbc.Tab(section1, label="Over time"),
              dbc.Tab(section2, label="Centres")], className="mt-3"),
], fluid=True)


@callback(
    Output("filtered", "data"),
    Input("apply", "n_clicks"),
    State("date-range", "start_date"),
    State("date-range", "end_date"),
    State("region-check", "value"),
)
def filter_data(n_clicks, start, end, regions):
    mask = (df["date"].between(start, end)
            & df["region"].isin(regions or []))
    return to_store(df[mask])


@callback(
    Output("kpi-visits", "children"),
    Output("kpi-revenue", "children"),
    Output("kpi-rpv", "children"),
    Output("kpi-net", "children"),
    Input("filtered", "data"),
)
def update_kpis(stored):
    d = from_store(stored)
    if d.empty:
        return "–", "–", "–", "–"
    net = d["new_members"].sum() - d["cancellations"].sum()
    return (f"{d['visits'].sum():,.0f}", f"{d['revenue_dkk'].sum():,.0f}",
            f"{revenue_per_visit(d):,.1f}", f"{net:+,}")


@callback(Output("s1-graph", "figure"), Input("filtered", "data"),
          Input("s1-freq", "value"))
def update_section1(stored, freq):
    d = from_store(stored)
    if d.empty:
        fig = px.line(title="No data for this selection")
        return fig.update_layout(height=HEIGHT)
    by_time = (d.set_index("date").groupby("region")["visits"]
                .resample(freq).sum().reset_index())
    fig = px.line(by_time, x="date", y="visits", color="region",
                  color_discrete_map=REGION_COLORS,
                  labels={"date": "", "visits": "Visits", "region": "Region"})
    fig.update_layout(height=HEIGHT, margin={"t": 20})
    return fig


@callback(Output("s2-graph", "figure"), Output("s2-table", "data"),
          Input("filtered", "data"), Input("s2-metric", "value"))
def update_section2(stored, metric):
    d = from_store(stored)
    if d.empty:
        return px.bar(title="No data").update_layout(height=HEIGHT), []
    per_center = (d.groupby(["center_name", "format"], as_index=False)[metric].sum()
                    .sort_values(metric, ascending=False))
    label = "Visits" if metric == "visits" else "Revenue (DKK)"
    top = per_center[metric].max()
    colors = ["#1f77b4" if v == top else "#c8c8c8" for v in per_center[metric]]
    fig = px.bar(per_center, x="center_name", y=metric,
                 labels={"center_name": "", metric: label})
    fig.update_traces(marker_color=colors)
    fig.update_layout(height=HEIGHT, margin={"t": 20},
                      xaxis={"categoryorder": "total descending"})
    top3 = (d.groupby("center_name", as_index=False)
              .agg(new_members=("new_members", "sum"),
                   avg_session=("avg_session_min", "mean"))
              .nlargest(3, "new_members")
              .round({"avg_session": 1}))
    return fig, top3.to_dict("records")


if __name__ == "__main__":
    app.run(debug=True)
```

- 10) At start-up the filter still runs once (`n_clicks=0`): the page shows the whole year. Moving the slider or ticking a box changes nothing until Apply is clicked. Add `prevent_initial_call=True` to skip the first run; then the Store stays empty until the first click, so every reader needs a guard for `None` (`if not stored: …`).
- 11) `start_date` and `end_date` arrive as **text** (`"2025-06-01"`). `df["date"].between(start, end)` works because pandas compares a date column with ISO text; to calculate with them, convert them with `pd.to_datetime(start)`.
- 12) No callback changes: the components keep their ids, and the content of both tabs is in the layout (the hidden tab is just not shown).
- 13) a) A fixed map gives each region the same colour in every chart and after every filter; plotly's default colours follow the order in which categories appear, so unticking a region could recolour the others. b) Knaflic ch. 4, focus attention: grey is restraint, one colour points at the message ("Aarhus Harbour has the most visits").
