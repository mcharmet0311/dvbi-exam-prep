# 5 · Answers

All answers were run on the droplet in December 2026; the outputs are the real ones (your times and commit hashes differ).

## Exercise 1

```bash
mkdir -p /root/ex/ex-api
cd /root/ex/ex-api
uv init --app --no-package --python 3.14     # Initialized project `ex-api`
uv add requests python-dotenv pandas
uv run main.py                               # Hello from ex-api!
ls -a
```

```text
.  ..  .git  .gitignore  .python-version  .venv  README.md  main.py
pyproject.toml  uv.lock
```

- c) `pyproject.toml` lists the packages you asked for (`dependencies = ["pandas>=…", "python-dotenv>=…", "requests>=…"]`); `uv.lock` has the exact versions of those and of everything they need. `.venv` holds Python 3.14 and the installed packages: about 100 MB, made for this machine; `uv sync` rebuilds it anywhere from `pyproject.toml` + `uv.lock`.
- d) `git status` says `No commits yet` and lists the files as untracked (`??`): `uv init` also ran `git init` (there is a `.git` folder) and wrote a `.gitignore`. Its lines `# Virtual environments` / `.venv` keep `.venv` out. **`.env` is not in it.**
- e) Top right: `Python 3.14.x (uv: ex-api)`; `sys.executable` prints `/root/ex/ex-api/.venv/bin/python`.

## Exercise 2

```python
import requests

url = "http://165.22.92.178:8080/fib"
params = {"n": 7}
headers = {"authorization": "DM_DV_123#!"}

response = requests.get(url, params=params, headers=headers)
print(response.request.url)                  # http://165.22.92.178:8080/fib?n=7
print(response.status_code, response.reason) # 200 OK
print(response.headers["Content-Type"])      # text/plain
print(response.text, type(response.text))    # 13 <class 'str'>
print(int(response.text) + 1)                # 14

response = requests.get(url, params={"n": 20}, headers=headers)
print(response.text)                         # 6765
```

b) A string (`str`): `text/plain` is read with `.text`. To compute with it, convert: `int(response.text)`.

## Exercise 3

| Change | Status | Body |
|---|---|---|
| a) no header | 500 | `500 Internal Server Error` |
| b) `m` instead of `n` | 400 | `400 Bad Request` |
| c) path `/fibonacci` | 404 | `404 Not Found` |
| d) `requests.post` | 404 | `404 Not Found` |
| e) `n="seven"` | 400 | `400 Bad Request` |

- f) This API answers a wrong or missing **key with 500** (not 401/403, which many other APIs use), a wrong **path or method with 404**, and a wrong **parameter** name or value with 400.
- g) `raise_for_status()` raises `requests.exceptions.HTTPError: 500 Server Error: Code 500 for url: http://165.22.92.178:8080/fib?n=7`: the script stops instead of carrying on with an error page as if it were data.
- h) `.json()` on the 404: `requests.exceptions.JSONDecodeError: Extra data: line 1 column 5 (char 4)`: the body is the text `404 Not Found`, not JSON. `response["x"]`: `TypeError: 'Response' object is not subscriptable`: the response object is not the data; first `data = response.json()`, then `data["x"]`.

## Exercise 4

```python
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup

url = "http://165.22.92.178:8080/responses"
for fmt in ["string", "json", "html", "xml"]:
    response = requests.get(url, params={"format": fmt}, headers=headers)
    content_type = response.headers["Content-Type"]
    if fmt == "string":
        message = response.text
    elif fmt == "json":
        message = response.json()["message"]
    elif fmt == "html":
        soup = BeautifulSoup(response.text, "html.parser")
        message = soup.find("body").text
    else:
        root = ET.fromstring(response.text)   # the element <response>
        message = root.text
    print(fmt, content_type, "->", message)
```

```text
string text/plain -> This is a string response
json application/json -> This is a JSON response
html text/html -> This is an HTML response
xml application/xml -> This is an XML response
```

The raw bodies: `{"message":"This is a JSON response"}`, `<html><body>This is an HTML response</body></html>`, `<?xml version="1.0" encoding="UTF-8"?><response>This is an XML response</response>`. c) `.json()` gives a `dict`.

## Exercise 5

