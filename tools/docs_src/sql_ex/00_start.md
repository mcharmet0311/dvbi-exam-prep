# 0 · How to use these exercises

16 exercises on SQL in practice I–IV, all in **DBeaver**, on one small database: the board game shop *DiceDen* (customers, products, orders, order lines). You build it yourself in exercise 1, query it, change it, and break it on purpose. Answers in chapter 6 (with the expected results, tested), cleanup in chapter 7.

## Core and extra

- **Core** (about 2 h 45 min): exercises 1–13. They cover everything the exam can ask in SQL.
- **Extra** (about 40 min): exercises 14–16 (a history trigger, an index, a challenge). Triggers and indexes were in lecture 13 but not in the mock exam.

## Rules

- Do the exercises **in order**: some change the data, and the later answers expect those changes.
- Try first, then the cheatsheet (*SQL cheatsheet.docx*), then the answers. Check your result against the expected result in chapter 6, not only your SQL: there are often several correct ways.
- Got lost in the data? Run `drop schema if exists ex_sql cascade;` and the answer scripts of exercise 1 (and of the later exercises up to where you are) to get back on track.
- Everything goes in the schema **`ex_sql`**, on your own Postgres (the DBeaver connection to the droplet's postgres container). The cleanup drops only that schema. No containers, no files on the droplet.
- Write one SQL script per chapter in DBeaver and keep it: it is your own example collection for the exam.

## Time

| Exercises | Topic | Time |
|---|---|---|
| 1–2 | Build the tables; constraints in action | 40 min |
| 3–4 | Select: filter, sort, group, case when | 45 min |
| 5–7 | Joins: inner, left, anti-join, right/full | 40 min |
| 8–10 | Views, update, delete | 25 min |
| 11–13 | Find the bug | 15 min |
| 14–16 | Extra: trigger, index, challenge | 40 min |
