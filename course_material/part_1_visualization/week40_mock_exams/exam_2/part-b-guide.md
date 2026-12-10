# Part B -- how to think, and a model answer

Write your own answer first. Marks go for meaning, not wording.

## B1 -- Dash concepts

**Think:** which components should make the callback run, and which should only be read when it runs?

**Model answer.**
- (a) An `Input` triggers the callback when it changes. A `State` is read when the callback runs but never triggers it. The title text box is a `State`; the Download button (its `n_clicks`) is an `Input`, so the title is only used on a click.
- (b) A decorator is a function that takes a function and returns it wrapped or registered; `@` is shorthand for that. `@callback(...)` registers the function with Dash, linking its Output and Input. Without it Dash never calls the function, so the graph never updates.
- (c) The data is filtered once and shared by all KPIs and sections. A Store only holds JSON-compatible data, so the DataFrame must be converted (`to_json`) and rebuilt in each callback (`read_json`, dates restored).

## B2 -- Code reading and errors

**Think:** read the traceback from the bottom (what), then the file/line (where). For `print`, trace the code by hand.

**Model answer.**
- (a) `render_section2` failed, on line 112. The column `availability` does not exist; the real name is `availability_pct`. Fix the column name. Only that callback's outputs (`s2-graph`, `s2-table`) fail; the filter, KPIs and other sections keep working.
- (b) `2 of 4 above 0.5`, then `1 of 4 above 1`, then `0 of 0 above 0.5` (0.5 is not above 0.5, and an empty list simply gives zero).
- (c) Python does not enforce hints. `"abc"` fails on its own with a `TypeError` when `"a" > 0.5` is compared. Hints document what you intend and let editors and checkers warn you.