```python
import pandas as pd

url = "http://165.22.92.178:8080/lm"
payload = {"y": [3, 5, 7, 10, 11, 14],
           "x1": [1, 2, 3, 4, 5, 6],
           "x2": [0, 1, 0, 1, 0, 1]}

req = requests.Request("POST", url, json=payload, headers=headers)
prepared = requests.Session().prepare_request(req)     # nothing is sent
print(prepared.method, prepared.url)                    # POST http://…:8080/lm
print(prepared.headers["Content-Type"])                 # application/json
print(prepared.body)

response = requests.post(url, json=payload, headers=headers)
print(response.json())

df = pd.DataFrame(payload)
response = requests.post(url, json=df.to_dict(orient="list"), headers=headers)
print(response.json())
```

```text
b'{"y": [3, 5, 7, 10, 11, 14], "x1": [1, 2, 3, 4, 5, 6], "x2": [0, 1, 0, 1, 0, 1]}'
{'(Intercept)': 0.625, 'x1': 2.125, 'x2': 0.5417}
{'(Intercept)': 0.625, 'x1': 2.125, 'x2': 0.5417}
```

- b) Three numbers: the intercept and one coefficient per x.
- c) Same result: `df.to_dict(orient="list")` gives exactly the dictionary of lists.
- d) `data=payload` sends the dictionary as a form (`y=3&y=5&…`), not as JSON, and without `Content-Type: application/json`. The API can't read it: `500 Internal Server Error`. JSON bodies always go in `json=`.

## Exercise 6

`.env`:

```bash
# Key of the course API
COURSE_API_KEY=DM_DV_123#!
```

`.env.example`:

```bash
# Copy to .env and write the real key
COURSE_API_KEY=your-key-here
```

```python
import os

import requests
from dotenv import load_dotenv

load_dotenv(override=True)
key = os.environ["COURSE_API_KEY"]
print(repr(key))                                  # 'DM_DV_123#!'
headers = {"authorization": key}
response = requests.get("http://165.22.92.178:8080/fib", params={"n": 7},
                        headers=headers)
print(response.text)                              # 13
```

d) The whole key is kept: `#` only starts a comment at the beginning of a line or after a space. If a value ever contains a space before `#`, put the value in quotes: `KEY="abc #1"`.

## Exercise 7

```python
import os
from datetime import datetime

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv(override=True)
URL = "http://165.22.92.178:8080/fib"
HEADERS = {"authorization": os.environ["COURSE_API_KEY"]}

rows = []
for n in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    response = requests.get(URL, params={"n": n}, headers=HEADERS)
    response.raise_for_status()
    fetch_time = datetime.now().replace(microsecond=0)
    rows.append({"n": n, "fib": int(response.text), "fetch_time": fetch_time})

df = pd.DataFrame(rows)
df.to_csv("data/fib.csv", index=False)
print(df)
```

Create the folder first: `mkdir data` (or in Positron's Explorer).

```text
    n  fib          fetch_time
0   1    1 2026-12-09 20:53:57
1   2    1 2026-12-09 20:53:57
2   3    2 2026-12-09 20:53:57
…
9  10   55 2026-12-09 20:53:59
```

- d) 10 rows, 3 columns. In Positron, run the file with the working directory at `/root/ex/ex-api` (right-click the folder → *Set as Working Directory in Active Console*), otherwise `data/fib.csv` points elsewhere.
- e) `OSError: Cannot save file into a non-existent directory: 'data'`. A relative path such as `data/fib.csv` starts in the folder you are **in** (`/tmp`), not in the folder of the script. The same happens in a cron job, which starts in `/root`: that is why a cron line starts with `cd <project> &&`. (`load_dotenv()` still found `.env`: it searches from the script's folder.)

## Exercise 8

- a) `git status --short` lists `?? .env` among the files: the API key would go to Git (and to GitHub on a push).
- b) Add at the end of `.gitignore`:

```text
# Secrets, such as API keys, stay on the droplet
.env
```

`.env` disappears from `git status`; `.env.example` stays (it is a different name), which is what we want.

- c)

```bash
git add .
git commit -m "Fetch Fibonacci numbers from the course API"
git log --oneline          # 79d131e Fetch Fibonacci numbers from the course API
git ls-files               # .env.example .gitignore .python-version README.md
                           # data/fib.csv ex_requests.py fetch_fib.py main.py
                           # pyproject.toml uv.lock (no .env, no .venv)
```

- d)

