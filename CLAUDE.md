# Data Viz in BI: exam prep

Goal: build cheatsheets for the exam from the course material. Keep token use low.

## Layout
- `course_material/part_1_visualization/`: Python, pandas, plotly and Dash. Weekly `concepts_demo.py` / `lab.py` / `solution.py`, plus `week40_mock_exams/` (build steps 01–07 for each mock exam).
  - All CSVs are in `part_1_visualization/datasets/`. Scripts find them with `Path(__file__).resolve().parents[N] / "datasets"`, so they run from any working directory.
- `course_material/part_2_backend/`: Docker, Git, SQL (PostgreSQL), dimensional modeling, APIs, scheduling, data integration. The lectures are Quarto reveal.js HTML decks of 4–9 MB.
- `Course plan.pdf`, mock exam PDFs.

## Reading lectures: NEVER read the .html files
Every `X.html` has an extracted `X.md` next to it: slide titles, bullets, code, tables and image alt-text (which describes the diagrams).
- To look at a specific diagram, open `X_img/sNN_k.png` (NN = slide number).
- Interactive exercises are JS-rendered. The .md has a pointer plus the author's description, and the page is saved in `X_widgets/`.
- To regenerate the .md files: `uv run tools/html_to_md.py [file.html]`

## PDFs
Every PDF has a `.txt` with its text next to it (`uv run tools/pdf_to_txt.py`). Read the .txt, not the PDF.

## Exam (Thu 17 Dec 2026)
4 hours, no generative AI, all other aids allowed, practical work (droplet, DBeaver, Positron).
Q1 Docker 25% · Q2 SQL/dimensional modeling 25% · Q3 API+Git 20% · Q4 Dash dashboard 30%.
Study on a Windows PC, exam on a Mac laptop. The user works in **Positron only** (no VS Code instructions).

