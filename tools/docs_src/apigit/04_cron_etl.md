# 5 · cron and ETL (lectures 14–16)

Not in the mock exam, but in the lectures, so they can be asked: read a cron expression, schedule a script, load API data into Postgres.

## cron: the five fields

```text
┌ minute (0–59)
│ ┌ hour (0–23)
│ │ ┌ day of month (1–31)
│ │ │ ┌ month (1–12)
│ │ │ │ ┌ day of week (0–6, Sunday = 0, Monday = 1 … Saturday = 6)
* * * * *  command
```

| Symbol | Means | Example |
|---|---|---|
| `*` | every value | `* * * * *` every minute |
| `,` | a list | `1,2` in day of week: Monday and Tuesday |
| `-` | a range, both ends included | `9-17` in hour: 9, 10, …, 17 |
| `/` | a step, counted from 0 | `*/15` in minute: 0, 15, 30, 45 |

| Expression | Runs |
|---|---|
| `0 * * * *` | every hour, at minute 0 |
| `20 14 * * *` | 14:20 every day |
| `*/15 * * * *` | every 15 minutes |
| `0 */6 * * *` | 00:00, 06:00, 12:00, 18:00 |
| `0 9-17 * * *` | every hour 09:00–17:00 (9 runs) |
| `30 6 * * 1-5` | 06:30 Monday–Friday |
| `*/10 9-16 * * 1-5` | every 10 min 09:00–16:50, Monday–Friday |
| `0 5 1 * *` | 05:00 on the 1st of every month |
| `0 2 * * 6` | Saturday 02:00 |
| `59 23 1,30 * *` | 23:59 on the 1st and the 30th (no 30th in February) |

Near misses: `*/20` (every 20 min) vs `20` (at minute 20) · `8,16` (two runs) vs `8-16` (nine runs) · `1-5` vs `1,5` · `1-5` in the **3rd** field means the 1st–5th of the month, not weekdays.

**The droplet runs in UTC.** Danish time = UTC+1 in winter, UTC+2 in summer: 04:00 Danish winter time = `0 3 * * *`.

## A cron job line

```bash
# What it does and when (comment above each job). All times UTC
30 1 * * * cd /root/project && /root/.local/bin/uv run script.py >> script.log 2>&1
```

- `cd … &&`: cron starts in `/root`, so go to the project first (relative paths in the script start there). `&&` runs the next command only if `cd` worked.
- `/root/.local/bin/uv`: cron's `PATH` has only Ubuntu's own folders, so give uv's full path.
- `>> script.log 2>&1`: append output and errors (`2>&1`) to a log. Without it, cron throws the output away.
- A script in a container: `*/15 * * * * docker exec python python /app/api_to_db.py >> /root/dvbi/16-integration/api_to_db.log 2>&1` (full log path: no `cd`).
- One job per line (no `\`), and the file must **end with a newline**.

## crontab commands

| Command | Does |
|---|---|
| `crontab -l` | Shows the active jobs |
| `crontab /root/dvbi/crontab.txt` | Installs the file: **replaces all** active jobs. Run again after every change |
| `crontab -l > backup.txt` | Saves the active jobs (do this before you install something else) |
| `crontab -r` | Removes all active jobs, without asking |
| `#` in front of a line, then install again | Pauses that job |
| `systemctl is-active cron` | `active` = cron runs |
| `cat script.log` | Shows the job's log: what it printed, errors included |
| `tail -f script.log` | Keeps showing new lines as they come; Ctrl+C stops |
| `date` | The droplet's time (UTC) |

| Log says | Fix |
|---|---|
| `/bin/sh: 1: uv: not found` | `/root/.local/bin/uv` |
| `error: Failed to spawn: script.py` | Add `cd /folder &&` |
| `FileNotFoundError: … 'data/…'` | Missing `cd`, or the folder `data` doesn't exist |
| no log at all | Not run yet (check the schedule, UTC), or the log path is wrong |
| `new crontab file is missing newline before EOF, can't install.` | Press Enter after the last line |

A script that cron runs starts fresh every time: anything it must remember (a counter, the last fetch) goes in a file or the database.

## ETL: API → pandas → Postgres

ETL = **Extract** (get data from a source, e.g. an API), **Transform** (clean and restructure: types, time zones, columns), **Load** (write it into the target, e.g. a Postgres table). Why: sources are different (formats, access, structure), and data only becomes knowledge when it is combined and analysed.

```bash
uv add sqlalchemy "psycopg[binary]"     # engine + the Postgres driver
```

```python
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

load_dotenv("/root/dvbi/postgres/.env", override=True)   # POSTGRES_USER/PASSWORD
db_url = URL.create(
    "postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",       # Positron/droplet; "postgres" inside a container
    port=5432,
    database="postgres",
)
engine = create_engine(db_url)

with engine.begin() as conn:   # one transaction: commit at the end, rollback on error
    conn.execute(text("create schema if not exists etl"))
    conn.execute(text("""
        create table if not exists etl.results (
            id serial primary key,
            n integer,
            value integer,
            fetch_time timestamp(0)
        )
    """))

df.to_sql("results", engine, schema="etl", if_exists="append", index=False)
print(pd.read_sql("select * from etl.results", engine))
```

- `column "x" is of type timestamp without time zone but expression is of type character varying`: the column is still text (`read_csv` reads dates as text). Convert **and assign**: `df["x"] = pd.to_datetime(df["x"])`, or `pd.read_csv(..., parse_dates=["x"])`. A bare `pd.to_datetime(df.x)` changes nothing: pandas returns a new column. Check with `df.dtypes`.
- `to_sql` matches columns **by name**; missing columns get their defaults (`serial`). `if_exists="append"` adds rows (default: error if the table exists); `index=False` leaves out the data frame's index.
- Host rule: `localhost` where Postgres' port is published (the droplet, Positron); the **container name** (`postgres`) from another container on the same Docker network. `localhost` inside a container is the container itself → *Connection refused*. Container names don't resolve on the droplet → *failed to resolve host 'postgres'*.
- Run the same ETL twice and the rows are there twice. Load only new rows: read what is in the table, then `df = df[~df["key"].isin(in_table["key"])]`.
- API times to UTC before a `timestamp without time zone` column: `pd.to_datetime(s).dt.tz_localize("America/New_York").dt.tz_convert("UTC").dt.tz_localize(None)` (on an index: without `.dt`).
- A container gets `env_file` values when it is **created**: after editing `.env`, `docker compose up -d` in `/root/dvbi` (a restart is not enough).