```bash
echo "password=hunter2" > secret.txt
git add secret.txt
git commit -m "Add notes"
echo "secret.txt" >> .gitignore      # can't be staged by accident again
git rm --cached secret.txt           # rm 'secret.txt': untracked, file stays on disk
git add .gitignore
git commit -m "Stop tracking secret.txt"
git show --stat HEAD~1               # secret.txt | 1 +  -> still in the older commit
```

The password is still in the history (commit "Add notes"), so anyone with the repository can read it. In real life: change the password or key at once; it is compromised once it has been pushed.

## Exercise 9

```bash
git init --bare /root/ex/ex-remote.git
cd /root/ex/ex-api
git remote add origin /root/ex/ex-remote.git
git push -u origin main      # * [new branch] main -> main
                             # branch 'main' set up to track 'origin/main'.
git remote -v                # origin /root/ex/ex-remote.git (fetch) / (push)
```

On GitHub the same lines use the SSH address: `git remote add origin git@github.com:<user>/<repo>.git`.

b)

```bash
git clone /root/ex/ex-remote.git /root/ex/ex-bob
cd /root/ex/ex-bob
git config user.name "Bob (teammate)"
git config user.email "bob@example.com"
ls -a        # .env.example .git .gitignore .python-version README.md data
             # ex_requests.py fetch_fib.py main.py pyproject.toml uv.lock
```

No `.env`: it was never committed (it is ignored). Bob copies `.env.example` to `.env` and writes the key, and runs `uv sync` to get `.venv` (also not in Git).

c) Bob:

```bash
# edit the line in fetch_fib.py: for n in [1, 2, 3, 4, 5, 6, 7, 8]:
git commit -am "Fetch only n up to 8"
git push                     # 85aaea3..04d75a9  main -> main
```

d) You, in `ex-api`:

```bash
# edit the line: for n in range(1, 16):
git commit -am "Fetch n up to 15"
git push
```

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '/root/ex/ex-remote.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. …
```

The remote has Bob's commit, which you don't have. Git never overwrites it: you must take it in first.

e)

```bash
git pull
```

```text
Auto-merging fetch_fib.py
CONFLICT (content): Merge conflict in fetch_fib.py
Automatic merge failed; fix conflicts and then commit the result.
```

```text
rows = []
<<<<<<< HEAD
for n in range(1, 16):
=======
for n in [1, 2, 3, 4, 5, 6, 7, 8]:
>>>>>>> 04d75a98ba424069fc14d5bef63900f604bd6cda
    response = requests.get(URL, params={"n": n}, headers=HEADERS)
```

`<<<<<<< HEAD` starts the conflict; below it is your version (the branch you are on). `=======` separates the two. Above `>>>>>>> 04d75a9…` is the incoming version, from the remote: Bob's commit, named by its hash. Both of you changed the same line, so Git can't choose. `git status --short` shows `UU fetch_fib.py` (unmerged). Running the script: `SyntaxError` (the markers are not Python).

f) Edit the four lines into the one agreed line, then:

```python
for n in range(1, 13):
```

```bash
grep -n "<<<<<<<\|=======\|>>>>>>>" fetch_fib.py      # prints nothing: clean
git add fetch_fib.py
git commit -m "Merge: n from 1 to 12, as agreed"
git push                                              # 04d75a9..fd40c92  main -> main
```

Not `git commit -am` before editing: `-a` stages the file with the markers and commits it without complaint.

g)

```text
*   fd40c92 Merge: n from 1 to 12, as agreed
|\
| * 04d75a9 Fetch only n up to 8
* | 2cfd32f Fetch n up to 15
|/
* 85aaea3 Stop tracking secret.txt
```

Bob: `git pull` → `fetch_fib.py | 2 +-`, the line is `for n in range(1, 13):`.

```text
fd40c92 <your name> Merge: n from 1 to 12, as agreed
2cfd32f <your name> Fetch n up to 15
04d75a9 Bob (teammate) Fetch only n up to 8
85aaea3 <your name> Stop tracking secret.txt
```

## Exercise 10

```bash
git add settings.py && git commit -m "Add settings"
git switch -c new-format          # Switched to a new branch 'new-format'
# report_format = "excel", max_n = 20
git commit -am "Excel and n up to 20"
git switch main
# report_format = "json", report_folder = "output"
git commit -am "JSON report in output"
git merge new-format              # CONFLICT (content): Merge conflict in settings.py
```

```text
# Settings of the Fibonacci report
# Agreed by the team: the report is saved as CSV in the folder data, and n stops at 12