## Deliverables: keep `cheatsheets_and_exam_prep/` clean, one folder per exam question
Only finished documents go there (one file per document; no .md/.html/.pdf copies of the same thing, no build files). The user must be able to tell from the folder name where to look for each exam question:
- `Study plan.pdf` (top level): source `tools/docs_src/study_plan.html`, printed with headless Edge.
- `0 Setup/`: `Environment guide.docx` (sources `tools/docs_src/env/`, "Guide N · …", sections "§M") + `check_env.py` (stdlib only; its `-> guide N §M` refs must match the guide sources).
- `Q1 Docker/`: `Docker cheatsheet.docx` (sources `tools/docs_src/docker/`) + `Docker exercises.docx` (sources `tools/docs_src/docker_ex/`; answers in ch. 5, full cleanup in ch. 6).
- `Q2 SQL and dimensional modeling/`: `Dimensional modeling cheatsheet.docx` (sources `tools/docs_src/dimmod/`) + `Dimensional modeling exercises.docx` (sources `tools/docs_src/dimmod_ex/`; 15 exercises, answers ch. 6, cleanup ch. 7 = `drop schema ex_dm cascade`). Also `SQL cheatsheet.docx` (sources `tools/docs_src/sql/`, 6 ch.) + `SQL exercises.docx` (sources `tools/docs_src/sql_ex/`; 16 exercises on the DiceDen shop in schema `ex_sql`, done in order because they change the data; answers ch. 6 with tested results, cleanup ch. 7 = `drop schema ex_sql cascade`). The examples avoid the mock's BeanBar case (kept cold for Day 5). The droplet's Postgres has no dvdrental database, so exercises build their own data.
- `Q3 API and Git/`: `API and Git cheatsheet.docx` (sources `tools/docs_src/apigit/`, 6 ch.: overview, API, uv, Git, cron+ETL, templates + model answers) + `API and Git exercises.docx` (sources `tools/docs_src/apigit_ex/`; 12 exercises in `/root/ex/ex-api` with the course API's `/fib`, `/responses`, `/lm`; a bare repo `/root/ex/ex-remote.git` + clone `ex-bob` stand in for GitHub; answers ch. 5 with tested output, cleanup ch. 6 = restore crontab backup, `drop schema ex_api`, `rm -rf /root/ex`). Mock Q3's endpoints and repo are deliberately not used (kept cold). Course API facts (tested): bad/missing key → 500, wrong param → 400, wrong path/method → 404.
- `Q4 Dash dashboard/`: `Dash cheatsheet.docx` (sources `tools/docs_src/dash/`, 7 ch.: overview, pandas, plotly, Dash, errors seen in Dash 4.5's Errors list, Part B, a tested app template) + `Dash exercises.docx` (sources `tools/docs_src/dash_ex/`; 13 exercises, core 1–9, answers ch. 4 with tested numbers, cleanup ch. 5 = delete `ex_dash/`). Runs **locally** (not on the droplet) in `ex_dash/` at the repo root (committed since 11 Dec: the user keeps their solutions as an exam reference). `exercise_data/` holds the FitHub CSVs (made by `tools/make_dash_exercise_data.py`, seed 2026; C8 is missing from centers.csv on purpose) and `buggy_app.py` (7 bugs, ex. 8, port 8051). Key numbers: whole year 773,616 visits / 62,657,779 DKK / 81.0 / +2,786. The mock exams' datasets are not used.
- `Exam simulation/`: `Exam simulation Q1-Q4.pdf` (one paper laid out as an exam, source `tools/docs_src/sim/exam.html`) + `Exam simulation answers.pdf` (`sim/answers.html`), both printed with headless Edge, + `files/` (`dockerfile_sim` with 2 bugs: no `--system`, numpy instead of pandas; `tally_sim.py`; `pedal_points.bundle`, a git repo with a committed conflict and CAPITAL-comment traps). Case PedalPoint (bike rental). Q1 sim_net/sim_web httpd :8082/python_sim:2.0.0/sim_python; Q2 schema sim_star, as-was Aarhus C 170 / Aarhus N 75 / Aarhus Ø 180 / Odense C 160; Q3 /lm (15.2571, 3.7857, -1.0143) + /fib levels 5–10 → 5…55; Q4 = Vindkraft Nord brief + 3 extras + a new Part B (the brief has none). Everything tested 14 Dec; droplet cleaned afterwards.
- The builder has no nested lists: write sub-items as `- a) …` bullets, trees as tables.

Build any of them: `uv run tools/build_docx.py <folder name under tools/docs_src, e.g. dimmod> "cheatsheets_and_exam_prep/<Qn folder>/<name>.docx" "<title>"` (one .md = one chapter, `# N · …` headings). To check the layout, export to PDF through Word COM into the scratchpad.
Exercises on the droplet: every resource gets the prefix `ex-`, all files go in `/root/ex`, `/root/dvbi` is never touched, and each exercise doc ends with a cleanup that returns the droplet to its earlier state (2 GB RAM, so keep exercises small). Never `docker volume prune`.

## Progress (keep up to date: update at the end of every session)
Day numbers follow `Study plan.pdf` (replanned 6 Dec: 3–4 h weekdays, 6–8 h weekends; Days 7+8 on Sat 12, the simulation on Sun 13, Day 10 = Mon+Tue buffer; from Day 3 on, exercise docs have a core set of ~2 h + extra). When a day is done, also mark it in `tools/docs_src/study_plan.html` (the `.done` badge + `isdone` class, as on Day 1) and reprint the PDF.
- **Done:** Day 1, setup on the PC (6 Dec). The checker gives 27 passed, 0 failed; the user confirmed Positron Remote-SSH, DBeaver and Dash on :8050.
- **Done:** Day 2, Docker (7 Dec): all 14 exercises + mock Q1 ("relatively easy after the exercises"). Droplet cleaned and verified: only dash/python/postgres, their 3 images, networks bridge/host/none/dvbi_network, volumes app_data/data/postgres_data.
- **Done:** Day 3, dimensional modeling (9 Dec). The user chose to rely on the cheatsheet rather than do the exercises (the topic is theoretical, and it was a small part of the mock). Cheatsheet ch. 6 now has one complete Q2 script to copy and adapt (LeafLine: star schema + SCD2 + move + new sale + as-was/as-is; fact inserts look up keys through a `values` list joined on the date range), tested in a throwaway container: as was Aarhus C 40 / Brabrand 105 / Hasselager 80 / Viby 270. The 15 exercises stay as an optional resource.
- **Done:** Day 4, SQL (9 Dec): exercises 1–13 + 16; skipped 14 (trigger) and 15 (index) by choice, relying on the cheatsheet. Exercise 2i/7 were made explicit about deleting order 107 (inserted by 2g) after it broke ex. 7 for the user. Not confirmed: whether the ex_sql cleanup was run and whether the dimmod ch. 6 script was run once in DBeaver.
- **Done:** Day 5, mock Q2 (9 Dec, 58 min, rated ~70–75%): SCD2/move/as-was correct; lost points on no dim_date, wrong 2.3 date, vague 2.1a, wrong schema name, no `;`/column lists. Three errors from it added to the SQL cheatsheet error table.
- **Done:** Day 6, API + Git (11 Dec): Q3 exercises + mock Q3 hands-on in 26 min (3.1 in `/root/trial_ex/greetings.py`, repo in `/root/Question_3_mock`): all results correct (week 47: 8121, 754 / 4751, 4820; week 48: 5189, 2218 / 179, 8345). Only flaw: `.json()` added in draw_prizes.py instead of inside `get_draw` as the comment asked. Written explanations not reviewed. `/root/Question_3_mock` and `/root/trial_ex` still on the droplet (user's to delete).
- **Day 7, partly done** (11 Dec, a day early): Dash exercises 1–12 done (13 skipped). The user finds standalone pandas hard but is fine adapting cheatsheet patterns in a dashboard; prefers `as_index=False` + `pd.Grouper` over index juggling (DuckDB tested as an SQL option, declined). Added to the cheatsheet from their questions: Tabs section, `pd.Grouper`, title-clipping fix. The user keeps `ex_dash/` as a reference; it is committed so it reaches the Mac.
- **Done:** Day 7 finished with mock exam 1 (12 Dec, `ex_dash/mock_1/app.py`, built from the template): KPIs exact (2,650,824 / 2.8 % / 4.9), rated ~80 %. Flaws: bar sort set on `yaxis` for vertical bars (needs `xaxis`, `total descending`), captions say what but not how to read, a leftover empty DataTable, Part B B1 copied from the cheatsheet instead of tied to the app, B2a without line/fix, B2b answered as "note" instead of the full `out` text.
- **Done:** Day 8, mock exam 2 (12 Dec, `ex_dash/mock_2/app.py`): 3 of 4 KPIs exact (323,135 MWh / 95,499,631 DKK / 96.9 %), the alarms KPI (3,356) was missing; rated ~80 %. Other flaws: `add_margin` changes its input instead of returning a copy; Part B B2b said `share_above([])` errors (it prints `0 of 0 above 0.5`), B2c didn't say what happens (TypeError at `>`). The user moves CSVs out of `course_material/.../datasets/` into `ex_dash/data/`: copy them back each time (done for both mocks).
- **Next:** Day 9 (moved to Mon 14 Dec, on the PC): the 4-hour simulation with `Exam simulation/Exam simulation Q1-Q4.pdf` (new PedalPoint Q1–Q3 instead of the already-done backend mock; Q4 = Vindkraft Nord + new Part B). Budget 55/55/45/70 min. Rate the results against the answers PDF, then mark Day 9 done.
- **Open:** the Mac laptop test is still to do (Day 11). An optional real DB login check in check_env.py (`docker exec postgres psql -c "SELECT 1"`) was declined for now. Droplet image state before the exercises: dash:1.1.0, postgres:latest, python:1.0.0 (the compose file still uses python:1.0.0).

## Environment
uv project at the root (Python 3.15, pandas, plotly, dash, dash-bootstrap-components, requests; dev: bs4, lxml, pypdf, python-docx, markdown).
Run a script with `uv run path/to/script.py`. Droplet: SSH alias `dvbi` (root, project in `/root/dvbi`).
Git: this folder is a repository, pushed to the **private** GitHub repo `mcharmet0311/dvbi-exam-prep` (contains course material: never make it public). The user clones it on the Mac and pulls updates. After changing deliverables, commit and push so the Mac gets them. Git for Windows was installed 10 Dec; in PowerShell refresh `$env:Path` from Machine+User if `git` isn't found. `core.autocrlf false` (files keep LF).
