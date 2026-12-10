# 5 · Slowly changing dimensions (SCD)

Operational systems only keep the current value. BI wants both **"as is"** (everything with today's values) and **"as was"** (each fact with the values valid when it happened). Choose per dimension **and per attribute**, based on the business need.

## SCD types 0–7

| Type | What happens on a change | History? | Fact table points to | Example |
|---|---|---|---|---|
| 0 | Keep the original value, never change | Original only | Dimension PK | Original credit score, date of birth |
| 1 | **Overwrite** the old value | No ("as is" only) | Dimension PK (durable) | Correct a misspelled name; a wrong introduction date |
| 2 | **Add a new row** (new surrogate key), close the old row (effective/ineffective date, current indicator) | Full ("as was" + "as is" via durable key) | Surrogate key of the **version** valid at the time of the fact | Customer moves city; product moves department |
| 3 | **Add a column**: current value + original/previous value | Only original/previous + current | Dimension PK (durable) | Old and new sales territory side by side |
| 4 | **Mini-dimension** for rapidly changing attributes (often value bands) | Yes, through the fact | Dimension PK **and** mini-dimension PK | Customer profile: loyalty level, credit score band, income band |
| 5 | Type 4 + **type 1 outrigger**: the dimension also holds the FK to the *current* mini-dimension row (overwritten) | Yes | Both keys (as type 4) | Ida's current profile is always reachable from her customer row |
| 6 | Types 1 + 2 + 3 combined (not covered in depth) | Yes | Version key | |
| 7 | A **type 2 history table** *and* a **type 1 current table**; the fact holds both keys | Yes, easy both ways | Version key → history; durable key → current | Vendor taken over by another group |

Hybrid in one dimension: Department name type 2 (old sales stay in the old department), introduction date type 1 (a correction).

## SCD type 2 columns (course naming)

| Column | Role |
|---|---|
| `store_key` (PK, serial) | Surrogate key: a new value for every version |
| `store_durable_key` | Same value in every version of one store (not unique, so not a FK target) |
| natural key / SOR | Optional: key from the source system |
| `effective_date` | When this version became valid |
| `ineffective_date` | When it stopped being valid; `9999-12-31` for the current row |
| `current_indicator` | true/1 for the current row, false/0 for old rows |

Rule used in the lectures: the old row's `ineffective_date` = the new row's `effective_date` (the change date). A date `d` belongs to a version when `effective_date <= d < ineffective_date`.

## SCD type 2 in SQL (PostgreSQL)

Example: the tea shop chain *LeafLine*. Shop East moves from Viby to Hasselager on 2027-02-01.

```
create schema if not exists leaf;

create table leaf.dim_shop (                    -- SCD type 2
    shop_key          serial primary key,       -- one value per version
    shop_durable_key  int not null,             -- same for all versions of a shop
    shop_name         text not null,
    city              text not null,
    effective_date    date not null,
    ineffective_date  date not null default '9999-12-31',
    current_indicator boolean not null default true
);

insert into leaf.dim_shop (shop_durable_key, shop_name, city, effective_date)
values (1, 'Shop East',   'Viby',     '2026-01-01'),
       (2, 'Shop West',   'Brabrand', '2026-01-01'),
       (3, 'Shop Centre', 'Aarhus C', '2026-01-01');
```

The complete script, with all tables, inserts and queries in order, is in chapter 6.

Record the move (2 statements: close the old row, insert the new version):

```
update leaf.dim_shop
set ineffective_date = '2027-02-01', current_indicator = false
where shop_durable_key = 1 and current_indicator;

insert into leaf.dim_shop (shop_durable_key, shop_name, city, effective_date)
values (1, 'Shop East', 'Hasselager', '2027-02-01');
```

A new sale after the move points to the **current** version:

```
insert into leaf.fact_sales (receipt_number, date_key, shop_key, product_key, quantity, unit_price, sales_amount)
select 2005, 20270203, s.shop_key, 1, 2, 40.00, 80.00
from leaf.dim_shop s
where s.shop_durable_key = 1 and s.current_indicator;
```

A sale loaded later for an older date points to the version valid on **its** date:

```
select shop_key from leaf.dim_shop
where shop_durable_key = 1
  and '2026-12-15' >= effective_date and '2026-12-15' < ineffective_date;
```

## "As was" and "as is" queries

**As was** (each sale counts for the city the shop was in on the day of the sale). The fact already points to the right version, so a plain join is enough:

```
select s.city, sum(f.sales_amount) as revenue
from leaf.fact_sales f
join leaf.dim_shop s on f.shop_key = s.shop_key
group by s.city
order by s.city;
```

The same through the dates: pick the version whose period contains the sale date. Gives the same result, and also works if the fact rows were linked to the wrong version (or if the fact table only stores the durable key: then join `s.shop_durable_key = f.shop_durable_key` and leave out `v`):

```
select s.city, sum(f.sales_amount) as revenue
from leaf.fact_sales f
join leaf.dim_date d on f.date_key = d.date_key
join leaf.dim_shop v on f.shop_key = v.shop_key
join leaf.dim_shop s on s.shop_durable_key = v.shop_durable_key
                    and d.full_date >= s.effective_date
                    and d.full_date <  s.ineffective_date
group by s.city;
```

**As is** (all sales with the shop's current city): go from the version to the current row through the durable key:

```
select cur.city, sum(f.sales_amount) as revenue
from leaf.fact_sales f
join leaf.dim_shop v   on f.shop_key = v.shop_key
join leaf.dim_shop cur on cur.shop_durable_key = v.shop_durable_key
                      and cur.current_indicator
group by cur.city;
```

## SCD type 1 vs type 2 (why the results differ)

- Type 1 **overwrites** the city in the one row of the shop. Every fact still points to that row, so **all** sales of the shop, also the ones before the move, now count for the new city. The old city disappears from the result: history is lost ("as is").
- Type 2 adds a **new row with a new key**. Old sales keep pointing to the old version (old city), new sales to the new version (new city): the result splits the revenue correctly between the cities ("as was").

## Type 7 with SQL in the lectures

Lecture 13 (SQL IV) keeps a type 1 table (`department`) and a type 2 history table (`department_hist`) and lets a **trigger** run on every update: it closes the old history row (`ineffective_date = now()`, `current_indicator = '0'`) and inserts the new one. Details in the SQL cheatsheet.
