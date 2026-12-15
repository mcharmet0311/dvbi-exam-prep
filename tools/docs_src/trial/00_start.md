# 0 · How to use these trial exercises

Short drills on all four exam questions, about 2 h 40 min in total. One new case: **Kino Nord**, a small cinema chain in Aarhus, Aalborg and Odense. The exercises look like exam tasks but are smaller. Answers are in chapter 5 (tested on 15 Dec 2026 on the droplet and on the Mac, with the real output), and the cleanup is in chapter 6.

## Time

| Question | Topic | Where | Time |
|---|---|---|---|
| Q1 | Docker: bind mount, broken Dockerfile, compose with a named volume | droplet | 30 min |
| Q2 | Star schema with `generate_series`, SCD2, as-was/as-is, `dim_date` query | DBeaver | 40 min |
| Q3 | `/lm`, status codes, a merge conflict you create yourself, TODOs → CSV | droplet | 30 min |
| Q4 | Dash: date window, dependent dropdown, KPIs, Part B | Mac/PC, local | 60 min |

Set a timer per question. When it rings, write down where you are and go on: the time log is part of the practice.

## Files

All in `cheatsheets_and_exam_prep/Trial exercises/files/`:

- `dockerfile_trial`, `tickets_trial.py`: Q1
- `kino_seats.bundle`: Q3 (a Git repository in one file)
- `tickets.csv`, `cinemas.csv`: Q4

Copy a file to the droplet by dragging it into Positron's Explorer while Positron is connected to the droplet, or from a terminal on your own computer: `scp "<file>" dvbi:/root/ex/kino/`.

## Rules (the same as the other exercise documents)

- Everything on the droplet goes in **`/root/ex`**, and every Docker resource starts with **`ex-`**. `/root/dvbi` is never touched.
- Try first, then the cheatsheets, then the answers.
- Answer the way you would at the exam: commands, code, output, and a screenshot where the task asks for one.

## Before you hand in a question: the checklist that cost points in the simulation

- [ ] Every KPI, column and sub-question in the task is there: tick them off one by one.
- [ ] Every SQL statement ends with `;`, and inserts have a column list.
- [ ] Explanation questions: answer *what*, *why*, and the example or business question the task asks for.
