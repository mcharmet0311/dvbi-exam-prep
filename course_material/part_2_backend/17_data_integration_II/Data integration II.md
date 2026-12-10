# Data Integration II

_Source: Data integration II.html — 24 slides_

## 1. Data Integration II

## 2. Example of ETL with scheduling and visualization

- In this lecture, we will utilize an example to recap some of the material covered so far in the course
- The goal is to create a chart of stock prices, where you choose the stock:
  - Microsoft or
  - Tesla
- The chart should be publicly available from the internet
- The chart should automatically update approximately every 15 minutes
- We should store the stock prices in a database

## 3. Not a Dash lecture

- To complete the example, we will use a small Dash app, so we also visualize the data
  - However, this is not a Dash lecture – you know Dash from Martin’s lectures
- The app reads the prices from our database and runs in the dash container from Docker II, so the chart is on the internet

## 4. The pipeline of the example

- Each part of the pipeline comes from an earlier lecture: in this lecture, we connect them

## 5. Steps of the Integration and Visualization

1. Prepare tables in Postgres
  - Python: `create_tables.py`, in Positron
2. Create a Python script, which
  1. Extracts stock data from an API
  2. Transforms the data
  3. Detects which prices are new, i.e. not yet in the database
  4. Writes the new prices to the database
  5. Prints a line of output, which cron writes to a log
  - Python: `api_to_db.py`, in the python container
3. Test the script in step 2
  - Python: `check_api_to_db.py`, in Positron

## 6. Steps of the Integration and Visualization

1. Run `api_to_db.py` on a cron schedule
  1. cron runs it every 15 minutes, in the python container
2. Build a new dash image, with the packages for the database and for the app’s cards
3. Replace the Dash app in the folder `dash` with an app that shows the prices
4. Create the dash container again, from the new image and with the login of the database
5. Test the Dash app
  1. We can e.g. delete some prices from the database, and confirm that the app changes the chart

## 7. 1. Prepare tables in Postgres I

![Database diagram of the two tables. prices has the columns price_sk (primary key), symbol_fk, timestamp_utc, open, high, low, close and volume. symbols has the columns symbol_sk (primary key), symbol, name, type, region, market_open_local_time, market_close_local_time, timezone and currency. A dotted line links symbol_fk in prices to symbol_sk in symbols.](Data integration II_img/s07_1.png)

Holds the actual price data for all symbols (in our case, all price data for Microsoft and Tesla)

Holds meta-information about symbols. E.g. the `symbol` for Microsoft is `MSFT`

A foreign key from the `prices` table points to the primary key of the `symbols` table.
`price_sk` and `symbol_sk` are both surrogate primary keys

## 8. 1. Prepare tables in Postgres II

1. Create the folder `16-integration`1 in `/root/dvbi`, and in it the file `create_tables.py`
2. Start `create_tables.py` with the imports and the engine of lecture 15:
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
```
Without `requests`: this file sends no requests to an API
The database login, from the file of the postgres container
Positron runs on the droplet, where the database is at `localhost`
The engine connects to the database each time we use it

/root/dvbi project folder

- 15-integration/
- 16-integration/ this lecture
  - create_tables.py step 1
  - check_api_to_db.py step 3
- dash/
  - Dockerfile step 5
  - app.py step 6
- postgres/
  - .env the database login
- python/app/ scripts of the python container
  - etl.py
  - api_to_db.py step 2
- .env your API key
- compose.yaml step 7
- crontab.txt step 4

1. Remember to set `16-integration` as the working directory in the active console

## 9. 1. Prepare tables in Postgres III

Create the schema `quotes` and the table `quotes.symbols`:

```python
with engine.begin() as conn:
    conn.execute(text("create schema if not exists quotes"))
    conn.execute(text("""
        create table if not exists quotes.symbols (
            symbol_sk serial primary key,
            symbol varchar(50),
            name varchar(150),
            type varchar(50),
            region varchar(100),
            market_open_local_time varchar(20),
            market_close_local_time varchar(20),
            timezone varchar(50),
            currency varchar(20)
        )
    """))
