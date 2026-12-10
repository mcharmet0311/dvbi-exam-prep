# GreenGrid mock exam -- guided solution (study aid)

**How to use it.** Try the task yourself first, under exam conditions if you can. Stuck? Open only the *next* step file, read the `# NEW:` comments, close it, and carry on alone. Do not read ahead. Then compare your final app with `06_complete.py` and your Part B answers with `part-b-guide.md`.

Each step is a complete program that adds a little to the previous one. Compare two steps with `diff -u 03_store_kpis.py 04_section1.py`.

| Step | File | Covers |
|---|---|---|
| 1 | `01_data.py` | A1 merge and label, `add_margin` helper |
| 2 | `02_layout.py` | A2 controls, KPI boxes (layout only) |
| 3 | `03_store_kpis.py` | A2 filter callback + Store, A3 KPIs |
| 4 | `04_section1.py` | A4 Section 1 |
| 5 | `05_section2.py` | A5 Section 2 |
| 6 | `06_complete.py` | A6 captions; A7 code quality is the whole file |
| 7 | `07_polished.py` | Polished reference: same logic as step 6, plus styling and layout helpers |

**Run** (from inside this folder, shared course environment; data is read from `../data/`):

    uv run 06_complete.py        # then open http://127.0.0.1:8050
    uv run 01_data.py            # step 1 only prints a check

**Three most common mistakes**
1. Inner merge (the default) silently drops GG-09: you get 2,555 rows instead of 2,920. Use `how="left"`.
2. Putting a DataFrame straight into `dcc.Store`, or forgetting to rebuild it and convert `date` back to dates.
3. Using `mean` where `sum` is needed (or the reverse) in the KPIs, or wiring a section to the raw data instead of the Store.

Check: full-year KPIs are 323,135 MWh; 95,499,631 DKK; 96.9 %; 3,356 alarms.
