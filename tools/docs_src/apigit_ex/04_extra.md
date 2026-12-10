# 4 · Extra: branches, cron, ETL (exercises 10–12)

## Exercise 10: branch, merge conflict, team agreement (15 min)

- a) In `/root/ex/ex-api` on `main`, create `settings.py` with exactly these lines, and commit it:

```python
# Settings of the Fibonacci report
# Agreed by the team: the report is saved as CSV in the folder data, and n stops at 12

report_folder = "data"
report_format = "csv"
max_n = 12
```

- b) Create the branch `new-format` and switch to it. Change `report_format` to `"excel"` and `max_n` to `20`. Commit.
- c) Switch back to `main`. Change `report_format` to `"json"` and `report_folder` to `"output"`. Commit.
- d) Merge `new-format` into `main`. Explain what you see in `settings.py`: which lines are in conflict, which side is which, and why `max_n` shows up in the conflict even though only one branch changed it.
- e) Resolve the conflict so the file follows the team's agreement at the top. Commit, delete the branch, and show `git log --oneline --graph`.
- f) Make another branch `readme`, add a line to `README.md`, commit, switch to `main` and merge. What kind of merge is this, and why was there no conflict?

## Exercise 11: cron (15 min)

`crontab <file>` **replaces all** your active jobs, so save the current ones first.

- a) Save your active jobs in `/root/ex/crontab_backup.txt`.
- b) Make `/root/ex/ex-api/ex-crontab.txt`: your saved jobs plus a job that runs `fetch_fib.py` every minute and appends its output and errors to `fetch_fib.log` in `/root/ex/ex-api`, with a comment line above it. Install it and check that it is active.
- c) Wait two minutes. Look at the log and at the times in `data/fib.csv`.
- d) Why does the job need `cd /root/ex/ex-api &&`, the full path to `uv`, and `2>&1`? (Think of exercise 7e.)
- e) Install your backup again and check that the exercise job is gone.
- f) Write as cron expressions: every 10 minutes · 07:30 Monday to Friday · midnight on the 1st of every month · 04:00 Danish **winter** time every day. And in words: `0 */6 * * *` · `15 8-16 * * 1,3`.

## Exercise 12: ETL into Postgres (15 min)

- a) Add the packages `sqlalchemy` and `psycopg[binary]` to the project.
- b) Write `load_fib.py`: it reads the login from `/root/dvbi/postgres/.env` (only reads it), connects to the `postgres` database with host `localhost`, creates the schema `ex_api` and the table `ex_api.fib` (`fib_id serial primary key, n integer, fib integer, fetch_time timestamp(0)`) if they don't exist, and loads `data/fib.csv` into it.
- c) Load only rows whose `n` is not in the table yet, and print how many new rows were loaded. Run it twice: what does the second run print?
- d) Remove the "only new rows" filter and run it again. How many rows are in the table now?
- e) Why `host="localhost"` here, but `host="postgres"` if the script ran in the python container?