```

A connection for the indented lines. The changes are saved when the block ends

A new schema to hold our price data

Postgres numbers the symbols 1, 2, …: a surrogate key

The symbol of the stock, e.g. `MSFT`

When the market opens and closes, in its own time zone

When the market opens and closes, in its own time zone

SQL from Python

- The SQL is precisely as we have learned in the SQL lectures
- It does not matter which program sends it, e.g. DBeaver or Python: Postgres evaluates the text according to its own rules

## 10. 1. Prepare tables in Postgres IV

Insert Microsoft and Tesla, and check the table:

```python
with engine.begin() as conn:
    conn.execute(text("""
        insert into quotes.symbols
        values (default, 'MSFT', 'Microsoft Corporation', 'Equity',
                'United States', '09:30', '16:00', 'UTC-04', 'USD'),
               (default, 'TSLA', 'Tesla Inc', 'Equity',
                'United States', '09:30', '16:00', 'UTC-04', 'USD')
    """))

symbols = pd.read_sql("select * from quotes.symbols", engine)
print(symbols)
```

Run the insert once: a second run adds both symbols again, with the keys 3 and 4

`default`: Postgres gives each symbol its key, 1 for MSFT and 2 for TSLA The values come from Alpha Vantage’s search

Fetches the table, to check the insert

Console

```
   symbol_sk symbol                   name    type         region  \
0          1   MSFT  Microsoft Corporation  Equity  United States
1          2   TSLA              Tesla Inc  Equity  United States

  market_open_local_time market_close_local_time timezone currency
0                  09:30                   16:00   UTC-04      USD
1                  09:30                   16:00   UTC-04      USD
```

The table is wider than the console’s 80 characters, so pandas prints the last four columns below the others

Microsoft has the key 1: its prices get `symbol_fk` 1

Tesla has the key 2

Check the first insert

- `symbol_sk` is of the type `serial`, so Postgres inserts autoincrementing integers in it: the keys are unique
- It is good practice to check that the data has been inserted correctly when initializing a new table and doing the first `insert into` statement

## 11. 1. Prepare tables in Postgres V

Create the table `quotes.prices`, with a foreign key to `quotes.symbols`:

```python
with engine.begin() as conn:
    conn.execute(text("""
        create table if not exists quotes.prices (
            price_sk serial primary key,
            symbol_fk integer,
            timestamp_utc timestamp(0) without time zone,
            open numeric(30,4),
            high numeric(30,4),
            low numeric(30,4),
            close numeric(30,4),
            volume numeric(30,4),
            constraint fk_symbol foreign key (symbol_fk)
                references quotes.symbols (symbol_sk)
        )
    """))
```

Postgres numbers the prices: a surrogate key

The key of the symbol in `quotes.symbols`

The time in UTC, without the time zone, as the transform gives it

A number with up to 30 digits, 4 of them after the decimal point

A foreign key: each `symbol_fk` must be a `symbol_sk` in `quotes.symbols`

A foreign key: each `symbol_fk` must be a `symbol_sk` in `quotes.symbols`

Referential integrity

- To help maintain referential integrity, the column `symbol_fk` holds a foreign key pointing to `symbol_sk` in `quotes.symbols`
- Postgres refuses a price whose `symbol_fk` is not a symbol in `quotes.symbols`

- Complete the steps from slides 8 to 11

## 12. 2. Script to be scheduled I

`python/app/api_to_db.py` is an updated version of `etl.py` from lecture 15 with a loop over the symbols. The marked lines are new or changed

```python
import os
from datetime import datetime

import pandas as pd
import requests
from sqlalchemy import URL, create_engine

db_url = URL.create(
    "postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="postgres",
    port=5432,
    database="postgres",
)
engine = create_engine(db_url)

