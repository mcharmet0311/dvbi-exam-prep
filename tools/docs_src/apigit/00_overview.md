# 1 · Where to look + the rules that matter

Covers lecture 4 (Git), 13 (Extracting data from APIs, incl. uv), 14 (Scheduling jobs: cron) and 15–16 (Data integration: ETL to Postgres), plus the lecture 17 exercises on Git. Everything runs on the droplet, in the terminal or the console of the Positron window connected to it.

## Which chapter for which task

| Task | Chapter |
|---|---|
| Send a GET or POST request: URL, path, query parameters, headers, JSON body | 2 |
| Read the response: text, JSON, HTML, XML; status codes; error messages | 2 |
| Keep an API key in `.env` and read it with `load_dotenv` | 2 |
| Turn a JSON response into a pandas data frame; save it as CSV with a fetch time | 2 + 6 |
| Install uv; make a folder a uv project; add packages; run a script; pick the Python in Positron | 3 |
| "Set up uv in the cloned folder" | 3 |
| Clone, stage, commit, push, pull, branches, `.gitignore`, log | 4 |
| A merge conflict (`<<<<<<<` … `>>>>>>>`): explain it and resolve it | 4 |
| A refused push; Git error messages | 4 |
| Schedule a script with cron; read a cron expression | 5 |
| ETL: API → data frame → Postgres table (sqlalchemy) | 5 |
| Ready-to-adapt scripts and model answers for "explain …" questions | 6 |

## What a Q3 looks like (the mock's format)

1. **A request** to the course API from a table of endpoints: method, header, query parameter, body. Hand in the Python code and the response.
2. **Clone** a GitHub repository into a folder, **set up uv** there, and explain what cloning means. Hand in the terminal commands.
3. A file with a **merge conflict**: explain the markers, resolve it as the comment in the file says, and **commit**.
4. **Finish the code** where a colleague left comments (often in CAPITALS), run it from Positron, and hand in screenshots plus the resulting **CSV**.

## Ten traps

1. **Read the endpoint table character by character.** Two endpoints can have different header values and different parameter names. Copy them; don't type them from memory.
2. Query parameters go in `params=`, headers in `headers=`, the JSON body in `json=` (not `data=`). GET has no body.
3. `response.json()` gives Python dictionaries/lists; `response.text` gives a string. Check `response.status_code` first: a 400/404/500 body is not your data.
4. The course API answers a **missing or wrong key with 500**, a wrong or missing parameter name/value with **400**, and a wrong path or wrong method with **404** (tested Dec 2026).
5. A secret (API key, password) goes in `.env`, never in the code, and `.env` goes in `.gitignore` **before** the first commit.
6. `load_dotenv()` looks for `.env` in the script's folder and the folders above it; in the Positron console (lines run with Ctrl+Enter) it starts from the working directory. If in doubt, give the full path: `load_dotenv("/root/ex/ex-api/.env")`.
7. In Positron, check the Python at the top right: it must say `(uv: <project>)`. Otherwise `import requests` fails or uses the wrong packages.
8. **Never commit conflict markers.** Edit the file first (remove `<<<<<<<`, `=======`, `>>>>>>>`), save, then `git add` and `git commit`.
9. A refused push ("fetch first") means GitHub has commits you don't have: `git pull`, resolve, commit, push. No new clone.
10. Don't open `/root` as the Positron folder or run `git init` there: `/root` holds your private keys in `.ssh`. Work in the project folder.
