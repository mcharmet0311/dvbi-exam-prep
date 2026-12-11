# 2 · The dashboard (exercises 4–7)

## Exercise 4: a first app (10 min)

In `ex_dash/first_app.py`: a page with the title "FitHub", a Dropdown of the centre **names** (the Unregistered one included, sorted, first one selected, not clearable), and a line chart of that centre's daily visits underneath. One callback. Run it and change the centre.

- Then: what happens in the page when the app starts, before you touch the Dropdown? Why?

## Exercise 5: controls, Store, KPIs (20 min)

Start `ex_dash/app.py` (you may copy the cheatsheet's template, chapter 7, or start from your exercise 4). Data preparation as in exercise 1, with `revenue_per_visit` from exercise 1e.

- a) A title "FitHub Monitor" and a **controls row**: a RangeSlider for the months (1–12, marks Jan…Dec, whole year selected, `md=8`) and a Checklist of the four regions (all ticked, inline, `md=4`).
- b) A `dcc.Store(id="filtered")` and **one** filter callback: months in range **and** region ticked → the Store.
- c) A **KPI row** of four cards (`md=3`): Visits, Revenue (DKK), Revenue per visit (DKK, 1 decimal, use the helper), Net new members (with sign, e.g. +2,786). Filled by one callback that reads the Store.
- d) Check: whole year, all regions; and June–August, South only. Write down the four numbers of each.

## Exercise 6: two sections (25 min)

Under the KPIs, two cards side by side (`md=6`), each with a title, its own control, a chart of 300 px, and a caption (exercise 7). Both read the Store **plus** their own control.

- a) **Section 1 "Visits over time"**: RadioItems *Monthly* / *Weekly*; a line chart of total visits per region per month (or week).
- b) **Section 2 "Centres compared"**: RadioItems *Visits* / *Revenue*; a bar per centre of that total, sorted highest first, coloured by format.
- c) In section 2, under the chart: a DataTable of the **top 3 centres by new members**, with columns centre, new members (sum) and average session (mean of avg_session_min, 1 decimal). Use named aggregation. Which three are on top for the whole year?

## Exercise 7: finish (10 min)

- a) A caption (`html.P`, `className="small text-muted"`) under each chart: what it shows and how to read it, 1–2 sentences.
- b) Axis titles in words, no column names; no legend title where it says nothing new.
- c) Untick all four regions, and set the slider to one month. Nothing may crash: the KPIs show "–" and the charts an empty figure with a title.
- d) Your app now has: a merge that keeps every row, a helper with type hints and a docstring, controls, a Store, KPIs, two sections, a table, captions and empty-selection guards. That is a complete Part A. Compare it with the answer app (chapter 4) only now.