url = "https://alpha-vantage.p.rapidapi.com/query"
headers = {
    "x-rapidapi-key": os.environ["RAPIDAPI_KEY"],
    "x-rapidapi-host": "alpha-vantage.p.rapidapi.com",
}

symbols = pd.read_sql("select symbol_sk, symbol from quotes.symbols", engine)

for symbol_sk, symbol in symbols.itertuples(index=False):
    # Extract: the newest prices of the symbol
    params = {
        "function": "TIME_SERIES_INTRADAY",
        "symbol": symbol,
        "interval": "15min",
        "outputsize": "compact",
    }
    response = requests.get(url, params=params, headers=headers)
    data = response.json()
    # Transform: a data frame with the times in UTC
    prices = data["Time Series (15min)"]
    df = pd.DataFrame.from_dict(prices, orient="index", dtype=float)
    df.columns = ["open", "high", "low", "close", "volume"]
    df.index = (
        pd.to_datetime(df.index)
        .tz_localize("America/New_York")
        .tz_convert("UTC")
        .tz_localize(None)
    )
    df.index.name = "timestamp_utc"
    df = df.reset_index()
    df["symbol_fk"] = symbol_sk
    # Keep only the prices that are not in the table yet
    sql = f"select timestamp_utc from quotes.prices where symbol_fk = {symbol_sk}"
    in_table = pd.read_sql(sql, engine)
    df = df[~df["timestamp_utc"].isin(in_table["timestamp_utc"])]
    # Load: add the new prices to quotes.prices
    df.to_sql("prices", engine, schema="quotes", if_exists="append", index=False)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{now}: {symbol}, new prices: {len(df)}")
