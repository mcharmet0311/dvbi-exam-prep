# Data Integration I

_Source: Data integration I.html — 26 slides_

## 1. Data Integration I

## 2. The Need for Data Integration

- Data Heterogeneity: Data sources are increasingly heterogeneous, requiring comprehensive integration
- Knowledge Discovery: Effective data integration is crucial for knowledge discovery
- Data ≠ knowledge: Accumulation of data alone lacks value. The real worth lies in extracting useful insights and detecting trends
- Heterogeneity Challenges: Differences in data sources’ architectures, access methods, and data structure add complexity to integration

## 3. Extract-Transform-Load (ETL) using Python

- In this lecture, we will focus on how we can read and write data to a Postgres server from Python
- We will end with an example where Python is used to perform the Extract-Transform-Load (ETL) process
  - Extract: We will get Microsoft price data from an API
  - Transform: We will transform the data so it is in UTC time, and restructure the data
  - Load: We will load our transformed data into a Postgres table
- The ETL runs as a pipeline in our containers: the python container gets the data and loads it into the postgres container

## 4. Connections to Postgres

- A *connection* is an open, logged-in link to the Postgres server: SQL queries go over it, and rows come back
- Postgres listensThe main Postgres process waits for new connections on port 5432 on one port, 5432. A client asks there for a connectionIt opens with a handshake. The client uses the host and port only to find Postgres, and sends just the user and the database name Postgres then asks for the password. The client answers with proof that it knows the password, never the password itself A connection is known by four values: the client’s IP address and port, and the server’s IP address and port. The client’s computer picks a free port for each new connection So Postgres knows that everything arriving on a connection comes from the client that logged in on it
- Postgres starts a backendWhen a connection opens, the main process starts a new process for it: a backend. The backend handles the communication between the client and the Postgres server on that connection It keeps the state: it remembers what the client did earlier on the connection, e.g. an open transaction. In contrast, a web API is stateless: it forgets each request, so every request carries the key again When the connection closes, the process stops, and the state is gone Each backend costs memory, so Postgres allows at most 100 connections at a time (`max_connections`), a new process. The connection stays open until the client or the server closes it

## 5. Python and Postgres

- Python connects to Postgres with two packages:
  - `sqlalchemy` makes an *engine*A Python object that we make once, on slide 9: `engine = create_engine(db_url)` It holds the connection string, but does not connect yet At the first read or write, it gets a connection from the driver, and then reuses it from the connection string. The engine manages the connections to Postgres
  - `psycopg` is the driverA package written for one database system: `psycopg` for Postgres, `pymysql` for MySQL It knows the format that the Postgres server expects: it sends our SQL in that format, and turns the server’s answer into Python values, e.g. numbers, text and dates `"postgresql+psycopg"` on slide 9 tells the engine which driver to use: it sends our SQL to Postgres and brings the answer back

## 6. Adding the packages

One command adds both packages (slide 7):

```bash
uv add sqlalchemy "psycopg[binary]"
```

**1**

**2**

**3**

**4**

1. `sqlalchemy`: just the name of the package, as `requests` and `pandas`
2. `psycopg`: the name of the driver’s package
3. `[binary]`: an *extra*, an optional part of the package. It adds the package `psycopg-binary`, with the PostgreSQL library that psycopg needs. Nearly the same as `uv add sqlalchemy psycopg psycopg-binary`, but the `[binary]` ties the two to one version: psycopg 3.3.9 gets psycopg-binary 3.3.9
4. The quotes keep the brackets part of the name

## 7. Getting ready in Positron

1. In the terminal, add the packages of this lecture to the uv project:
```bash
cd /root/dvbi
uv add sqlalchemy "psycopg[binary]"
```
The project folder, with `pyproject.toml`
`uv add` writes the packages in `pyproject.toml` and `uv.lock`, and installs them in `.venv` `[binary]` adds the PostgreSQL library that psycopg needs, as in our Dockerfile uv lists what it installed: psycopg, psycopg-binary, sqlalchemy and typing-extensions
2. Create the folder `15-integration`1 in `/root/dvbi`, and in it the file `integration_examples.py`
3. Start `integration_examples.py` with the imports of this lecture2:
```python
import os

import pandas as pd
import requests
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text
```
`os` gives access to the environment variables, e.g. the values from a `.env` file
pandas reads the results of queries into data frames, and writes data frames into tables
Sends requests to APIs
Reads `.env` files
Three names from sqlalchemy: `URL` and `create_engine` make the connection, and `text` marks a string as SQL

