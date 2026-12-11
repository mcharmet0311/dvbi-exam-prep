# 3 · plotly express charts

`import plotly.express as px`. The function picks the mark; the first argument is a (long) DataFrame; the other arguments map **column names** to channels. Every `px` call returns a `go.Figure`, so `fig.update_layout(...)` works on it.

## One-liners

| Chart | When | Code |
|---|---|---|
| Line | a trend over time | `px.line(d, x="date", y="visits", color="region")` |
| Bar | compare categories | `px.bar(d, x="center_name", y="visits", color="format")` |
| Horizontal bar | long category names, rankings | `px.bar(d, x="visits", y="center_name", orientation="h")` |
| Grouped / stacked bars | two categories | `px.bar(d, x="month", y="visits", color="region", barmode="group")` (default `"relative"` = stacked) |
| Histogram | distribution of one number | `px.histogram(d, x="avg_session_min", nbins=30, color="region")` |
| Box | distribution per group | `px.box(d, x="region", y="visits")` |
| Scatter | relation of two numbers | `px.scatter(d, x="visits", y="revenue_dkk", color="format", trendline="ols")` (`ols` needs statsmodels) |
| Pie | parts of a whole, few slices (weak: angles are hard to read) | `px.pie(d, names="region", values="visits")` |
| Small multiples | one chart per category | `px.line(d, x="date", y="visits", facet_col="region", facet_col_wrap=2)` |

`px.histogram(d, x="region", y="visits", histfunc="sum")` sums instead of counting rows.

## Sorting and order

```python
per_center = per_center.sort_values("visits", ascending=False)   # sorted bars
fig.update_layout(xaxis={"categoryorder": "total descending"})    # sort with colours
px.bar(..., category_orders={"region": ["North", "Central", "South", "Unregistered"]})
```

With `color=`, each colour is its own trace and plotly may group the bars by colour: `categoryorder` keeps the whole axis sorted. For a horizontal bar, sort **ascending** so the largest ends up on top.

## Labels, colours, size

```python
fig = px.line(d, x="date", y="visits", color="region",
              labels={"date": "", "visits": "Visits", "region": "Region"},
              title="Visits per week",
              color_discrete_map={"North": "#1f77b4", "South": "#ff7f0e"},
              markers=True)
fig.update_layout(height=300, margin={"l": 40, "r": 10, "t": 40, "b": 30},
                  legend={"orientation": "h", "y": -0.25, "title": None},
                  plot_bgcolor="white")
fig.update_yaxes(rangemode="tozero", gridcolor="#eee")  # bars/lengths start at 0
fig.update_xaxes(showgrid=False)
fig.update_traces(marker_color="#1f77b4")               # one colour for all bars
```

- `labels={column: "Axis title"}` renames axis/legend titles; `""` hides one.
- `color_discrete_map` fixes a colour per category, the same in every chart (a reader shouldn't have to re-learn the key). `color_discrete_sequence=["#1f77b4"]` gives one colour.
- Highlight one series: grey for the rest, one colour for the point (pre-attentive focus).
- Title cut off at the top: the title sits in the top margin, and `margin={"t": 20}` is too small for it. Use `margin={"t": 50}`, or no `title=` and an `html.H5(...)` above the graph in the card (cleaner). Same for the empty "No data" figures.
- Fixed height: `height=300` in `px.*(...)` or `update_layout`. In Dash, `dcc.Graph(style={"height": "300px"})` also works.
- Hover: `hover_data=["center_name", "campaign"]`.

## Empty figures (empty selection)

```python
if d.empty:
    return px.line(title="No data for this selection")
```

A figure with only a title. Return it with the same height, so the layout doesn't jump.

## Outside Dash

In a script, `fig.show()` opens the chart (Positron: the Plots pane or the browser). In Dash, **never** `fig.show()`: return `fig` to `Output("graph-id", "figure")`.

## Graph objects (only if needed)

```python
import plotly.graph_objects as go
fig = go.Figure()
fig.add_trace(go.Scatter(x=daily.index, y=daily.values, mode="lines", name="daily"))
fig.add_trace(go.Scatter(x=avg.index, y=avg.values, mode="lines", name="7-day avg"))
fig.add_hline(y=500, line_dash="dot")          # a reference line (also on px figures)
```