```

For the time in the output

The login and the key are environment variables of the container, as for `etl.py`

The login and the key are environment variables of the container, as for `etl.py`

The engine of `etl.py`, now at the top: the script reads from the database before it loads

The script runs in the python container, which finds the database by its name

The request of `etl.py`: the same base URL and key

The symbols to update: the rows of `quotes.symbols` (next slide)

Runs the indented lines once for each symbol (next slide)

The symbol of the round: MSFT, then TSLA

A price every 15 minutes

The prices are under the key `Time Series (15min)`: the interval is part of its name

The transformation of `etl.py`

The name of the column in `quotes.prices`

A new column: the key of the symbol, in every row

Keeps only the prices that are not in the table yet (slide 14)

Keeps only the prices that are not in the table yet (slide 14)

Keeps only the prices that are not in the table yet (slide 14)

Adds the new rows to `quotes.prices`

The time now, as text

One line per symbol, which cron writes to the log (slide 18)

## 13. 2. Script to be scheduled II

The data frame `symbols`, with the rows of `quotes.symbols`, has the form:

|  | symbol_sk | symbol |
|---|---|---|
| 0 | 1 | MSFT |
| 1 | 2 | TSLA |

The `for` loop runs the indented lines once for each row. In each round, the two values of the row go into `symbol_sk` and `symbol`:

```python
for symbol_sk, symbol in symbols.itertuples(index=False):
```

`itertuples` gives the rows of the data frame, one at a time. `index=False`: without the row number Two names for the two values

| Round | symbol_sk | symbol | What the round does |
|---|---|---|---|
| 1 | 1 | MSFT | Gets the prices of MSFT, and loads them into quotes.prices with symbol_fk 1 |
| 2 | 2 | TSLA | Gets the prices of TSLA, and loads them into quotes.prices with symbol_fk 2 |

Why a loop?

- The lines are the same for every symbol: only the symbol and its key change. The loop avoids a copy of the code for each symbol
- A new symbol needs no new code: insert it into `quotes.symbols`, and the next run also gets its prices

## 14. 2. Script to be scheduled III

When we fetch data from the API, we get the latest 100 prices. Inserting all 100 prices at every run would give many duplicated rows, so the script keeps only the prices whose time is not in the table yet:

```python
sql = f"select timestamp_utc from quotes.prices where symbol_fk = {symbol_sk}"
in_table = pd.read_sql(sql, engine)
df = df[~df["timestamp_utc"].isin(in_table["timestamp_utc"])]
```

The SQL, with the key of the round in place of `{symbol_sk}`, e.g. `where symbol_fk = 1`

The times of the symbol’s prices in the table. Empty at the first run

`isin` gives `True` for each time that is in the table `~` turns `True` into `False` and back, so `df` keeps the rows that are not in the table

| Run | Prices from the API | Already in the table | New prices loaded |
|---|---|---|---|
| The first run | 100 | 0 | 100 |
| The next run, with the same prices | 100 | 100 | 0 |
| The test on slide 16: the newest price deleted | 100 | 99 | 1 |

- So the script can run again and again: each price is loaded once

## 15. 2. Script to be scheduled IV

1. Create the file `python/app/api_to_db.py` with the code of slide 12
2. In the terminal, run it in the python container:
```bash
docker exec python python /app/api_to_db.py
```
`/app` in the container is the folder `python/app` The container’s Python runs the script, with the packages of the image
3. Run the same command again
Terminal
```
root@dvbi2026:~/dvbi# docker exec python python /app/api_to_db.py
2026-11-19 19:46:09: MSFT, new prices: 100
2026-11-19 19:46:10: TSLA, new prices: 100
root@dvbi2026:~/dvbi# docker exec python python /app/api_to_db.py
2026-11-19 19:46:10: MSFT, new prices: 0
2026-11-19 19:46:10: TSLA, new prices: 0
```
The first run: the 100 newest prices of each symbol, as the table was empty
The first run: the 100 newest prices of each symbol, as the table was empty
The second run: the API sent the same prices, so there was nothing new to load
The second run: the API sent the same prices, so there was nothing new to load
4. Or run it with `/app` as the working directory in the container: `-w` works like `cd` in the container
```bash
docker exec -w /app python python api_to_db.py
```
`-w /app`: the command runs in the folder `/app`, so the name of the script is enough Without `-w`, it runs in `/`, the working directory of the python container. So step 2 gives the full path `/app/api_to_db.py` The same goes for paths in the script: with `-w /app`, `data/new.csv` means `/app/data/new.csv`

Why no new image?

- You can run the code in the container, as the folder `python/app` is mounted into the container, and the container therefore sees it immediately
- In contrast, if the script were built into the image, the image would need to be rebuilt

No duplicated rows

- Unlike `etl.py`, the script can run again and again: it only adds new prices

## 16. 3. Test the script to be scheduled

- Before sending code to production, always test it

1. Create `16-integration/check_api_to_db.py` and run it (scroll in the code):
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
 conn.execute(text("""
 delete from quotes.prices
 where price_sk = (select price_sk
 from quotes.prices
 where symbol_fk = 1
 order by timestamp_utc desc
 limit 1)
 """))

newest = """
 select price_sk, timestamp_utc, close
 from quotes.prices
 where symbol_fk = 1
 order by timestamp_utc desc
 limit 5
"""
print(pd.read_sql(newest, engine))
```
The imports and the engine of `create_tables.py` (slide 8)
Deletes the newest Microsoft price, to see if the script writes it again
The key of the newest Microsoft price: a `(select ...)` in the `where`
The five most recent Microsoft prices
2. In the terminal, run `api_to_db.py` in the python container
3. Run the last line of `check_api_to_db.py` again

Console: after the delete

```
   price_sk       timestamp_utc     close
0         2 2026-11-19 00:30:00  513.0210
1         3 2026-11-19 00:15:00  512.0000
2         4 2026-11-19 00:00:00  511.0555
3         5 2026-11-18 23:45:00  511.0100
4         6 2026-11-18 23:30:00  511.9000
```

The newest price is now from 00:30: the price of 00:45, `price_sk` 1, is gone

Terminal: the output of `api_to_db.py`

```
2026-11-19 19:46:25: MSFT, new prices: 1
2026-11-19 19:46:25: TSLA, new prices: 0
```

The script found the deleted price in the API’s answer, and wrote it again

