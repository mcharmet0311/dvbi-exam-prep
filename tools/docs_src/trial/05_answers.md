# 5 · Answers (tested 15 Dec 2026)

## Q1

**1.1**

```
docker network create ex-net
docker volume create ex-vol
```

**1.2**

```
mkdir -p /root/ex/kino/site
echo "<h1>Kino Nord</h1><p>Now showing: Deep Orbit</p>" > /root/ex/kino/site/index.html
docker run -d --name ex-web --network ex-net -p 8083:80 -v /root/ex/kino/site:/usr/share/nginx/html:ro nginx:alpine
```

After the edit, a reload shows "Robo Rumble" at once: a bind mount is the droplet's own folder, so the container sees every change, without a restart or a rebuild. The `docker exec` write fails with `sh: can't create /usr/share/nginx/html/x.html: Read-only file system`, because `:ro` makes the mount read-only inside the container (the droplet can still write to it).

**1.3** The corrected Dockerfile:

```
FROM astral/uv:python3.14-trixie-slim
WORKDIR /app
COPY tickets_trial.py /app/
RUN uv pip install --system pandas
CMD ["python", "tickets_trial.py"]
```

| Error | What you see | Fix |
|---|---|---|
| `COPY ticket_log.py` names a file that doesn't exist | build fails: `"/ticket_log.py": not found` | copy `tickets_trial.py` |
| `uv pip install pandas` without a virtual environment | build fails: `No virtual environment found; … pass --system` | add `--system` |
| `CMD ["python tickets_trial.py"]`: one string in the exec form | container fails: `exec: "python tickets_trial.py": executable file not found in $PATH` | one list item per word: `["python", "tickets_trial.py"]` |

Build: `docker build -f dockerfile_trial -t ex-tickets:1.0.0 .` (in `/root/ex/kino`).

The expected error from `docker run --rm ex-tickets:1.0.0` without a volume: `OSError: Cannot save file into a non-existent directory: '/data'`. The script writes to `/data`, and that folder only exists when something is mounted there.

**1.4** `compose.yaml`:

```
services:
  tickets:
    image: ex-tickets:1.0.0
    container_name: ex-tickets
    environment:
      CINEMA: "Kino Nord Aalborg"
    volumes:
      - ex-vol:/data
    networks:
      - ex-net

volumes:
  ex-vol:
    external: true

networks:
  ex-net:
    external: true
```

`docker compose up` twice prints `Kino Nord Aalborg: 1 run(s) logged in /data/ticket_log.csv`, then `… 2 run(s) …`, and each time `ex-tickets exited with code 0`.

Reading the volume with a temporary container: `docker run --rm -v ex-vol:/data ex-tickets:1.0.0 cat /data/ticket_log.csv` gives

```
cinema,run_time
Kino Nord Aalborg,2026-12-15 11:23:00
Kino Nord Aalborg,2026-12-15 11:23:01
```

After `docker compose down` the container is removed, but the log stays: `ex-vol` is `external`, so Compose neither created it nor deletes it, and a named volume lives on its own until `docker volume rm`. A named volume is managed by Docker (you don't choose where it is on the droplet, and you read it through a container); a bind mount is a folder you choose on the droplet, which you can edit directly, as in 1.2.

## Q2

**2.1 a)** 1. Business process: ticket sales. 2. Grain: one line per sale and film (the tickets for one film in one sale). 3. Dimensions: date, cinema (name, city, format; SCD2), film (title, genre). 4. Facts: tickets and revenue (tickets × price; both additive), and the price per ticket (not additive).

**2.1 b) to 2.3 a)**: the whole script, tested in Postgres:

```
create schema ex_trial;
set search_path to ex_trial;

create table dim_date (
  date_key int primary key,
  full_date date not null,
  year int, month int, month_name text, day_name text, is_weekend boolean
);
insert into dim_date (date_key, full_date, year, month, month_name, day_name, is_weekend)
select to_char(d, 'YYYYMMDD')::int, d::date,
       extract(year from d), extract(month from d), trim(to_char(d, 'Month')),
       trim(to_char(d, 'Day')), extract(isodow from d) in (6, 7)
from generate_series('2027-01-01'::date, '2027-03-31'::date, interval '1 day') as d;

