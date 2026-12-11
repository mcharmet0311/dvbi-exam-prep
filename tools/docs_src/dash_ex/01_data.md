# 1 · Data, pandas and charts (exercises 1–3)

## Exercise 1: load, merge, helper (10 min)

In `ex_dash/prep.py`:

- a) Load both CSVs, the dates as dates. Print the shape of each.
- b) Which `center_id` in visits is missing from centers? Find it with code, not by looking.
- c) Merge with the default `merge(centers, on="center_id")` and with `how="left"`. Print both row counts. Which one is right for a dashboard, and why?
- d) After the left merge: fill the missing `region` with `"Unregistered"`, `format` with `"Unknown"`, and `center_name` with the centre's id. Add a `month` column (1–12).
- e) Write `revenue_per_visit(data)`: total revenue divided by total visits. Give it type hints and a docstring, and make it return `0.0` for an empty frame instead of crashing. Print it for the whole year (2 decimals) and for `df.iloc[0:0]`.

## Exercise 2: pandas questions (15 min)

Same file, on the merged `df`. Print each answer.

- a) Total visits per region, largest first.
- b) The busiest and the quietest month (total visits). Why could that be?
- c) Days in the Central region, June–August, with the Summer campaign: how many rows, how many visits? (One mask, three conditions.)
- d) Per centre: `total_visits`, `mean_session` (mean of avg_session_min) and `days` (number of rows), with named aggregation. Show the top 3 by total visits. Which centre has fewer days than the others, and why?
- e) Weekly total visits for the whole chain (resample): how many weeks, and which week was the busiest?
- f) Net new members (new_members − cancellations) per region.

## Exercise 3: charts (15 min)

In `ex_dash/charts.py` (load and merge as in exercise 1, or `from prep import df`), make each chart with plotly express and look at it with `fig.show()`:

- a) A line chart of **monthly** visits per region (one line per region). Axis titles without the column names ("Visits", no x title).
- b) A bar chart of total visits per centre, sorted from highest to lowest, coloured by format, 300 px high.
- c) A histogram of `avg_session_min` (30 bins). What is the typical session length?
- d) A box plot of daily visits per format. Which format varies most?
- e) Change a) into a weekly chart. Which is easier to read, and when would you want the weekly one?