Console: the last line again

```
   price_sk       timestamp_utc     close
0       201 2026-11-19 00:45:00  513.9287
1         2 2026-11-19 00:30:00  513.0210
2         3 2026-11-19 00:15:00  512.0000
3         4 2026-11-19 00:00:00  511.0555
4         5 2026-11-18 23:45:00  511.0100
```

The price of 00:45 is back, with a new key Postgres numbers on after the 200 prices of the first run

## 17. 4. Setting the schedule I

1. Open `crontab.txt` in `/root/dvbi`. Pause the job of lecture 14: put `#` in front of its line (the job will not be paused before you install the crontab again)
2. Add these two lines at the end of the file. Press Enter after the last line`crontab` only installs a file whose last line ends with a line break
```bash
# Stock prices for the Dash app: every 15 minutes, in the python container
*/15 * * * * docker exec python python /app/api_to_db.py >> /root/dvbi/16-integration/api_to_db.log 2>&1
```
**1****2****3**
1. When the job runs: `*/15` in the minute field is every 15 minutes, at 0, 15, 30 and 45
2. What it runs: the command of slide 15. We tell `docker` to execute `/app/api_to_db.py` with `python` inside the python container
3. Where the output goes: the droplet appends it to `api_to_db.log` in `16-integration`. The log gets its full path, as cron starts in `/root`

## 18. 4. Setting the schedule II

1. Install the file: `crontab /root/dvbi/crontab.txt`, and list your active jobs: `crontab -l`
2. After around 15 minutes, look at the log: `cat 16-integration/api_to_db.log`

Terminal

```
root@dvbi2026:~/dvbi# crontab /root/dvbi/crontab.txt
root@dvbi2026:~/dvbi# crontab -l
# Our first cron job: runs increment_one.py every minute
# * * * * * cd /root/dvbi/14-scheduling && /root/.local/bin/uv run increment_one.py >> increment_one.log 2>&1
# Stock prices for the Dash app: every 15 minutes, in the python container
*/15 * * * * docker exec python python /app/api_to_db.py >> /root/dvbi/16-integration/api_to_db.log 2>&1
root@dvbi2026:~/dvbi# cat 16-integration/api_to_db.log
2026-11-19 20:00:01: MSFT, new prices: 0
2026-11-19 20:00:01: TSLA, new prices: 0
2026-11-19 20:15:01: MSFT, new prices: 0
2026-11-19 20:15:01: TSLA, new prices: 0
```

`crontab` prints nothing when it installs the file

Our first cron job, paused with `#`

The new job: cron runs it every 15 minutes

The run at 20:00: one line per symbol

The run at 20:00: one line per symbol

The run at 20:15, 15 minutes later

The run at 20:15, 15 minutes later

Why no new prices?

- On the free plan, the prices do not arrive in real time, but with a delay
- Their arrival also depends on when the exchanges in New York close
- So a run is successful whether its log line shows `new prices: 0` or some new prices

## 19. Data integration comments

- We have now automated the data integration task
- We will automatically get new price data written to our database
- More symbols could be added: a new row in `quotes.symbols` is enough for the script, but the app needs one more option in its selector (and each symbol costs 96 of the free plan’s 500 requests a day)
- To complete the pipeline, we will set up the dash container to visualize our stock data
  - It is not important how the Dash app itself is set up – you know Dash from Martin’s lectures
  - The way we build the new image and run the container is, however, instructive for this part of the course
- The Dash app will fetch the data from the Postgres server and expose the data on a web address

- Complete the steps from slides 12 to 18

## 20. 5. A new dash image

- The app reads the prices from the database, and it is built with cards and layouts: this requires us to install three more packages