create table dim_cinema (
  cinema_key serial primary key,
  cinema_name text not null, city text not null, format text not null,
  effective_date date not null,
  ineffective_date date not null default '9999-12-31',
  current_indicator boolean not null default true
);
create table dim_film (
  film_key serial primary key, title text not null, genre text not null
);
create table fact_ticket_sale (
  sale_id int not null,
  date_key int not null references dim_date(date_key),
  cinema_key int not null references dim_cinema(cinema_key),
  film_key int not null references dim_film(film_key),
  tickets int not null,
  price_per_ticket numeric(8,2) not null,
  revenue numeric(10,2) not null,
  primary key (sale_id, film_key)
);

insert into dim_cinema (cinema_name, city, format, effective_date) values
  ('Kino Nord Aarhus', 'Aarhus', 'Standard', '2027-01-01'),
  ('Kino Nord Aalborg', 'Aalborg', 'Standard', '2027-01-01'),
  ('Kino Nord Odense', 'Odense', 'Premium', '2027-01-01');
insert into dim_film (title, genre) values
  ('Northern Lights', 'Drama'), ('Robo Rumble', 'Animation'), ('Deep Orbit', 'Sci-fi');

insert into fact_ticket_sale (sale_id, date_key, cinema_key, film_key, tickets, price_per_ticket, revenue)
select v.sale_id, dd.date_key, c.cinema_key, f.film_key, v.tickets, v.price, v.tickets * v.price
from (values
  (7001, date '2027-01-08', 'Kino Nord Aarhus',  'Northern Lights', 2, 110),
  (7002, date '2027-01-08', 'Kino Nord Aarhus',  'Robo Rumble',     3,  90),
  (7003, date '2027-01-09', 'Kino Nord Aalborg', 'Robo Rumble',     4,  90),
  (7004, date '2027-01-15', 'Kino Nord Odense',  'Northern Lights', 2, 140),
  (7005, date '2027-01-20', 'Kino Nord Aarhus',  'Deep Orbit',      1, 110)
) as v(sale_id, sale_date, cinema_name, title, tickets, price)
join dim_date dd on dd.full_date = v.sale_date
join dim_cinema c on c.cinema_name = v.cinema_name
  and v.sale_date >= c.effective_date and v.sale_date < c.ineffective_date
join dim_film f on f.title = v.title;
```

The primary key of the fact is `(sale_id, film_key)`: one sale can have several films. `dim_date` gets 90 rows.

**2.2**

```
update dim_cinema
set ineffective_date = '2027-02-01', current_indicator = false
where cinema_name = 'Kino Nord Aarhus' and current_indicator = true;

insert into dim_cinema (cinema_name, city, format, effective_date)
values ('Kino Nord Aarhus', 'Aarhus', 'Premium', '2027-02-01');
```

| cinema_key | cinema_name | format | effective_date | ineffective_date | current_indicator |
|---|---|---|---|---|---|
| 1 | Kino Nord Aarhus | Standard | 2027-01-01 | 2027-02-01 | f |
| 2 | Kino Nord Aalborg | Standard | 2027-01-01 | 9999-12-31 | t |
| 3 | Kino Nord Odense | Premium | 2027-01-01 | 9999-12-31 | t |
| 4 | Kino Nord Aarhus | Premium | 2027-02-01 | 9999-12-31 | t |

**2.3** The new sale: look up the key that was valid on the sale date (it becomes `cinema_key` 4):

```
insert into fact_ticket_sale (sale_id, date_key, cinema_key, film_key, tickets, price_per_ticket, revenue)
select 7006, dd.date_key, c.cinema_key, f.film_key, 2, 150, 2 * 150
from dim_date dd
join dim_cinema c on c.cinema_name = 'Kino Nord Aarhus'
  and dd.full_date >= c.effective_date and dd.full_date < c.ineffective_date
join dim_film f on f.title = 'Deep Orbit'
where dd.full_date = '2027-02-05';
```

a) As-was: join on the key in the fact.

```
select c.format, sum(f.tickets) as tickets, sum(f.revenue) as revenue
from fact_ticket_sale f
join dim_cinema c on c.cinema_key = f.cinema_key
group by c.format
order by c.format;
```

| format | tickets | revenue |
|---|---|---|
| Premium | 4 | 580.00 |
| Standard | 10 | 960.00 |

b) As-is: go from the fact's row to the cinema's current row.

```
select cur.format, sum(f.tickets) as tickets, sum(f.revenue) as revenue
from fact_ticket_sale f
join dim_cinema c on c.cinema_key = f.cinema_key
join dim_cinema cur on cur.cinema_name = c.cinema_name and cur.current_indicator
group by cur.format
order by cur.format;
```

| format | tickets | revenue |
|---|---|---|
| Premium | 10 | 1180.00 |
| Standard | 4 | 360.00 |

**2.4**

```
select d.is_weekend, d.day_name, sum(f.tickets) as tickets, sum(f.revenue) as revenue
from fact_ticket_sale f
join dim_date d on d.date_key = f.date_key
group by d.is_weekend, d.day_name
order by d.is_weekend, d.day_name;
```

| is_weekend | day_name | tickets | revenue |
|---|---|---|---|
| f | Friday | 9 | 1070.00 |
| f | Wednesday | 1 | 110.00 |
| t | Saturday | 4 | 360.00 |

**2.5** With type 1, the Aarhus row would simply be overwritten with Premium, and no history is kept. The as-was query would then give the as-is result (Premium 10 tickets / 1180, Standard 4 / 360): the January sales from Aarhus, sold as Standard, would wrongly count as Premium. Type 1 is the better choice when only the current state matters, for example "How much have our Premium cinemas, as they are today, sold in total?", or for correcting errors (a misspelt city).

## Q3

**3.1**

```
import os