<<<<<<< HEAD
report_folder = "output"
report_format = "json"
max_n = 12
=======
report_folder = "data"
report_format = "excel"
max_n = 20
>>>>>>> new-format
```

d) Top part (`HEAD`): `main`, the branch you are on and merge into. Bottom part: the incoming branch `new-format`. Both changed `report_format`; `main` also changed the folder, `new-format` also `max_n`. The changed lines touch each other, so Git treats the three lines as one conflicting block, even though only one side changed `max_n`. The two comment lines at the top are outside the markers: both agree on them.

e) The agreement says CSV, folder `data`, n stops at 12, so neither side is right as it is:

```python
report_folder = "data"
report_format = "csv"
max_n = 12
```

```bash
git add settings.py
git commit -m "Merge new-format: keep the agreed settings"
git branch -d new-format          # Deleted branch new-format (was 0d76d55).
git log --oneline --graph
```

```text
*   af698d3 Merge new-format: keep the agreed settings
|\
| * 0d76d55 Excel and n up to 20
* | 06a181f JSON report in output
|/
* 9851d20 Add settings
```

f) `Updating af698d3..8c9aa77` / `Fast-forward`: `main` had no new commits since `readme` started, so Git just moves `main` forward to the branch's commit. No merge commit, no conflict.

## Exercise 11

```bash
crontab -l > /root/ex/crontab_backup.txt
cp /root/ex/crontab_backup.txt /root/ex/ex-api/ex-crontab.txt
```

Append to `ex-crontab.txt` (and press Enter after the last line):

```bash
# Exercise 11: fetch the Fibonacci numbers every minute
* * * * * cd /root/ex/ex-api && /root/.local/bin/uv run fetch_fib.py >> fetch_fib.log 2>&1
```

```bash
crontab /root/ex/ex-api/ex-crontab.txt
crontab -l                 # your old lines + the exercise job
tail fetch_fib.log         # after a minute or two: the printed data frame, n 1-12
crontab /root/ex/crontab_backup.txt
crontab -l                 # the exercise job is gone
```

- c) Every minute a new run prints the data frame into the log, and `data/fib.csv` gets new times (it is overwritten each run).
- d) cron starts in `/root` (so `data/fib.csv` would fail, as in 7e), its `PATH` doesn't have `/root/.local/bin` (`/bin/sh: 1: uv: not found`), and without `>> … 2>&1` the output and the errors are thrown away. Without the newline at the end: `new crontab file is missing newline before EOF, can't install.`
- f) `*/10 * * * *` · `30 7 * * 1-5` · `0 0 1 * *` · `0 3 * * *` (UTC = Danish winter time − 1 h). `0 */6 * * *`: at 00:00, 06:00, 12:00 and 18:00 UTC. `15 8-16 * * 1,3`: at quarter past every hour from 08:15 to 16:15 UTC, on Mondays and Wednesdays.

## Exercise 12

```bash
uv add sqlalchemy "psycopg[binary]"
```

```python
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

load_dotenv("/root/dvbi/postgres/.env", override=True)
db_url = URL.create(
    "postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",
    port=5432,
    database="postgres",
)
engine = create_engine(db_url)

with engine.begin() as conn:
    conn.execute(text("create schema if not exists ex_api"))
    conn.execute(text("""
        create table if not exists ex_api.fib (
            fib_id serial primary key,
            n integer,
            fib integer,
            fetch_time timestamp(0)
        )
    """))

df = pd.read_csv("data/fib.csv", parse_dates=["fetch_time"])
in_table = pd.read_sql("select n from ex_api.fib", engine)
new = df[~df["n"].isin(in_table["n"])]
new.to_sql("fib", engine, schema="ex_api", if_exists="append", index=False)
print(f"new rows: {len(new)}")
print(pd.read_sql("select count(*) as n_rows, max(fib) as max_fib from ex_api.fib",
                  engine))
```

```text
new rows: 12                    (10 if data/fib.csv is still from exercise 7)
   n_rows  max_fib
0      12      144
```

- c) Second run: `new rows: 0`, still 12 rows: every `n` is already in the table, so `~isin` keeps nothing.
- d) With `new = df`: `new rows: 12`, and the table has **24** rows: every run of a plain load adds the same rows again.
- e) Positron runs on the droplet, where the postgres container's port 5432 is published, so `localhost:5432` reaches it. Inside another container, `localhost` is that container itself; on the Docker network the database is reached by its container name, `postgres`.