/root/dvbi project folder

- 13-apis/
- 14-scheduling/
- 15-integration/ this lecture
  - integration_examples.py
- postgres/
  - .env the database login
- python/
  - Dockerfile
- .env your API key
- compose.yaml
- pyproject.toml now with sqlalchemy and psycopg
- uv.lock

1. Remember to set `15-integration` as the working directory in the active console
2. `import requests` gives us the whole package under its name, so we write `requests.get(...)` (`import pandas as pd` does the same under the short name `pd`). `from dotenv import load_dotenv` gives us only the names after `import`, so we use them without the package name: `load_dotenv(...)`

## 8. Reaching the database

The database runs in the postgres container. The host in the connection depends on where the code runs:

- `localhost` always means the place where the code runs. Positron runs on the droplet, where port 5432 leads to the postgres container
- In the python container, `localhost` is the container itself, so instead it reaches the database by its name, `postgres`
- On a Docker network, we normally use names instead of IP addresses: a container’s IP address can change when it is created again, but its name stays the same

## 9. Connecting to Postgres from Python

Under the imports, read the login from `postgres/.env` and connect:

```python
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

print(pd.read_sql("select current_user, current_database()", engine))
```

Reads the file of the postgres container: its lines become environment variables The full path, because the file is not in the folder you work in `override=True`: the values in the file overwrite environment variables that already exist with the same names, here `POSTGRES_USER` and `POSTGRES_PASSWORD`

Builds the connection string, which SQLAlchemy calls a URL: everything needed to connect to Postgres The driver, the credentials (user and password) and the connection details (host, port and database)

The type of database, PostgreSQL, and the driver, psycopg

The user and password from `postgres/.env`: they never appear in the code

The user and password from `postgres/.env`: they never appear in the code

Positron runs on the droplet, where port 5432 leads to the postgres container (slide 8)

The port of Postgres

The database `postgres`, which the server made when the container was created

Makes the engine from the connection string. It connects at the first query, and reuses that connection after that

A first query, to check the connection: the user we are logged in as, and the database

Console

```
  current_user current_database
0     postgres         postgres
```

The answer is a data frame: one row, with a column per value of the query

Logged in as the user `postgres`, in the database `postgres`: the connection works

The login in postgres/.env

postgres/.env

```bash
# The database user
POSTGRES_USER=postgres
POSTGRES_PASSWORD=ThisIs4ThePassword
```

- The postgres container got its user and password from this file (through `compose.yaml`). Python reads the same file, so the password stays out of the code
- Git ignores the file: the line `.env` in `.gitignore` covers every file named `.env`

## 10. Exercise: Get connected

1. In the terminal, check that you have a Docker network called `dvbi_network` (`docker network ls`)
  - Inspect the network (`docker network inspect dvbi_network`) and find the IP address of your postgres container on the network. Notice that this IP is different from the IP address you use when connecting to the postgres container from DBeaver on your own computer
2. Complete the steps on slides 7 and 9: add the packages, create `15-integration/integration_examples.py`, and connect to your Postgres server from Positron

## 11. Read and write to Postgres I - create a table

Create the schema `intg1` and in it the table `department`, with a column `last_update`:

```python
with engine.begin() as conn:
    conn.execute(text("create schema if not exists intg1"))
    conn.execute(text("""
        create table if not exists intg1.department (
            department_code serial primary key,
            department_name varchar(255),
            department_location varchar(255),
            last_update timestamp(0) without time zone
                default current_timestamp(0)
        )
    """))
```

Opens a connection to the database, `conn`, for the indented lines (the figure on the right)

`text()` marks the string as SQL, and `conn.execute()` sends it to Postgres `if not exists`: no error when you run the line again

`"""` starts a text that can span several lines: here the SQL of the table

Postgres numbers the departments: 1, 2, 3, …

When a row is inserted, Postgres fills in the time

When a row is inserted, Postgres fills in the time

