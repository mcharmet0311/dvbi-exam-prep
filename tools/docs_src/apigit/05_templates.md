# 6 · Templates and model answers

## Template: several requests → one data frame → CSV

One row per result, with the time it was fetched. Tested with the course API (`/fib`).

```python
import os
from datetime import datetime

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv(override=True)                       # .env next to the script
URL = "http://165.22.92.178:8080/fib"
HEADERS = {"authorization": os.environ["COURSE_API_KEY"]}

rows = []                                        # one dictionary per row
for n in [5, 6, 7]:
    response = requests.get(URL, params={"n": n}, headers=HEADERS)
    response.raise_for_status()                  # stop on 4xx/5xx
    fetch_time = datetime.now().replace(microsecond=0)
    rows.append({"n": n, "fib": int(response.text), "fetch_time": fetch_time})

df = pd.DataFrame(rows)                          # list of dicts -> data frame
df.to_csv("fib_results.csv", index=False)        # no index column
print(df)
```

```text
   n  fib          fetch_time
0  5    5 2026-12-10 09:15:03
1  6    8 2026-12-10 09:15:03
2  7   13 2026-12-10 09:15:03
```

Variations:

| Need | Write |
|---|---|
| JSON answer | `data = response.json()`, then `data["key"]` |
| A JSON list → one row per element | `for value in data["key"]: rows.append({"key": value, ...})` |
| Two lists in one answer, each with its own label | two inner loops, or `for label, key in [(1, "a"), (2, "b")]: for v in data[key]: …` |
| Fetch time as text | `datetime.now().strftime("%Y-%m-%d %H:%M:%S")` |
| Columns in a set order | `df = df[["n", "fib", "fetch_time"]]` |
| Check the CSV | `print(pd.read_csv("fib_results.csv"))`, or open it in Positron |
| A JSON list of dicts → data frame | `pd.DataFrame(data)` |
| A JSON dict of lists → data frame | `pd.DataFrame(data)` (keys become columns) |
| Dict of dicts (keys = rows) | `pd.DataFrame.from_dict(data, orient="index")` |
| Prices arrive as text | `pd.DataFrame.from_dict(data, orient="index", dtype=float)` |
| Rename all columns · index → column | `df.columns = ["open", "high", "low", "close", "volume"]` · `df.index.name = "timestamp"; df = df.reset_index()` |
| Rename some columns · a constant column | `df = df.rename(columns={"old": "new"})` · `df["symbol_fk"] = 1` |

`pd.DataFrame(rows)` needs **all** dictionaries collected first: build `rows` in the loop, make the data frame after the loop.

## Template: the "take over a project" routine

```bash
cd /root
git clone https://github.com/<owner>/<repo>.git     # new folder /root/<repo>
cd <repo>
ls -a                                     # pyproject.toml? .env.example? .gitignore?
git log --oneline                                   # what has been done
uv init --app --no-package --python 3.14            # only if no pyproject.toml
uv add requests python-dotenv pandas                # what the imports need
cp .env.example .env                                # then write the real key in .env
grep -n "<<<<<<<\|>>>>>>>" *.py                     # any conflict markers?
grep -rn "[A-Z]\{4,\} [A-Z]\{4,\}" --include=*.py . # comments in CAPITALS
```

Then in Positron: *Open Folder* → the repository, check the interpreter `(uv: <repo>)`, fix the code, run it, commit:

```bash
git status
git add <the files you changed>
git commit -m "Say what the commit does"
git log --oneline                                   # screenshot: your commit on top
```

Don't commit `.env` or `.venv` (check `.gitignore`; add `.venv` if it is missing). `uv init` may also create `main.py`, `README.md` and `.python-version`: commit `pyproject.toml`, `uv.lock` and `.python-version` if the task is about setting up uv; leave `main.py` out if it isn't needed.

## Model answers for "explain …"

**What does it mean to clone a Git repository?**
Cloning copies a remote repository (e.g. on GitHub) to a new folder on your own machine, including its whole history of commits and branches. The copy is a complete Git repository that remembers where it came from (the remote `origin`), so you can work on the files locally, commit, and later pull new changes from the remote or push your own commits to it.

**What is a merge conflict / what do you see in the file?**
The file has a merge conflict: two branches (or my local branch and the remote) changed the same lines, so Git could not combine them automatically. Git keeps both versions in the file: between `<<<<<<< HEAD` and `=======` is the version of the branch I am on, between `=======` and `>>>>>>> <name>` the incoming version. Lines outside the markers were not in conflict. To resolve it, I keep the correct lines, delete the markers, save, stage and commit.

**GET vs POST?**
GET requests data; its parameters are in the URL and it has no body. POST sends data in the body (often JSON), e.g. a list of names or a data frame, and can create or change something on the server.

**Query parameter vs header vs body?**
Query parameters are key-value pairs in the URL after `?` that select or modify what is returned. Headers carry metadata about the request, such as the authorization key and the content type. The body carries the data a POST request sends, typically as JSON.

**Why keep the key in `.env`?**
The key is a secret: in the code it would end up in Git and on GitHub, where anyone with access could use it. `.env` stays on the machine because it is in `.gitignore`; the code reads the key with `load_dotenv` and `os.environ`.

**Why are `pyproject.toml` and `uv.lock` committed, but not `.venv`?**
`pyproject.toml` lists the packages and `uv.lock` their exact versions, so `uv sync` can rebuild an identical `.venv` on any machine. `.venv` itself is large and made for one machine.

**Commit vs push?**
A commit saves a snapshot of the staged changes in the local repository; a push sends the local commits to the remote repository so others can get them.

**Pull vs pull request?**
`git pull` fetches the remote's new commits and merges them into my local copy of the same branch. A pull request is a GitHub feature that asks to merge one branch into another, so the changes can be reviewed and discussed first.
