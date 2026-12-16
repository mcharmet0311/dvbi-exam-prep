# 6 · Part B: concepts and model answers

Part B asks for explanations "in your own words": 3–6 sentences, with an example from your app. Below: what the course taught, then model answers to adapt.

## Dash concepts

**Input vs State.** An `Input` triggers the callback: when its value changes, Dash runs the function. A `State` is only *read*: its current value is passed in, but changing it does not run the callback. Use State when the value should only count at a moment chosen by something else: a text box or several dropdowns that apply only when a "Submit"/"Apply" button (the Input, `n_clicks`) is clicked.

Tracing a callback with State (example):

```python
@callback(Output("msg", "children"),
          Input("city-dd", "value"), State("comment", "value"))
def show(city, comment):
    return f"{city}: {comment}"
```

Start: city "Aarhus", comment "fine". Page load → `Aarhus: fine` (every callback runs once at load). Edit comment to "busy" → nothing changes (State doesn't trigger). Change city to "Odense" → `Odense: busy` (the latest State is read now). Edit comment to "quiet" → still `Odense: busy`.

**Decorator / `@callback`.** A decorator is a function that takes a function and returns a (usually enhanced) function; the `@name` line above `def` applies it. `@callback(Output(...), Input(...))` *registers* my function with Dash, together with which component properties it reads and writes. I never call the function myself: Dash calls it, on page load and every time one of the Inputs changes, passes the Input values as arguments, and puts the return value into the Output. Without the decorator the function is just defined and never runs, so the chart stays empty.

**Why a `dcc.Store`.**
- The filter is applied **once**, in one callback; every KPI and section reads the same filtered rows, so they always agree, and a change to the filter logic is made in one place.
- Less repeated code and less repeated work (the sections don't each filter the full table).
- Sharing through a global variable is not safe: callbacks run at unpredictable times (and possibly at the same time, for several users); the Store keeps the state in the browser, per user.
- Restriction: a Store holds **JSON** (text, numbers, lists, dicts), not a DataFrame. Convert on the way in (`to_json`) and rebuild on the way out (`pd.read_json(io.StringIO(...))`, re-parse dates).

**What happens when a callback fails.** Only that callback's Outputs are not updated (they keep their old value or stay empty); the error overlay names the callback and the line; the other callbacks and the rest of the page keep working.

**Layout vs callback.** The layout declares the components and their ids once, when the app starts; callbacks connect component properties (Input → Output) and run on events. Dash builds the dependency graph of all callbacks at startup.

## Python concepts

**Type hints.** `def share(values: list[float], limit: float = 0.5) -> str:` documents that `values` should be a list of floats and that the function returns a string. Python does **not** check hints at run time: calling it with a string still runs, and it fails (or gives nonsense) only where the code actually does something the wrong type can't do (e.g. comparing `"a" > 0.5` → `TypeError`). Hints are for the reader, the editor (autocomplete, warnings) and checkers like mypy.

**Docstring.** The string on the first line inside a function: what it does, its arguments and its result, for humans and tools (`help(f)`, hover in Positron). Neither docstrings nor hints are enforced.

**Reading code that prints.** Work it out line by line on paper: what each argument is (positional vs `name=value`, defaults), what the list/loop produces, then the f-string. Watch: an empty list (`len([]) == 0`, no division), `>` vs `>=`, integer vs float formatting (`f"{1}"` → `1`, `f"{1.0}"` → `1.0`).

**Classes (w39-2).** A class is a blueprint; an object (instance) is built from it. `__init__(self, ...)` sets the attributes; `self` is the object itself; methods are functions on the object (`report.total()`). Class attributes are shared by all objects, instance attributes are per object. Inheritance: `class Sub(Parent):` reuses and extends, `super().__init__(...)`.

**Functions.** `return` hands a value back; `print` only shows it. A function without `return` gives `None`. Prefer parameters over globals: the result then depends only on what goes in.

**More type hints (w39-2).** `dict[str, int]` (keys str, values int), `tuple[float, float]`, `list[dict[str, float]]`; `-> str | None` = returns a str **or None** (e.g. `managers.get(region)` when the key is missing: handle it); `-> None` = returns nothing, as on `def __init__(self, region: str, revenue: list[float]) -> None:`.

**Scope (w37-1).** A name assigned inside a `def` is local: after the call, `print(margin)` gives `NameError: name 'margin' is not defined`. A function can *read* a global, but if the global changes the result changes too; callbacks should never depend on a global that changes. Pass it as a parameter.

**Mutable vs immutable (w36-2).** `b = a` on a list or dict = two names for **one** object: `a.append(3)` also changes `b` (`[1, 2, 3]`). Copy with `b = a.copy()` (a data frame: `df.copy()`, so a helper doesn't change its input). str, int, float and tuple are immutable: `s.upper()` returns a new string; `t[0] = 0` → `TypeError: 'tuple' object does not support item assignment`.

**List comprehension.** `[v for v in values if v > 0.5]` keeps the matching items (`[0.2, 0.7, 0.9]` → `[0.7, 0.9]`): the same as a for loop with `if` and `append`. Dropdown options: `[{"label": r, "value": r} for r in regions]`.

**Modules (w37-1).** Every `.py` file is a module named after the file. `import greeting` → `greeting.greet()`; `from greeting import greet` → `greet()`; a class the same way (`from region_report import RegionReport`). The file must sit next to `app.py`.

## Data visualisation (w36-1, Knaflic ch. 3–4)

| Idea | Meaning | In a dashboard |
|---|---|---|
| Exploration vs presentation | Exploring: for yourself, quick. Presenting: for an audience, labelled, focused | The exam app presents: titles, axis labels, units, captions |
| Pre-attentive attributes | Colour (hue), size, position, orientation, shape… are seen in ~200 ms, before conscious reading; one distinct feature pops out, combinations don't | One highlight colour, the rest grey |
| Channel precedence | position > length > angle > area > colour | Bars and lines over pies |
| Gestalt principles | The eye groups marks: proximity, similarity, enclosure, connection, continuity, closure | Cards (enclosure) group a KPI; same colour = same category in every chart |
| Top-down perception | Context, goals and expectations change what we see (Ebbinghaus: the same dot looks bigger among small dots) | Show a KPI next to a target or last period; keep scales consistent |
| Declutter (Knaflic ch. 3) | Every mark that carries no information is noise: remove borders, heavy gridlines, rainbow colours, redundant legends | `plot_bgcolor="white"`, faint gridlines, direct labels |
| Focus attention (Knaflic ch. 4) | Use colour/size deliberately to say "look here" | Highlight the top centre; grey is restraint |
| Ugly / bad / wrong (Wilke) | Ugly: unpleasant but correct; bad: hard to read; wrong: misleading (e.g. truncated bar axis, 3-D pie) | Bars start at 0 |
| Chart choice | Trend over time → line; compare categories → (sorted) bar; distribution → histogram/box; relation → scatter; part of whole → stacked bar (pie only for 2–3 parts) | |
| Grammar of graphics | Data + mapping (column → x, y, colour, size, facet) + mark (point, line, bar) | `px.line(d, x=..., y=..., color=...)` |

## Captions (task A8/A6)

Two sentences: **what** the chart shows (measure, unit, grouping, period) + **how to read it** (what high/low, a longer bar, a peak means), ideally the main pattern.

- Line: "Total visits per region in each week of the selected months. Each line is a region; a higher line means more visits, and the July dip shows the summer holidays."
- Sorted bar: "One bar per centre, sorted from most to fewest visits and coloured by format. Compare bar lengths: the Premium centres carry most of the traffic."
- Histogram: "How the average session length is spread across all centre-days. Each bar counts the days in that range; most days lie between 50 and 60 minutes."

A caption can be a fixed `html.P(...)` under the chart, or an Output of the section callback when it should mention the current selection.