`"""` ends the text. Then `text(` and `execute(` are closed

The with block

setup

`with``engine.begin()` returns a *context manager* object, and `with` starts itThe object knows how to clean up after the indented lines. If one of the SQL statements fails, it rolls back the ones that already ran

engine.begin() as conn:

conn

gets a connection from the engine

The indented lines

Send the SQL over

conn

. Postgres runs each command, but nothing is saved yet

cleanup

Commit

The changes are saved in the database

Rollback

The lines after it don't run, and the changes are undone. The error is shown

The connection goes back to the engine

## 12. Read and write to Postgres II - two ways to insert

Insert four departments with SQL, and two more from a data frame:

```python
with engine.begin() as conn:
    conn.execute(text("""
        insert into intg1.department
        values (default, 'Computer Science', 'Aarhus C'),
               (default, 'Economics and Business Economics', 'Aarhus V'),
               (default, 'Law', 'Aarhus C'),
               (default, 'Medicine', 'Aarhus C')
    """))

df = pd.DataFrame({
    "department_name": ["Education", "Chemistry"],
    "department_location": ["Aarhus N", "Aarhus C"],
})
df.to_sql(
    "department",
    engine,
    schema="intg1",
    if_exists="append",
    index=False,
)
```

A new connection: the rows are saved when the block ends

Precisely the SQL you know: plain text that we send to Postgres

`default`: Postgres gives the department its number. `last_update` is left out, so it gets its default too

A data frame with two departments (the note on the right) `pd` is pandas under a short name, which we give it in the import: `import pandas as pd` (slide 7) `pd.DataFrame` is the class `DataFrame` from pandas. Calling it makes an object of the class, and `df =` gives the object its name

Writes the rows of the data frame into a table Like the `with` block: if one row fails, all the rows are rolled back, and none are saved `.to_sql()` is a method: a function that belongs to the class `DataFrame`, so every data frame has it. It works on the data frame before the dot, `df` The console shows `-1`: psycopg does not report how many rows it wrote. The next slide checks the table

The table

The engine: where the database is

The schema of the table

Add the rows to the table that is there. Without it, `to_sql` stops with an error when the table exists

Leave out the index of the data frame (0 and 1): the table has no column for it

From data frame to table

|  | department_name | department_location |
|---|---|---|
| 0 | Education | Aarhus N |
| 1 | Chemistry | Aarhus C |

- `to_sql` writes each row of the data frame as a row of the table, and matches the columns by their names
- The data frame has no `department_code` and no `last_update`, so Postgres fills in their default values

## 13. Read and write to Postgres III - read the table back

Fetch the table back into a data frame, to check the inserts:

```python
department = pd.read_sql("select * from intg1.department", engine)
print(department)
```

The query is a text of SQL. `pd.read_sql` sends it to Postgres and returns the result as a data frame `pd.read_sql()` is a function, not a method: it belongs to the pandas module, as `os.getenv()` belongs to `os`

Prints the data frame

Console

```
   department_code                   department_name department_location  \
0                1                  Computer Science            Aarhus C
1                2  Economics and Business Economics            Aarhus V
2                3                               Law            Aarhus C
3                4                          Medicine            Aarhus C
4                5                         Education            Aarhus N
5                6                         Chemistry            Aarhus C

          last_update
0 2026-11-19 19:34:48
1 2026-11-19 19:34:48
2 2026-11-19 19:34:48
3 2026-11-19 19:34:48
4 2026-11-19 19:34:48
5 2026-11-19 19:34:48
```

