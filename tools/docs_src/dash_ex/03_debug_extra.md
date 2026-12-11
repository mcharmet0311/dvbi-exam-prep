# 3 · Debugging, Part B and extras (exercises 8–13)

## Exercise 8: fix a broken app (15 min)

`ex_dash/buggy_app.py` (copied in the setup) has **7 bugs**. Run it (`uv run python buggy_app.py`, port **8051**, so it can run next to your app.py) and fix them **one at a time**: read the error, fix, save (the page reloads), reload the page, repeat.

- Errors: the debug bar at the bottom right → **Errors** → click an entry to see the message and the traceback.
- Two bugs give **no error**: one shows up as a missing bar and too-low totals, one only when you untick every region.
- For each bug write down: the message (or symptom), the line, the fix.

When all seven are fixed, the whole year with all regions shows 773,616 visits and 62,657,779 DKK, and "Busiest: Aarhus Harbour".

## Exercise 9: Part B questions (15 min)

Answer in your own words, 3–6 sentences each, on paper or in a text file. Then compare with chapter 4.

- a) Input vs State. Given:

```python
@callback(Output("out", "children"),
          Input("center-dd", "value"),
          State("note", "value"))
def show(center, note):
    return f"{center} – {note}"
```

The page starts with center "Vejle Fjord" and note "ok". Then the user: 1) types "crowded" in the note box; 2) picks "Esbjerg West"; 3) types "quiet"; 4) picks "Vejle Fjord". What does `out` show at the start and after each step?

- b) What does `@callback(...)` above a function do? What would happen in your app if you deleted that line above `update_kpis`?
- c) Why does your app filter once into a `dcc.Store` instead of filtering in every callback, or keeping the filtered frame in a global variable? What can a Store hold, and what did you see in exercise 8 when that rule was broken?
- d) What do these lines print? Explain each.

```python
def share_above(values: list[float], limit: float = 50) -> str:
    """Return the share of values above limit, as a percentage text."""
    above = [v for v in values if v > limit]
    return f"{len(above) / len(values):.0%} above {limit}"

print(share_above([40, 55, 70, 30]))
print(share_above([60.5, 20], limit=60))
print(share_above(["80", "10"]))
print(share_above([]))
```

- e) The Errors list shows: `Callback error updating kpi-visits.children…kpi-net.children` with `KeyError: 'visit'` and the traceback line `File "app.py", line 131, in update_kpis`. What is broken, where, and why do the charts still work?
- f) Your section 2 bar chart: name the pre-attentive attribute it uses and what for; why a sorted bar and not a pie; one thing you would remove or change to declutter it.

## Exercise 10 (extra): State and an Apply button (10 min)

Copy `app.py` to `app_apply.py`. Add a `dbc.Button("Apply", id="apply", n_clicks=0)` to the controls row. The filter callback should run only when the button is clicked: the button is the Input, the slider and checklist become State. What do you see at start-up, and what when you move the slider without clicking?

## Exercise 11 (extra): a date picker (10 min)

In `app_apply.py` (or a copy of app.py), replace the month RangeSlider by a `dcc.DatePickerRange` (1 Jan – 31 Dec 2025). Filter on `date` between the start and end date. What type do `start_date` and `end_date` have in the callback?

## Exercise 12 (extra): tabs (15 min)

Put the two sections in `dbc.Tabs` (tabs "Over time" and "Centres") instead of side by side: one `dbc.Tab` per section, its content inside the tab. Does any callback have to change?

## Exercise 13 (extra): colours with a message (10 min)

- a) Define `REGION_COLORS = {"Central": …, "North": …, "South": …, "Unregistered": "#999999"}` and use it in section 1 with `color_discrete_map`. Why is a fixed map better than plotly's default order?
- b) In section 2, make all bars grey except the centre with the highest value (one highlight colour), and say so in the caption. Which Knaflic idea is this?
