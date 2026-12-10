# 0 · How to use these exercises

12 exercises on Q3: requests to the course API, uv, and Git, plus cron and ETL as extras. Everything happens on the droplet, in one small project, `/root/ex/ex-api`, that you build up step by step. Answers in chapter 5 (tested on the droplet in December 2026, with the real output), cleanup in chapter 6.

The mock exam's endpoints (`/names`, `/getrand`) and its repository are **not** used here, so mock Q3 stays fresh for afterwards.

## Core and extra

- **Core** (about 2 h): exercises 1–9. API requests, response formats, `.env`, data frame → CSV, a uv project, commits, a remote, a refused push and a conflict.
- **Extra** (about 45 min): 10 (branch + merge conflict with a team agreement), 11 (cron), 12 (ETL into Postgres).
- Then, the same day: **mock Q3** (dmdvben/Question_3_mock) in about 45 minutes. Exercises 8–10 are its warm-up.

## Rules

- Do the exercises **in order**: they build on each other's files.
- Try first, then the cheatsheet (*API and Git cheatsheet.docx*), then the answers.
- Everything goes in **`/root/ex`** (the folders `ex-api`, `ex-remote.git`, `ex-bob`). `/root/dvbi` is never touched; exercise 12 only *reads* its `postgres/.env`.
- Work in Positron: *File → Open Folder… → `/root/ex/ex-api`* after exercise 1. Terminal commands go in its terminal (*Terminal → New Terminal*), Python in `.py` files run with Ctrl+Enter (Mac ⌘+Enter) or `uv run file.py`.
- Keep `ex_requests.py` from exercises 2–5 for the exam: it is your own example collection. Copy it to your PC/Mac before the cleanup.
- The course API's key is `DM_DV_123#!` (from the lecture slides; not a personal secret).

## Time

| Exercises | Topic | Time |
|---|---|---|
| 1 | A uv project | 10 min |
| 2–5 | GET, errors on purpose, response formats, POST | 45 min |
| 6–7 | `.env`; requests → data frame → CSV | 25 min |
| 8–9 | Git: commits, `.gitignore`, a remote, a teammate, a conflict | 40 min |
| 10 | Extra: branch, merge conflict, team agreement | 15 min |
| 11 | Extra: cron | 15 min |
| 12 | Extra: ETL into Postgres | 15 min |