The table is wider than the console’s 80 characters, so pandas prints the last column below the others. The `\` says that the table goes on below

The four departments from the insert statement

The four departments from the insert statement

The four departments from the insert statement

The four departments from the insert statement

The two departments from the data frame

The two departments from the data frame

The last column: the time of the inserts, in UTC (the time zone of the database)

The default values

- Postgres filled in `department_code` and `last_update` by itself, for all six rows
- In Positron’s Variables pane, the table icon next to `department` opens the Data Explorer, with all the columns side by side

## 14. Exercise: Read and write

1. From Python on the droplet, do the following in your Postgres server (i.e. the Postgres server running in your postgres container):
  - In the `intg1` schema, create a table called `students` with the following columns:
    - `student_id`: an autoincrementing integer column holding the primary key
    - `student_name`: a varchar column where each entry can hold a maximum of 255 characters
    - `department_code`: an integer column
  - Insert two students into the `students` table with an insert statement (`conn.execute`)
  - Insert two students into the `students` table from a data frame (`df.to_sql`)
  - Use `pd.read_sql` to fetch the `students` data from Postgres and confirm that your inserts were successful

## 15. Exercise: Read and write - answer

Run it in Positron on the droplet, after the imports and the engine of slides 7 and 9

```python
with engine.begin() as conn:
    conn.execute(text("""
        create table if not exists intg1.students (
            student_id serial primary key,
            student_name varchar(255),
            department_code integer
        )
    """))
    conn.execute(text("""
        insert into intg1.students
        values (default, 'Anna Jensen', 1),
               (default, 'Mads Nielsen', 2)
    """))

df = pd.DataFrame({
    "student_name": ["Sofie Hansen", "Emil Larsen"],
    "department_code": [3, 4],
})
df.to_sql("students", engine, schema="intg1", if_exists="append", index=False)

students = pd.read_sql("select * from intg1.students", engine)
print(students)
```

## 16. ETL with Python

```python
load_dotenv(override=True)
rapidapi_key = os.environ["RAPIDAPI_KEY"]

url = "https://alpha-vantage.p.rapidapi.com/query"
params = {"function": "SYMBOL_SEARCH", "keywords": "Microsoft"}
headers = {
    "x-rapidapi-key": rapidapi_key,
    "x-rapidapi-host": "alpha-vantage.p.rapidapi.com",
}

response = requests.get(url, params=params, headers=headers)
symbols = response.json()

matches = pd.DataFrame(symbols["bestMatches"])
print(matches[["1. symbol", "2. name", "4. region"]])
```

Reads your key from `/root/dvbi/.env`

Alpha Vantage’s base URL on RapidAPI, with the path `query`

`SYMBOL_SEARCH`: the endpoint “Search” of Alpha Vantage. Our search words go in `keywords`

Your key, and the API we call on RapidAPI

Sends the request, and `.json()` turns the answer into Python dictionaries and lists

`bestMatches` holds a list of dictionaries, one per match. `pd.DataFrame` makes a row of each

Prints three of the columns: the symbol, the name and the region

Console

```
    1. symbol                     2. name         4. region
0    MSF0.FRK         MICROSOFT CORP. CDR         Frankfurt
1        MSFT       Microsoft Corporation     United States
2     MSF.DEX       Microsoft Corporation             XETRA
3     MSF.FRK       Microsoft Corporation         Frankfurt
4  MSFT34.SAO       Microsoft Corporation  Brazil/Sao Paolo
5    MSFT.TRT  Microsoft CDR (CAD Hedged)           Toronto
```

One row per match, the best match first. We print three of the columns

Microsoft on the US stock market: the symbol `MSFT`, the second-best match

- On rapidapi.com, we use the API “Alpha Vantage” to get intraday stock prices for Microsoft
- First, we investigate if Alpha Vantage has prices for Microsoft: we search for its symbol

## 17. Extract with Python

```python
params = {
    "function": "TIME_SERIES_INTRADAY",
    "symbol": "MSFT",
    "interval": "1min",
    "outputsize": "compact",
}

response = requests.get(url, params=params, headers=headers)
data = response.json()

print(data.keys())
for key, value in data["Meta Data"].items():
    print(f"{key}: {value}")