1. In `dash/Dockerfile`, add the three packages (marked), one per line:
```dockerfile
# Start from the same image as the dash container in Docker I
FROM astral/uv:python3.14-trixie-slim

# Install the Python packages of the Dash app
RUN uv pip install --system \
 dash \
 dash-bootstrap-components \
 pandas \
 sqlalchemy \
 "psycopg[binary]"
```
One package per line: `\` at the end of a line continues the command on the next line
`dash` and `pandas`, already in the old image
The cards, rows and columns of Martin’s lectures, for the app on slide 21
`dash` and `pandas`, already in the old image

`sqlalchemy` and `psycopg` connect pandas to Postgres, as in the python image
`sqlalchemy` and `psycopg` connect pandas to Postgres, as in the python image
2. Build the image, with a new tag:
```bash
cd /root/dvbi/dash
docker image build --tag dash:1.1.0 .
```
With the tag `1.1.0`: the next version of the dash image

Why not uv export?

- The python container runs the scripts of our uv project, so its image gets all the packages of the project
- The dash container only runs the app, which needs only these five packages. plotly comes with Dash

## 21. 6. The Dash app

`dash/app.py`: replace the app with this file. The file is long: scroll in the code

```python
import os

import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, callback, dcc, html
from sqlalchemy import URL, create_engine

db_url = URL.create(
    "postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="postgres",
    port=5432,
    database="postgres",
)
engine = create_engine(db_url)

query = """
    select s.symbol, s.name, p.timestamp_utc, p.close
    from quotes.prices p
    join quotes.symbols s on p.symbol_fk = s.symbol_sk
    order by p.timestamp_utc
"""
WINDOWS = {"1d": 1, "7d": 7, "all": None}

# The same look for every chart, as in Martin's apps
def style_chart(fig):
    fig.update_layout(
        height=350,
        margin={"l": 40, "r": 10, "t": 10, "b": 30},
        plot_bgcolor="white",
        paper_bgcolor="white",
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#eee", zeroline=False)
    return fig

app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H4("Stock prices", className="my-2"),
            html.P("The close price every 15 minutes, from quotes.prices",
                   className="small text-muted mb-0"),
        ], md=6),
        dbc.Col([
            html.Label("Stock", className="small text-muted mb-0"),
            dcc.Dropdown(id="stock-dd",
                         options=[{"label": "Microsoft (MSFT)", "value": "MSFT"},
                                  {"label": "Tesla (TSLA)", "value": "TSLA"}],
                         value="MSFT", clearable=False),
        ], md=3),
        dbc.Col([
            html.Label("Time window", className="small text-muted mb-0"),
            dcc.Dropdown(id="window-dd",
                         options=[{"label": "Last day", "value": "1d"},
                                  {"label": "Last week", "value": "7d"},
                                  {"label": "All prices", "value": "all"}],
                         value="7d", clearable=False),
        ], md=3),
    ], className="align-items-end g-3"),
    html.Hr(className="my-2"),
    dbc.Card(dbc.CardBody([
        html.Div(id="stock-name", className="small text-muted"),
        html.H3(id="stock-price", className="mb-0"),
        html.Div(id="stock-time", className="small text-muted"),
        dcc.Graph(id="stock-graph", config={"displayModeBar": False}),
    ])),
    dcc.Interval(id="timer", interval=60 * 1000),
], fluid=True)

# The card of the chosen stock: its name, its newest price and the chart
@callback(
    Output("stock-name", "children"),
    Output("stock-price", "children"),
    Output("stock-time", "children"),
    Output("stock-graph", "figure"),
    Input("timer", "n_intervals"),
    Input("stock-dd", "value"),
    Input("window-dd", "value"),
)
def update_card(n, symbol, window):
    prices = pd.read_sql(query, engine)
    d = prices[prices["symbol"] == symbol]
    if d.empty:
        return symbol, "–", "No prices yet", style_chart(px.line())
    days = WINDOWS[window]
    if days is not None:
        cutoff = d["timestamp_utc"].max() - pd.Timedelta(days=days)
        d = d[d["timestamp_utc"] > cutoff]
    newest = d.iloc[-1]
    name = f"{newest['name']} ({symbol})"
    price = f"{newest['close']:,.2f} USD"
    time = newest["timestamp_utc"].strftime("Newest price: %Y-%m-%d %H:%M UTC")
    fig = px.line(d, x="timestamp_utc", y="close",
                  labels={"timestamp_utc": "Time (UTC)", "close": "Close (USD)"},
                  color_discrete_sequence=["#2a78d6"])
    return name, price, time, style_chart(fig)

