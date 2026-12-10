# Guided solution - FjordFerry mock exam (Part A)

Use this to study, not to copy. Try the assignment yourself first. When you are stuck,
open ONE step, read its `# NEW:` comments, close it and carry on yourself.

Run each step from inside this folder (it reads `../data/`):

    uv run 01_data.py          # prints a check
    uv run 02_layout.py        # and so on; open http://127.0.0.1:8050, Ctrl-C to stop

| Step | File | Assignment task |
|---|---|---|
| 1 | `01_data.py` merge, Unknown, helper | Data preparation, helper function |
| 2 | `02_layout.py` controls, KPI placeholders | Structure and layout, controls |
| 3 | `03_filter_store.py` Store, filter, KPIs | Filter callback and Store, KPI row |
| 4 | `04_section1.py` line chart | Section 1 |
| 5 | `05_section2.py` bar chart | Section 2 |
| 6 | `06_complete.py` captions | Captions |
| 7 | `07_polished.py` styling, helpers | Polished reference: same logic as step 6, plus chart styling, fixed colours and a layout built from small pieces |

Steps 1-6 build on each other; step 7 is the polished reference version of step 6. Compare your KPIs with step 6: 2,650,824 passengers,
2.8 % cancellation, 4.9 min average delay.

Part B hints and model answers: `part-b-guide.md`.

## The 3 most common mistakes

1. `how="inner"` in the merge: route R7 vanishes and every total is too low. Use `how="left"`.
2. Returning a DataFrame from the filter callback: a Store only holds JSON. Use `to_json` and read it back.
3. Missing brackets in a mask: `(a >= 1) & (b <= 2)`, not `a >= 1 & b <= 2`.