import requests
from dotenv import load_dotenv

load_dotenv()
r = requests.post(
    "http://165.22.92.178:8080/lm",
    headers={"authorization": os.getenv("API_KEY")},
    json={"y": [420, 360, 450, 300, 480, 390],
          "x1": [90, 110, 85, 120, 80, 100],
          "x2": [7.0, 7.4, 6.6, 6.9, 7.8, 6.2]},
)
print(r.status_code, r.json())
```

Response: `200 {'(Intercept)': 749.075, 'x1': -4.1164, 'x2': 7.4857}`. Meaning of x1: for each extra DKK on the ticket price, about 4.1 fewer tickets are sold, when the rating stays the same.

**3.2** a) 500 (the course API answers a wrong or missing key with a server error, not with 401/403). b) 400, bad request: the parameter `n` is missing. c) 404, not found: the path doesn't exist. d) 404: `/fib` only exists for GET in this API.

**3.3**

```
cd /root/ex
git clone kino_seats.bundle kino_seats
cd kino_seats
git branch -a
git log --oneline --graph --all
git merge origin/feature/price
```

`git branch -a` shows `main` and `remotes/origin/feature/price`: after a clone, the other branches exist as remote branches, so you merge `origin/feature/price` (or first `git switch feature/price` to get a local copy). The merge says `CONFLICT (content): Merge conflict in seats.py`: both branches changed the same lines since their common commit, so Git can't choose. In the file:

```
<<<<<<< HEAD
# Ticket price in DKK (winter offer)
TICKET_PRICE = 85
=======
# Ticket price in DKK (from 1 January 2027)
TICKET_PRICE = 95
>>>>>>> origin/feature/price
```

The part above `=======` is `main` (HEAD); the part below is the branch. The README says 95 DKK, and the winter offer was cancelled. Keep only:

```
# Ticket price in DKK (from 1 January 2027)
TICKET_PRICE = 95
```

Then `git add seats.py` and `git commit -m "Merge feature/price: ticket price 95 DKK"`. `git log --oneline --graph`:

```
*   2e2bab4 Merge feature/price: ticket price 95 DKK
|\
| * 1c39711 Set the ticket price to 95 DKK
* | dd63fd4 Winter offer: ticket price 85 DKK
|/
* 9ea8efb Add README and seats script
```

(The hash of your merge commit will differ.)

**3.4**

```
uv init --bare
uv add requests pandas python-dotenv
echo 'API_KEY=DM_DV_123#!' > .env
printf ".env\n.venv/\n" > .gitignore
```

The TODOs in `seats.py`:

```
headers = {"authorization": os.getenv("API_KEY")}


def get_seats(week: int) -> int:
    """Seats sold in a week: the Fibonacci number for n = week + 10."""
    r = requests.get(f"{URL}/fib", headers=headers, params={"n": week + 10})
    r.raise_for_status()
    return int(r.text)


rows = []
for week in range(1, 7):
    seats = get_seats(week)
    rows.append({
        "week": week,
        "seats": seats,
        "fetch_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "revenue_dkk": seats * TICKET_PRICE,
    })