```

The endpoint for prices during the day. Alpha Vantage lists each value of `function` as an endpoint, but they all use the path `query`

The symbol of Microsoft, from the previous slide

A price for every minute. Other intervals are e.g. `5min` and `60min`

`compact`: the latest 100 prices

`url` and `headers` from the previous slide: the same base URL, path and key

The keys of the dictionary: its two parts Only the key `message`? Then `print(data["message"])` shows why, e.g. that you have not subscribed to the API

Prints the information about the data, one line per key

Console

```
dict_keys(['Meta Data', 'Time Series (1min)'])
1. Information: Intraday (1min) open, high, low, close prices and volume
2. Symbol: MSFT
3. Last Refreshed: 2026-11-18 19:59:00
4. Interval: 1min
5. Output Size: Compact
6. Time Zone: US/Eastern
```

The two keys of the answer: information about the data, and the prices

The time of the newest price, in New York time

The times are New York time: US/Eastern. Slide 20 converts them to UTC

## 18. Exercises: Extract

1. Go to rapidapi.com and subscribe to the free plan of the “Alpha Vantage” API. Your key should already be in `.env`
2. Using the “Alpha Vantage” API: Search for another stock (preferably given in the “UTC-04” timezone – which corresponds to the “US/Eastern” timezone) and find its symbol. Then request its intraday data with an interval of 60 minutes, and print the keys and values of `"Meta Data"` in a loop, as on slide 17
An example: Tesla, symbol TSLA (United States, UTC-04). In Positron on the droplet, after the code of slide 16:
Search, and find the symbol
```python
params = {"function": "SYMBOL_SEARCH", "keywords": "Tesla"}
response = requests.get(url, params=params, headers=headers)
symbols = response.json()
matches = pd.DataFrame(symbols["bestMatches"])
print(matches[["1. symbol", "2. name", "4. region", "7. timezone"]])
```
Request the data, and print its Meta Data
```python
params = {
 "function": "TIME_SERIES_INTRADAY",
 "symbol": "TSLA",
 "interval": "60min",
 "outputsize": "compact",
}
response = requests.get(url, params=params, headers=headers)
data = response.json()
for key, value in data["Meta Data"].items():
 print(f"{key}: {value}")
```

## 19. Transform with Python I - from JSON to a data frame

```python
prices = data["Time Series (1min)"]
df = pd.DataFrame.from_dict(prices, orient="index", dtype=float)
df.columns = ["open", "high", "low", "close", "volume"]
```

The prices: the value of the key `"Time Series (1min)"` (the note on the right)

A data frame with a row per minute: `orient="index"` (below) `dtype=float`: the prices come as text, e.g. `"514.0188"`, and become numbers

Shorter column names, the same as in the table we load into

The keys as rows or as columns

In `from_dict`, `orient` decides whether the keys of `prices` (the times) become rows or columns. The inner keys (`"1. open"` …) become the other

`orient="index"`: the keys become rows, so 100 rows and 5 columns

|  | 1. open | … | 5. volume |
|---|---|---|---|
| 2026-11-18 19:59:00 | 514.0188 | … | 1829.0 |
| 2026-11-18 19:58:00 | 514.4800 | … | 407.0 |
| … | … | … | … |

The default, `orient="columns"`: the keys become columns, so 5 rows and 100 columns

|  | 2026-11-18 19:59:00 | … |
|---|---|---|
| 1. open | 514.0188 | … |
| … | … | … |
| 5. volume | 1829.0 | … |

We want a row per minute, as in the table we load into: so `orient="index"`

The structure of data

The answer,

data

: a dictionary with two keys

{

"Meta Data": { … },

about the request

**"Time Series (1min)"**: {

its value → prices

**"2026-11-18 19:59:00"**: {

key → row

**"1. open"**: "514.0188",

inner key → column

…

"5. volume": "1829"

},

…

}

}

`data["Time Series (1min)"]` takes the value of the second key by its name: the prices, with a key per minute

## 20. Transform with Python II - from New York time to UTC

```python
df.index = (
    pd.to_datetime(df.index)
    .tz_localize("America/New_York")
    .tz_convert("UTC")
    .tz_localize(None)
)
df.index.name = "timestamp"
df = df.reset_index()

print(df.head())
```

The index holds the times as text. We turn them into UTC times, step by step (the note on the right)

Text to times, e.g. 19:59 on 18 November

The times are New York time (US/Eastern, slide 17)

The same moments in UTC: 19:59 in New York is 00:59 UTC the next day (UTC − 5 hours in winter)

Drops the time zone and keeps the UTC times, for a column without time zone in Postgres

The index is called `timestamp`, and `reset_index()` makes it a column, the first one

The first five rows

Console

```
            timestamp      open    high       low     close  volume
