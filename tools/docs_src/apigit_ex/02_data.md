# 2 · The key in .env, and a CSV (exercises 6–7)

## Exercise 6: the key in .env (10 min)

The key should not be in the code: it would end up in Git.

- a) Create the file `/root/ex/ex-api/.env` with the key under the name `COURSE_API_KEY`, and a comment line above it.
- b) Create `.env.example` with the same name and a made-up value, for teammates.
- c) In a new script, read the key with `load_dotenv` and `os.environ`, and repeat the request of exercise 2a with it. Same answer?
- d) The key contains `#`. Does python-dotenv keep the whole key, or cut it at the `#`? Check with `print(repr(key))`.

## Exercise 7: requests → data frame → CSV (15 min)

Write the script `fetch_fib.py` in `/root/ex/ex-api`:

- a) It requests Fibonacci numbers 1 to 10 (one request each), with the key from `.env`.
- b) It builds a pandas data frame with one row per request and the columns `n`, `fib` (a number, not text) and `fetch_time` (the time of the request, to the second, e.g. `2026-12-10 09:15:03`).
- c) It saves the data frame as `data/fib.csv`, without the index column, and prints it.
- d) Run it from the terminal with `uv run fetch_fib.py`, then from Positron. Open `data/fib.csv` in Positron: how many rows and columns?
- e) Go to `/tmp` and run it from there: `cd /tmp`, then `uv run --project /root/ex/ex-api /root/ex/ex-api/fetch_fib.py`. What goes wrong, and why? (This is exactly what happens in a cron job without `cd`.)

Expected `data/fib.csv` (your times differ):

```text
n,fib,fetch_time
1,1,2026-12-09 20:53:57
2,1,2026-12-09 20:53:57
3,2,2026-12-09 20:53:57
…
10,55,2026-12-09 20:53:59
```
