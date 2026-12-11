# 0 · How to use these exercises

Exercises for Q4: pandas, plotly express, and a Dash dashboard built step by step on a new dataset (FitHub, a chain of fitness centres). Everything runs **locally** in the course uv project; the droplet isn't used. Answers in chapter 4 (tested in December 2026 with Dash 4.5, pandas 3.1, with the real numbers), cleanup in chapter 5.

The mock exams' datasets are **not** used here, so mock exam 1 and 2 stay fresh for afterwards.

## Core and extra

- **Core** (about 2 h 15): exercises 1–9. Data and a helper, pandas, charts, a first app, the full dashboard (Store, KPIs, two sections, captions), a buggy app to fix, Part B questions.
- **Extra** (about 45 min): 10 (State + an Apply button), 11 (date picker instead of the month slider), 12 (tabs), 13 (consistent colours and one highlighted bar).
- Then: **mock exam 1** from a blank file (study plan Day 7), with the cheatsheet's template.

## Setup (5 min)

In a terminal in the project folder (`Data Viz In BI`), make a working folder and copy the data and the buggy app into it.

Windows (PowerShell):

```powershell
New-Item -ItemType Directory ex_dash\data
$src = "cheatsheets_and_exam_prep\Q4 Dash dashboard\exercise_data"
Copy-Item "$src\*.csv" ex_dash\data\
Copy-Item "$src\buggy_app.py" ex_dash\
```

Mac:

```bash
mkdir -p ex_dash/data
src="cheatsheets_and_exam_prep/Q4 Dash dashboard/exercise_data"
cp "$src"/*.csv ex_dash/data/
cp "$src/buggy_app.py" ex_dash/
```

After the setup, `ex_dash/` holds only `data/` and `buggy_app.py`: **you create every other file yourself** (`prep.py` in exercise 1, `charts.py`, `first_app.py`, `app.py` later). `ex_dash/` is in `.gitignore`: it is never committed. Open the project folder in Positron and make the new files in `ex_dash/`. Run a script from that folder: `cd ex_dash`, then e.g. `uv run python prep.py` (uv finds the project's environment in the parent folder). Every script finds the data with `DATA = Path(__file__).resolve().parent / "data"`.

## The data

`data/centers.csv`: one row per centre (7 rows), the lookup table.

| Column | Example | Meaning |
|---|---|---|
| center_id | C1 | key |
| center_name | Aarhus Harbour | |
| city | Aarhus | |
| region | Central | Central, South or North |
| format | Premium | Premium, Basic or Studio |
| opened_year | 2018 | |

`data/visits.csv`: one row per centre per day in 2025 (2,861 rows), the fact table.

| Column | Example | Meaning |
|---|---|---|
| date | 2025-01-01 | day |
| center_id | C1 | key; **C8** (opened 1 March 2025) is **not** in centers.csv |
| visits | 721 | check-ins that day |
| new_members | 14 | sign-ups |
| cancellations | 5 | memberships ended |
| avg_session_min | 57.9 | average time in the centre (minutes) |
| revenue_dkk | 74744.0 | revenue that day (DKK) |
| campaign | No campaign | No campaign, Student or Summer |

## Time

| Exercises | Topic | Time |
|---|---|---|
| 1 | Load, left merge, fillna, a helper | 10 min |
| 2 | pandas: masks, groupby, top 3, resample | 15 min |
| 3 | plotly express charts | 15 min |
| 4 | A first Dash app | 10 min |
| 5 | Controls, filter → Store, KPI row | 20 min |
| 6 | Two sections with their own controls, a DataTable | 25 min |
| 7 | Captions, labels, empty selection | 10 min |
| 8 | Debug a broken app | 15 min |
| 9 | Part B questions | 15 min |
| 10–13 | Extra | 45 min |

## Rules

- Try first, then the cheatsheet (*Dash cheatsheet.docx*), then the answers.
- Exercises 5–7 build **one** file, `app.py`: it becomes your own tested example for the exam. Keep it (chapter 5).
- Run the app after each step: `uv run python app.py`, open `http://127.0.0.1:8050`, Ctrl+C in the terminal to stop.