0 2026-11-19 00:59:00  514.0188  514.30  513.9287  513.9287  1829.0
1 2026-11-19 00:58:00  514.4800  514.49  514.0122  514.0301   407.0
2 2026-11-19 00:57:00  513.9473  514.53  513.6000  514.4800  1376.0
3 2026-11-19 00:56:00  513.9400  514.00  513.2817  513.2817   330.0
4 2026-11-19 00:55:00  513.4700  514.00  513.4700  514.0000   914.0
```

`timestamp` is the first column now, with the times in UTC

The newest price: 19:59 in New York on 18 November is 00:59 UTC on 19 November. The prices are numbers now

One time, step by step

- `"2026-11-18 19:59:00"`: the time as text, in New York time
- `pd.to_datetime()` gives `2026-11-18 19:59:00`: a time, but without a time zone
- `.tz_localize("America/New_York")` gives `2026-11-18 19:59:00-05:00`: New York time, 5 hours behind UTC
- `.tz_convert("UTC")` gives `2026-11-19 00:59:00+00:00`: the same moment in UTC
- `.tz_localize(None)` gives `2026-11-19 00:59:00`: the UTC time, without the time zone
- `df.index.name` names the index `timestamp`, and `reset_index()` makes it the first column

## 21. Containerized ETL

## 22. Creating the Postgres table

Normally, the table would already exist when doing ETL. Create it from Positron:

```python
with engine.begin() as conn:
    conn.execute(text("create schema if not exists intg2"))
    conn.execute(text("""
        create table if not exists intg2.prices (
            id serial primary key,
            timestamp timestamp(0) without time zone,
            open numeric(30,4),
            high numeric(30,4),
            low numeric(30,4),
            close numeric(30,4),
            volume numeric(30,4)
        )
    """))
```

A connection for the indented lines, as on slide 11

A new schema for the prices

Postgres numbers the rows: the data frame has no `id`

The time in UTC, without the time zone, in whole seconds

A number with up to 30 digits, 4 of them after the decimal point

Table and data frame

- The columns `timestamp` to `volume` have the names of the data frame’s columns (slides 19 and 20), so `to_sql` can fill them
- Postgres fills in `id`

## 23. The python container gets the same packages

- The python container will run our ETL, so its image needs the packages of the uv project

1. Make the file `python/requirements.txt` with the packages of `uv.lock`:
```bash
cd /root/dvbi
uv export --no-hashes -o python/requirements.txt
```
`uv export` writes the packages of `uv.lock`, one per line, with the exact versions that `.venv` has `--no-hashes`: without the checksums of the package files `-o`: the file to write (o for output). uv also prints the list
2. Replace the contents of `python/Dockerfile` with the file on the right. Its last lines are new (marked)
3. Build the image, with a new tag:
```bash
cd /root/dvbi/python
docker image build --tag python:1.1.0 .
```
The tag `1.1.0`: the next version of our image

- After a new `uv add`, export the packages and build the image again

Update the python/Dockerfile

```dockerfile
# Start from the image of the python container
FROM astral/uv:python3.14-trixie-slim

# Install Linux programs
RUN apt-get update && apt-get install -y \
    git \
    cron

# Install the Python packages of our uv project
COPY requirements.txt /tmp/requirements.txt
RUN uv pip install --system -r /tmp/requirements.txt
```

The image with Python 3.14 and uv (unchanged)

`COPY` copies `requirements.txt` from the folder of the build, `python`, into the image

`-r`: installs the packages listed in the file, at their versions. Before, the packages were listed here

## 24. The python container gets its scripts and keys

1. Create the folder `app` in `python`, for the scripts that the python container will be running
2. In `compose.yaml`, change the python service as on the right: the new image, the keys, and the folder `app` as a new volume (marked)
3. Create the python container again: `cd /root/dvbi`, then `docker compose up -d`Compose creates the python container again, as its setup changed. dash and postgres keep running
4. Remove the old image, which no container uses now: `docker rmi python:1.0.0`

Scripts and keys in the container

- The container sees only the folder `python/app`, as `/app`. A changed script is used at its next run: no new image and no restart
- `env_file` gives the container the keys when it is created. After a change in a `.env` file, run `docker compose up -d` again
- Two `.env` files: one for the database login and one for your API key. In practice, one `.env` file for a project is normally preferable

Update the python service in compose.yaml

```yaml
  python:
    image: python:1.1.0
    container_name: python
    stdin_open: true
    env_file:
      - ./.env
      - ./postgres/.env
    volumes:
      - data:/data
      - ./python/app:/app
    networks:
      - dvbi_network
    command: bash