df = pd.DataFrame(rows)
df.to_csv("seats_test.csv", index=False)
print(df)
```

`uv run seats.py` gives:

```
week,seats,fetch_time,revenue_dkk
1,89,2026-12-15 11:25:12,8455
2,144,2026-12-15 11:25:13,13680
3,233,2026-12-15 11:25:13,22135
4,377,2026-12-15 11:25:13,35815
5,610,2026-12-15 11:25:13,57950
6,987,2026-12-15 11:25:13,93765
```

If your revenue is 89 × 85 = 7565, the conflict was resolved the wrong way. Commit with `git add seats.py .gitignore pyproject.toml uv.lock` and `git commit -m "Fill in the TODOs"`: `git status` no longer lists `.env`, because `.gitignore` hides it. Name the files rather than using `git add .`, so a forgotten `.env` can't slip in.

## Q4

**Numbers to check** (all cities, rounded as in the app):

| Selection | Tickets | Revenue (DKK) | Occupancy |
|---|---|---|---|
| Whole year | 605,228 | 63,652,430 | 27.6 % |
| Last 90 days | 166,242 | 17,481,295 | 30.8 % |
| Last 30 days (2 to 31 Dec) | 59,732 | 6,278,255 | 33.2 % |
| Last 7 days | 14,448 | 1,520,580 | 34.4 % |
| Aarhus only, last 90 days | 73,029 | 8,011,630 | 33.8 % |

A1: 1,460 rows are `Unknown` (cinema K5 is missing from `cinemas.csv`). An inner merge would keep only 5,840 of the 7,300 rows, and the whole year would be 519,960 tickets: if you get that number, you used `how="inner"`. Kino Nord Aarhus C, whole year, per genre: Sci-fi 48,287 · Animation 40,087 · Comedy 36,309 · Drama 32,519.

**The key parts** (the rest is the template from the Dash cheatsheet, ch. 7):

```
df = tickets.merge(cinemas, on="cinema_id", how="left")
df[["cinema", "city", "format"]] = df[["cinema", "city", "format"]].fillna("Unknown")
print((df["city"] == "Unknown").sum())
MAX_DATE = df["date"].max()
WINDOWS = {"Last 7 days": 7, "Last 30 days": 30, "Last 90 days": 90, "Whole year": None}


def occupancy(data: pd.DataFrame) -> float:
    """Sold seats as a percentage of all seats offered."""
    if data.empty:
        return 0.0
    return data["tickets"].sum() / data["capacity"].sum() * 100


@app.callback(Output("filtered", "data"), Input("city", "value"), Input("window", "value"))
def filter_data(cities, window):
    d = df[df["city"].isin(cities or [])]
    days = WINDOWS[window]
    if days is not None:
        d = d[d["date"] > MAX_DATE - pd.Timedelta(days=days)]
    return d.to_json(date_format="iso", orient="split")


@app.callback(Output("cinema", "options"), Output("cinema", "value"), Input("city", "value"))
def cinema_options(cities):
    opts = sorted(df.loc[df["city"].isin(cities or []), "cinema"].unique())
    return opts, (opts[0] if opts else None)
```

- `>` (not `>=`) makes "last 7 days" exactly 7 dates: 25 to 31 December.
- Section 1: `d.groupby([pd.Grouper(key="date", freq="W"), "city"], as_index=False)["tickets"].sum()`, then `px.line(..., color="city")`. With all cities ticked there are 4 lines (Aalborg, Aarhus, Odense, Unknown).
- Section 2: filter on the chosen cinema, `groupby("genre", as_index=False)["tickets"].sum().sort_values("tickets", ascending=False)`, then `px.bar`. In a vertical bar chart, the sorted order of the data frame is kept.
- A7: in every callback that reads the Store, `if d.empty:` return "-" for the KPIs and an empty figure with a title for the charts. `cities or []` also handles `None`.

**Part B**

- **B1** The dropdown's `value` would stay "Kino Nord Aarhus C" although that cinema is no longer among the options, and the bar chart would filter the data on a cinema that isn't there, so it shows nothing (or "No cinema selected"). Setting `value` too (for example to the first available option, or `None` when the list is empty) keeps the dropdown and the chart consistent with the checklist.
- **B2** Changing the time window would do nothing at first: a State is only read when an Input fires. The new window would only take effect the next time the city checklist changes, so the KPIs and charts would show an older window than the dropdown says.
- **B3** It prints `Drama` (5 + 4 = 9 beats 7), then `Sci-fi` (only the rows 5 and 7 remain: Drama 5, Sci-fi 7). The third raises `ValueError: attempt to get argmax of an empty sequence`: no row has more than 10 tickets, so the grouped series is empty and `idxmax` has nothing to pick. The fix is a guard: `if data.empty: return "-"`.
- **B4** The column is called `genre` (lower case) but the code asks for `Genre`, and pandas column names are case sensitive. Fix: `groupby("genre")`, matching the name in the CSV (check with `print(df.columns)`). Meanwhile the callback stops at the error, so the graph isn't updated: it keeps the figure it had before (an empty chart if it never succeeded), while the other callbacks work on.
