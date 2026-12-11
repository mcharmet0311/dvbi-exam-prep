# 5 · Errors and debugging

## Reading an error

- **In the browser** (debug mode): Dash 4 shows a bar at the bottom right (`Errors 2 · Callbacks · v4.5.2 · Server`). Click **Errors**, then an entry (`Callback error updating filtered.data`) to open the message and the traceback. Other callbacks keep working; the Outputs of the failed callback are not updated and **keep their old values** (a KPI can show the previous selection: don't trust it while there is an error).
- In debug mode a callback's traceback is shown in the browser, **not** in the terminal.
- **In the terminal**: errors at startup (before the page loads) appear only there, e.g. a typo in the layout, a missing import or a missing file. The page then doesn't load at all.
- **A traceback**: read the **last line** first (error type + message), then go up to the last line that is in *your* file (`File "app.py", line 112, in update_section2`). That is the line to fix.

## Dash errors

| Message | Cause | Fix |
|---|---|---|
| `InvalidCallbackReturnValue: … returned a value having type DataFrame which is not JSON serializable` | A DataFrame returned to a Store (or to `children`) | `return df.to_json(orient="split", date_format="iso")`; read with `pd.read_json(io.StringIO(s), orient="split")` |
| `FileNotFoundError: [Errno 2] No such file or directory: '{"columns": ["date", …` (also seen: `OSError: [Errno 22] Invalid argument`, `File name too long`) | `pd.read_json(stored, …)` without `io.StringIO`: pandas 3 takes the JSON text for a file name | `pd.read_json(io.StringIO(stored), orient="split")` |
| `ID not found in layout`: *Attempting to connect a callback Output item to component: "kpi-revenu" but no components with that id exist in the layout* | The id in `@callback` doesn't match the layout (typo) | Same id in both places |
| `Duplicate callback outputs` / `Output … is already in use` | Two callbacks write the same Output | One callback per Output: merge them |
| `SchemaLengthValidationError: Schema: [<Output kpi-visits.children>, …] Expected length: 3, Received value of length 2` | Number of returned values ≠ number of Outputs | One value per Output, same order |
| `TypeError: update() missing 1 required positional argument` / `takes 1 positional argument but 2 were given` | Function parameters ≠ number of Inputs + States | One parameter per Input/State |
| `Invalid argument 'figure' passed into Graph … Expected object` | Returned something that isn't a figure (e.g. `None`, a DataFrame) | Return a `px` figure in every branch |
| Error only when a checklist is emptied | No empty-selection guard (`.idxmax()` / `.iloc[0]` on an empty frame) | `if d.empty: return …` |
| Callback never runs / Output never changes | No Input linked to that control, or the id/property is wrong (`value` vs `values`) | Check ids and property names |
| `OSError: [Errno 98] Address already in use` / port 8050 taken | The app still runs in another terminal | Ctrl+C there, or `app.run(debug=True, port=8051)` |
| Page empty, no error | Layout not set, or the app crashed at start (see the terminal) | Read the terminal output |

## pandas errors

| Message | Cause | Fix |
|---|---|---|
| `KeyError: 'availability'` / `Column not found: …` | Column name misspelled, or the column doesn't exist after a groupby/merge | `print(d.columns)`, use the exact name |
| `ValueError: The truth value of a Series is ambiguous` | `and`/`or` with Series, or a mask without brackets | `(a) & (b)`, `(a) \| (b)` |
| `TypeError: can only concatenate str (not "int") to str` / `unsupported operand` | Text + number: a numeric column read as text, or `"Total: " + total` | `pd.to_numeric(...)`; in text use an f-string |
| `TypeError: '>=' not supported between … 'str' and 'int'` | Comparing a text column with a number | `parse_dates=[...]`, `pd.to_numeric(...)` |
| `AttributeError: Can only use .dt accessor with datetimelike values` | The date column is text | `pd.to_datetime(df["date"])` or `parse_dates` |
| `TypeError: Only valid with DatetimeIndex …` (resample) | `resample` on a frame whose index isn't a date | `set_index("date")` or `resample("W", on="date")` |
| `ValueError: Invalid frequency: M` | Old frequency code in pandas 3 | `"ME"`/`"MS"`, `"YE"` |
| `FileNotFoundError: … data/visits.csv` | Run from another folder | `Path(__file__).resolve().parent / "data"` |
| Totals too low, a category missing | `merge` with default `how="inner"` | `how="left"` + `fillna` |
| `ValueError: attempt to get argmax of an empty sequence` | `.idxmax()` on an empty selection | empty guard |
| `ModuleNotFoundError: No module named 'statsmodels'` | `trendline="ols"` in `px.scatter` | `uv add statsmodels`, or leave the trendline out |
| `ModuleNotFoundError: No module named 'dash'` | Wrong Python (not the project's `.venv`) | Run with `uv run python app.py` from inside the project; Positron: pick the project interpreter |

## Python errors

| Error | Usually |
|---|---|
| `NameError: name 'x' is not defined` | typo, or used before it was assigned, or a missing import (`State`, `io`) |
| `SyntaxError` | missing `:` `)` `,`, or `=` instead of `==` |
| `IndentationError` | mixed/missing indentation after `def`, `if`, `for` |
| `IndexError: list index out of range` | `[0]` on an empty list |
| `TypeError: 'NoneType' object is not subscriptable` | a value is `None` (e.g. an empty Dropdown) |

## Debug moves

1. `print(d.shape, d.columns.tolist())` inside a callback: the output appears in the **terminal**.
2. Test the pandas part outside Dash: run the lines in the Positron console with a fixed selection.
3. Comment out a section's callback to see if the rest works.
4. Positron debugger (scripts): click left of a line number for a breakpoint, ▶ dropdown → *Debug Python File*; F10 step over, F5 continue.