```

The image from the previous slide

The values of these files become environment variables of the container, e.g. `RAPIDAPI_KEY`

Your API key

The database login: the file of the postgres service

A bind mount, as for the dash container: the folder `python/app` appears as `/app` in the container

## 25. Load with Python - the pipeline in etl.py

```python
import os

import pandas as pd
import requests
from sqlalchemy import URL, create_engine

# Extract: the newest Microsoft prices from Alpha Vantage
url = "https://alpha-vantage.p.rapidapi.com/query"
params = {
    "function": "TIME_SERIES_INTRADAY",
    "symbol": "MSFT",
    "interval": "1min",
    "outputsize": "compact",
}
headers = {
    "x-rapidapi-key": os.environ["RAPIDAPI_KEY"],
    "x-rapidapi-host": "alpha-vantage.p.rapidapi.com",
}
response = requests.get(url, params=params, headers=headers)
data = response.json()

# Transform: a data frame with the times in UTC
prices = data["Time Series (1min)"]
df = pd.DataFrame.from_dict(prices, orient="index", dtype=float)
df.columns = ["open", "high", "low", "close", "volume"]
df.index = (
    pd.to_datetime(df.index)
    .tz_localize("America/New_York")
    .tz_convert("UTC")
    .tz_localize(None)
)
df.index.name = "timestamp"
df = df.reset_index()

# Load: add the rows to the table intg2.prices
db_url = URL.create(
    "postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="postgres",
    port=5432,
    database="postgres",
)
engine = create_engine(db_url)
df.to_sql("prices", engine, schema="intg2",
          if_exists="append", index=False)
print(f"Loaded {len(df)} prices into intg2.prices")
```

The imports of slide 7, without `load_dotenv` and `text`

The request of slide 17

Your key: an environment variable of the container, from `env_file` (slide 24)

The transformation of slides 19 and 20

The engine of slide 9, but with another host

The login: environment variables of the container, as the key

The login: environment variables of the container, as the key

In the python container, the database is found by its name on dvbi_network (slide 8)

Adds the rows to the table of slide 22, as on slide 12

One line of output: what the script loaded

## 26. Run the pipeline in the python container

1. Create the file `python/app/etl.py` with the code of the previous slide
2. In the terminal, run `etl.py` in the python container:
```bash
docker exec python python /app/etl.py
```
`docker exec python` runs a command in the python container `python /app/etl.py`: the container’s Python runs the script, with the packages of the image `/app` is the folder `python/app` (slide 24)
Terminal
```
root@dvbi2026:~/dvbi# docker exec python python /app/etl.py
Loaded 100 prices into intg2.prices
```
The print at the end of `etl.py`: the pipeline ran in the python container
3. In Positron, check the table from `integration_examples.py`:
```python
prices = pd.read_sql("select * from intg2.prices", engine)
print(prices.head())
```
Console
```
 id timestamp open high low close volume
0 1 2026-11-19 00:59:00 514.0188 514.30 513.9287 513.9287 1829.0
1 2 2026-11-19 00:58:00 514.4800 514.49 514.0122 514.0301 407.0
2 3 2026-11-19 00:57:00 513.9473 514.53 513.6000 514.4800 1376.0
3 4 2026-11-19 00:56:00 513.9400 514.00 513.2817 513.2817 330.0
4 5 2026-11-19 00:55:00 513.4700 514.00 513.4700 514.0000 914.0
```
`id`: Postgres numbered the rows as they were loaded
The newest price, in UTC, as the pipeline loaded it

The pipeline

- Extract and transform ran in the python container, and the load went over dvbi_network into the postgres container
- Positron reads the same table on the droplet, through `localhost`
- Running `etl.py` again adds the same prices again. In the next lecture, the pipeline runs on a schedule and only adds new prices
- `KeyError: 'Time Series (1min)'` means that the API sent no prices: check your key and your subscription (slide 17)

- Complete the steps from slides 22 to 26