app.run()
```

Take the code as given

- The Dash app is not the focus of this lecture: copy the file as it is

## 22. 7. Create the dash container again

1. In `compose.yaml`, change the dash service: the new image, and the login of the database (marked):
```yaml
 dash:
 image: dash:1.1.0
 container_name: dash
 ports:
 - "8050:8050"
 environment:
 HOST: 0.0.0.0
 env_file: ./postgres/.env
 volumes:
 - ./dash:/app
 - app_data:/app_data
 networks:
 - dvbi_network
 command: python /app/app.py
```
The image from slide 20
The same file as the postgres service uses `POSTGRES_USER` and `POSTGRES_PASSWORD` become environment variables, which `app.py` reads
2. Create the dash container again: `cd /root/dvbi`, then `docker compose up -d`Compose creates the dash container again, as its setup changed. python and postgres keep running
3. Remove the old image: `docker rmi dash:1.0.0`
4. In your browser, open your droplet’s IP address, port 8050 (right)

![The Dash app in the browser: the title Stock prices, the selectors Stock (Microsoft (MSFT)) and Time window (Last week), and the card of Microsoft Corporation (MSFT): 491.50 USD, newest price 2026-11-25 23:45 UTC, and a blue line chart of the close price on 24 and 25 November 2026, between about 478 and 501 dollars.](Data integration II_img/s22_2.png)

## 23. 8. Test the Dash app

1. In `check_api_to_db.py`, delete the ten newest Microsoft prices:
```python
with engine.begin() as conn:
 conn.execute(text("""
 delete from quotes.prices
 where price_sk in (select price_sk
 from quotes.prices
 where symbol_fk = 1
 order by timestamp_utc desc
 limit 10)
 """))
```
`in`: all the keys that the `(select ...)` returns: the ten newest Microsoft prices
2. Look at the app, with Microsoft in the selector, and refresh the page (or wait around a minute): the card shows an older newest price, and the chart ends earlier
3. In the terminal, run `api_to_db.py` in the python container, or wait for cron:
Terminal: the output of `api_to_db.py`
```
2026-11-26 11:23:43: MSFT, new prices: 10
2026-11-26 11:23:44: TSLA, new prices: 0
```
The ten deleted prices are in the table again, and in the chart after a refresh, or within a minute

![The Dash app after the delete, with Microsoft in the selector: the card shows 490.29 USD and the newest price 2026-11-25 21:15 UTC, and the chart ends there.](Data integration II_img/s23_3.png)

- Complete the steps from slides 20 to 23

## 24. Recap

Data integration *steps 1–4*

What we built

1

Prepare tables in Postgres

Positron runs `create_tables.py`

quotes.symbols

quotes.prices

2

Script to be scheduled

Extract, transform, keep the new prices, load

python/app/api_to_db.py

3

Test the script to be scheduled

Test

Delete a price: the next run writes it again

check_api_to_db.py

4

Setting the schedule

cron runs the script every 15 minutes

crontab.txt

api_to_db.log

Visualization *steps 5–8*

What we built

5

A new dash image

Dash, its cards and the database packages

dash:1.1.0

6

The Dash app

A stock selector, the newest price and a chart

dash/app.py

7

Create the dash container again

The new image and the login of the database

compose.yaml

8

Test the Dash app

Test

Delete ten prices: the chart ends earlier

check_api_to_db.py

Data flow

Alpha Vantage

API on rapidapi.com

prices as JSON,every 15 minutes

Your droplet

python

api_to_db.py

only new prices

postgres

quotes.prices

read every minute

dash

app.py

the chart,on port 8050

Browser

anyone on the internet
