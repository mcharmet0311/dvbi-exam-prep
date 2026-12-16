# 2 · pandas for the dashboard

All snippets tested with pandas 3.1 (Dec 2026). `df` is the merged fact table, `d` the filtered rows inside a callback.

## Load and look

```python
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"     # works from any folder
visits = pd.read_csv(DATA / "visits.csv", parse_dates=["date"])
centers = pd.read_csv(DATA / "centers.csv")

visits.shape, visits.dtypes, visits.head(), visits.describe()
visits["center_id"].unique()                 # which keys?
set(visits["center_id"]) - set(centers["center_id"])   # keys missing from lookup
```

The first four moves on any DataFrame: `.shape`, `.head()`, `.dtypes`, `.describe()`. Without `parse_dates`, `date` is text: no `.dt.month`, no `resample`, no date filter.

The texts `None`, `NA`, `NaN`, `null` and empty cells in a CSV are read as **missing** (NaN): a category called "None" vanishes from `groupby`. Fix: `df["campaign"] = df["campaign"].fillna("None")`, or `read_csv(..., keep_default_na=False)`.

## Merge with the lookup: left + fillna

```python
df = visits.merge(centers, on="center_id", how="left")   # every fact row stays
df["region"] = df["region"].fillna("Unregistered")
df["center_name"] = df["center_name"].fillna(df["center_id"])  # key as name
print(len(visits), len(df))                               # must be equal
print(df["region"].value_counts())                       # rows per label: "Unregistered" must appear
```

| `how=` | Keeps |
|---|---|
| `"inner"` (**default**) | only keys in both tables: unmatched fact rows **disappear** |
| `"left"` | every row of the left (fact) table; lookup columns become NaN where no match |
| `"right"` / `"outer"` | every row of the right table / of both |

Different key names: `merge(other, left_on="site", right_on="site_id", how="left")`. A lookup with duplicate keys multiplies rows: check `len` before and after.

## New columns

```python
df["month"] = df["date"].dt.month             # 1-12; also .dt.year, .dt.day_name()
df["margin"] = df["revenue"] - df["cost"]      # column arithmetic, row by row
df["share_pct"] = df["part"] / df["total"] * 100
df["band"] = pd.cut(df["visits"], bins=[0, 200, 400, 2000],
                    labels=["low", "mid", "high"])
df["busy"] = df["visits"].apply(lambda v: "busy" if v > 400 else "normal")
```

## Filter with a mask

```python
mask = (df["month"].between(3, 8)) & (df["region"].isin(["North", "South"]))
d = df[mask]                                   # or df.loc[mask, ["date", "visits"]]
df[~df["region"].isin(["Unregistered"])]       # ~ = not
df[(df["campaign"] == "Student") | (df["visits"] > 600)]   # | = or
df[df["date"] >= "2025-07-01"]                 # dates compare with ISO text
```

Each condition in **brackets**; `&` and, `|` or, `~` not. `between(a, b)` includes both ends. Without brackets: *ValueError: The truth value of a Series is ambiguous* or a TypeError.

## Group and aggregate

```python
df.groupby("region")["visits"].sum()                       # Series
df.groupby("region", as_index=False)["visits"].sum()       # DataFrame (for px)
df.groupby(["month", "region"], as_index=False)["visits"].sum()
df.groupby("region")["visits"].agg(["sum", "mean", "max"])

summary = (df.groupby("center_name", as_index=False)      # named aggregation
             .agg(total_visits=("visits", "sum"),
                  mean_session=("avg_session_min", "mean"),
                  days=("visits", "count")))

summary.sort_values("total_visits", ascending=False).head(3)   # top 3
summary.nlargest(3, "total_visits")                            # same
df.groupby("region")["visits"].sum().idxmax()                  # label of the max
df["share"] = df["visits"] / df.groupby("region")["visits"].transform("sum")
```

Summary statistics as a table (for a DataTable or a caption), from the w39-3 review:

```python
stats = (df["power_mwh"].agg(["mean", "median", "std"]).round(2)
         .rename("value").reset_index().rename(columns={"index": "statistic"}))
# columns: statistic | value  (rows mean, median, std)
df = df.rename(columns={"alarms": "Total alarms"})     # rename some columns
```

Named aggregation: `new_name=("column", "function")`; functions `sum`, `mean`, `median`, `count`, `min`, `max`, `std`, `nunique`.

## Time series: resample

```python
daily = df.groupby("date")["visits"].sum()                  # index = date
weekly = daily.resample("W").sum()                          # weeks ending Sunday
monthly = daily.resample("MS").sum()            # month start ("ME" = month end)

# per group over time (a column per region -> long table for px.line):
by_week = (df.set_index("date").groupby("region")["visits"]
             .resample("W").sum().reset_index())
daily.rolling(7).mean()                                     # 7-day moving average
```

**Index-free (easiest, like SQL `group by date_trunc('month', date)`)**: gives ordinary columns `region | date | visits`, ready for `px.line` (tested: same result as `by_week` style above):

```python
monthly = df.groupby(["region", pd.Grouper(key="date", freq="MS")],
                     as_index=False)["visits"].sum()        # freq="W" for weeks
```

The index = the row labels. `as_index=False` keeps group columns as columns; without it they become the index and you need `reset_index()` to get them back as columns for plotly.

`resample` needs a datetime **index** (`set_index("date")`), or `df.resample("W", on="date")`. Old codes `"M"`/`"Y"` fail in pandas 3: use `"ME"`/`"MS"`, `"YE"`.

## Reshape

```python
pivot = df.pivot_table(index="month", columns="region", values="visits",
                       aggfunc="sum")
pivot.reset_index().melt(id_vars="month", var_name="region", value_name="visits")
```

plotly express wants **long** data (one row per point, a column for the colour group): `groupby(..., as_index=False)` gives that directly.

## Numbers for KPIs and text

```python
f"{1234567.891:,.0f}"    # 1,234,568      thousands separator, no decimals
f"{0.0283:.1%}"          # 2.8%           percentage of a fraction
f"{4.8765:.1f} min"      # 4.9 min
f"{2786:+,}"             # +2,786         sign shown
round(x, 2), df["col"].round(1)
```

numpy numbers (`np.int64`) format the same way; `int(x)` / `float(x)` if a component complains.

## A helper function with type hints and a docstring

```python
def revenue_per_visit(data: pd.DataFrame) -> float:
    """Return total revenue divided by total visits (DKK per visit).

    Returns 0.0 for an empty selection instead of dividing by zero.
    """
    total = data["visits"].sum()
    if total == 0:
        return 0.0
    return data["revenue_dkk"].sum() / total


def add_margin(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of data with a margin_dkk column (revenue minus cost)."""
    out = data.copy()                       # don't change the caller's frame
    out["margin_dkk"] = out["revenue_dkk"] - out["cost_dkk"]
    return out
```

Use it where the number is needed (KPI callback, captions), so the formula lives in one place. Type hints document what goes in and out; Python does **not** check them at run time.
