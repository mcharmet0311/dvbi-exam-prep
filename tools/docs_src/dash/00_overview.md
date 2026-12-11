# 1 · Where to look + the rules that matter

Covers part 1 of the course (weeks 36–39): Python, pandas, plotly express, Dash and dash-bootstrap-components, plus the theory for Part B. Q4 is 30 % of the exam: about **70–75 minutes**.

## Which chapter for which task

| Task | Chapter |
|---|---|
| Load CSVs, merge with a lookup (left + fillna), filter with a mask, group, resample, top N | 2 |
| A helper function with type hints and a docstring | 2 |
| A chart: line, bar, histogram, scatter, box, pie; colours, labels, sorting, height | 3 |
| App skeleton, dbc grid, KPI cards, components (Dropdown, Checklist, RadioItems, RangeSlider, DataTable…) | 4 |
| Callbacks: Input/Output/State, several outputs, the filter → Store → sections pattern | 4 |
| Error overlay, traceback, "not JSON serializable", KeyError… | 5 |
| Part B: Input vs State, decorator, Store, type hints, classes; data-viz theory; captions | 6 |
| A complete app to copy and adapt | 7 |

## What a Q4 looks like (both mock exams)

Two CSVs: a **fact table** (one row per thing per day) and a **lookup table** (one row per thing) that does not cover every key. One Dash app, `app.py`, run with `uv run python app.py`:

| Part A task | What it means | Chapter |
|---|---|---|
| Layout | Controls row → KPI row → two sections side by side (`dbc.Col(md=6)`), charts with a fixed height (300 px) | 4, 7 |
| Data preparation | `merge(..., how="left")`, then `fillna` for the missing lookup rows ("Unknown", "Unregistered", the key as name) | 2 |
| Helper function | `def f(data: pd.DataFrame) -> float:` with a docstring; use it in the KPIs | 2 |
| Shared controls + filter callback | A `RangeSlider` (months 1–12) + a `Checklist`; **one** callback filters with a mask and writes to a `dcc.Store`; everything else reads the Store | 4 |
| KPI row | 3–4 numbers from the Store, formatted (`f"{x:,.0f}"`) | 4 |
| Sections | A chart each, with a section control (`RadioItems`/`Checklist`) that changes it; maybe a `DataTable` | 3, 4 |
| Captions | 1–2 sentences under each chart: what it shows, how to read it | 6 |

Part B: 2 questions in your own words: Dash concepts (Input vs State, decorator, Store) and code reading (an error overlay, what a callback displays, what `print` prints, type hints). Model answers in chapter 6.

## Time plan for Q4 (~75 min)

| Minutes | Do |
|---|---|
| 0–5 | Read the whole task; note column names and the key; check which key is missing from the lookup |
| 5–15 | Data: load, merge left, fillna, helper. `print` the row counts (merged = fact rows) |
| 15–30 | Copy the template (ch. 7): layout, controls, Store, filter callback, KPIs. Run it |
| 30–55 | Section 1 and 2, one at a time, run after each |
| 55–65 | Captions, labels, height, empty-selection guard |
| 65–75 | Part B; screenshots |

Run often: `uv run python app.py`, open `http://127.0.0.1:8050`, Ctrl+C to stop. With `debug=True` the app reloads when you save, and errors show in the browser: the **Errors** button in the debug bar, bottom right (chapter 5).

## Ten traps

1. `merge` defaults to `how="inner"`: rows whose key is missing from the lookup **disappear**, every total is too low. Use `how="left"`, then `fillna`.
2. A mask needs **brackets** around each condition: `(a >= 1) & (b <= 2)`. Use `&`, `|`, `~`, never `and`/`or`.
3. A `dcc.Store` holds JSON, not a DataFrame: `to_json(orient="split", date_format="iso")` in, `pd.read_json(io.StringIO(s), orient="split")` out, then `pd.to_datetime` on the date column again.
4. Every component `id` used in a callback must exist in the layout, spelled the same. One Output can belong to only one callback.
5. A callback returns **one value per Output**, in the same order.
6. An empty selection (no region ticked) must not crash: check `if d.empty:` and return placeholders/an empty figure.
7. `Checklist`/`Dropdown(multi=True)` give a **list**; `RadioItems`/`Dropdown` give one value; `RangeSlider` gives `[low, high]`.
8. pandas returns new objects: `df["x"] = pd.to_datetime(df["x"])`, not just `pd.to_datetime(df["x"])`.
9. Read dates with `parse_dates=["date"]`, otherwise `.dt.month` and `resample` fail.
10. `app.run(debug=True)` belongs at the end, under `if __name__ == "__main__":`. Port in use? Stop the old app (Ctrl+C) first.
