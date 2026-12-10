# 0 · How to use these exercises

15 exercises on Database Theory I–IV, from definitions to an exam-style build in DBeaver. Most are done on **paper** (or in a Word document, as at the exam). Only exercise 15 uses the database. Answers in chapter 6, cleanup in chapter 7.

## Core and extra

- **Core** (about 3.75 hours): exercises 1, 2, 4, 5, 6, 8, 11, 12, 15. Do these.
- **Extra** (about 1.5 hours): exercises 3, 7, 9, 10, 13, 14. If time is left, or on Day 10.

## Rules

- Try first, then the cheatsheet (*Dimensional modeling cheatsheet.docx*), then the answers.
- Draw schemas as boxes: table name on top, PK first (mark **PK**), then FKs (mark **FK**), then the other columns. Draw FK lines from the fact table to each dimension. Photos of paper drawings are fine for practice.
- Exercise 15 runs in **DBeaver**, on your own Postgres (the connection to the droplet's postgres container). Everything goes in the schema **`ex_dm`**; the cleanup drops only that schema. No new containers, so no extra RAM.

## Time

| Exercises | Topic | Time | Core / extra |
|---|---|---|---|
| 1–3 | ER: terms, normalization, keys | 55 min | 1, 2 core; 3 extra |
| 4–6 | Four steps, additivity, fact table types | 65 min | core |
| 7–10 | Star vs snowflake, unknown rows, hierarchies, techniques | 70 min | 8 core; 7, 9, 10 extra |
| 11–13 | SCD types, as is vs as was, mini-dimensions | 65 min | 11, 12 core; 13 extra |
| 14–15 | Bus matrix; a full Q2 build in DBeaver (timed) | 65 min | 15 core; 14 extra |
