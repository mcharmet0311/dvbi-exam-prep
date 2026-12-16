# 6 · Exam templates

## Template: "Describe the four steps" (fill in the brackets)

1. **Business process:** [the activity, e.g. selling products at the counters of the shops]. It is the event we measure, not a department.
2. **Grain:** one row per [lowest level, e.g. one product on one receipt]. This is the atomic level in the data, so all other questions (per day, per shop, per category) can be answered by summing.
3. **Dimensions:** [date, product (with category), shop (with city, SCD type 2), …]. Each is single-valued at the grain. [Receipt number] stays in the fact table as a degenerate dimension.
4. **Facts:** [quantity, unit price, sales amount = quantity × unit price]. Quantity and sales amount are additive; unit price is nonadditive.

Write the grain as one sentence. Then check each dimension ("one value per row?") and each fact ("true at this grain?").

## Template: the full Q2 script (copy, rename, adapt)

One script that does the whole practical part: a star schema with an SCD2 dimension, the receipt lines, the move, a new sale, and the "as was" / "as is" queries. Tested in PostgreSQL. To adapt it, replace `leaf` with the schema name from the exam, and replace the shop, product and receipt rows with the rows from the exam's table. Keep the structure.

The example case: the tea shop chain LeafLine has 3 shops. Shop East moves from Viby to Hasselager on 2027-02-01.

| Receipt | Date | Shop | City | Product | Category | Qty | Unit price |
|---|---|---|---|---|---|---|---|
| 2001 | 2026-12-15 | Shop East | Viby | Green tea | Tea | 2 | 40.00 |
| 2001 | 2026-12-15 | Shop East | Viby | Teapot | Accessories | 1 | 120.00 |
| 2002 | 2026-12-15 | Shop West | Brabrand | Earl Grey | Tea | 3 | 35.00 |
| 2003 | 2027-01-10 | Shop Centre | Aarhus C | Green tea | Tea | 1 | 40.00 |
| 2004 | 2027-01-20 | Shop East | Viby | Earl Grey | Tea | 2 | 35.00 |

**Part 1: the star schema and the receipt lines** (sub-assignment "create a star schema … insert the rows")

```
drop schema if exists leaf cascade;   -- lets you re-run the whole script from scratch
create schema leaf;

-- Dimensions first (the fact table's FKs need them)
create table leaf.dim_date (
    date_key  int primary key,            -- YYYYMMDD, e.g. 20261215
    full_date date not null unique,
    weekday   text not null,
    month     int  not null,
    year      int  not null
);

create table leaf.dim_product (
    product_key  serial primary key,
    product_name text not null,
    category     text not null
);

create table leaf.dim_shop (                    -- SCD type 2
    shop_key          serial primary key,       -- surrogate key: one value per version
    shop_durable_key  int not null,             -- the same in every version of a shop
    shop_name         text not null,
    city              text not null,
    effective_date    date not null,
    ineffective_date  date not null default '9999-12-31',
    current_indicator boolean not null default true
);

create table leaf.fact_sales (
    receipt_number int not null,                -- degenerate dimension
    date_key       int not null references leaf.dim_date(date_key),
    shop_key       int not null references leaf.dim_shop(shop_key),
    product_key    int not null references leaf.dim_product(product_key),
    quantity       int not null,
    unit_price     numeric(10,2) not null,
    sales_amount   numeric(10,2) not null,      -- quantity * unit_price
    primary key (receipt_number, product_key)   -- the grain: one product on one receipt
);

-- Dimension rows
insert into leaf.dim_date
select to_char(d, 'YYYYMMDD')::int, d, to_char(d, 'FMDay'),
       extract(month from d), extract(year from d)
from generate_series('2026-12-01'::date, '2027-03-31'::date, interval '1 day') as d;

insert into leaf.dim_product (product_name, category)
values ('Green tea', 'Tea'),
       ('Earl Grey', 'Tea'),
       ('Teapot', 'Accessories');

insert into leaf.dim_shop (shop_durable_key, shop_name, city, effective_date)
values (1, 'Shop East',   'Viby',     '2026-01-01'),   -- before the first sale
       (2, 'Shop West',   'Brabrand', '2026-01-01'),
       (3, 'Shop Centre', 'Aarhus C', '2026-01-01');

-- Fact rows: type the receipt lines as in the exam table; SQL looks up the keys.
-- The shop version is picked by the sale date, so this also works after a move.
insert into leaf.fact_sales (receipt_number, date_key, shop_key, product_key,
                             quantity, unit_price, sales_amount)
select v.receipt, v.date_key, s.shop_key, p.product_key,
       v.qty, v.price, v.qty * v.price
from (values
    (2001, 20261215, 'Shop East',   'Green tea', 2,  40.00),
    (2001, 20261215, 'Shop East',   'Teapot',    1, 120.00),
    (2002, 20261215, 'Shop West',   'Earl Grey', 3,  35.00),
    (2003, 20270110, 'Shop Centre', 'Green tea', 1,  40.00),
    (2004, 20270120, 'Shop East',   'Earl Grey', 2,  35.00)
) as v(receipt, date_key, shop_name, product_name, qty, price)
join leaf.dim_date d    on d.date_key = v.date_key
join leaf.dim_product p on p.product_name = v.product_name
join leaf.dim_shop s    on s.shop_name = v.shop_name
                       and d.full_date >= s.effective_date
                       and d.full_date <  s.ineffective_date;

select * from leaf.fact_sales order by receipt_number;   -- screenshot: 5 rows
```

**Part 2: record the move** (SCD type 2 = close the old row + insert the new version)

```
update leaf.dim_shop
set ineffective_date = '2027-02-01', current_indicator = false
where shop_durable_key = 1 and current_indicator;

insert into leaf.dim_shop (shop_durable_key, shop_name, city, effective_date)
values (1, 'Shop East', 'Hasselager', '2027-02-01');

select * from leaf.dim_shop order by shop_key;   -- screenshot: 4 rows
```

**Part 3: a new sale, then revenue per city "as was"**

```
insert into leaf.fact_sales (receipt_number, date_key, shop_key, product_key,
                             quantity, unit_price, sales_amount)
select v.receipt, v.date_key, s.shop_key, p.product_key,
       v.qty, v.price, v.qty * v.price
from (values
    (2005, 20270203, 'Shop East', 'Green tea', 2, 40.00)
) as v(receipt, date_key, shop_name, product_name, qty, price)
join leaf.dim_date d    on d.date_key = v.date_key
join leaf.dim_product p on p.product_name = v.product_name
join leaf.dim_shop s    on s.shop_name = v.shop_name
                       and d.full_date >= s.effective_date
                       and d.full_date <  s.ineffective_date;

-- "As was": each sale counts for the shop's city on the day of the sale.
-- The fact row already points to that day's version: a plain join is enough.
select s.city, sum(f.sales_amount) as revenue
from leaf.fact_sales f
join leaf.dim_shop s on f.shop_key = s.shop_key
group by s.city
order by s.city;
```

Result: Aarhus C 40.00 · Brabrand 105.00 · Hasselager 80.00 · Viby 270.00 (total 495.00). Receipt 2005 went to the new version (Hasselager); the older Shop East sales stay in Viby.

**Optional: "as is"** (all sales under the shop's current city): Aarhus C 40.00 · Brabrand 105.00 · Hasselager 350.00. This is also what SCD type 1 would give.

```
select cur.city, sum(f.sales_amount) as revenue
from leaf.fact_sales f
join leaf.dim_shop v   on f.shop_key = v.shop_key
join leaf.dim_shop cur on cur.shop_durable_key = v.shop_durable_key
                      and cur.current_indicator
group by cur.city
order by cur.city;
```

**When you adapt it:**

- The date range in `generate_series` must cover every sale date in the exam, including the new sale after the move. Otherwise the insert silently skips that row. Count the fact rows afterwards.
- The first `effective_date` of each shop must be on or before its first sale. Any early date works, e.g. `2020-01-01`.
- Fact PK: the grain decides it. "One product on one receipt" → (receipt_number, product_key). If the same product can appear twice on one receipt, add a `line_number` column to the PK.
- Product names in the `values` list must match `dim_product` exactly (spaces and capital letters too), or the row is skipped.
- More attributes in the exam (e.g. a product size, the shop's region)? Add them as columns in the dimension and in its insert.
- In DBeaver, run the whole script with *Execute SQL Script* (Alt+X; on the Mac ⌥X). Ctrl+Enter only runs the statement under the cursor.

## Variation: a "not happened yet" date (-1) and a status with case when

Lecture 18 (ex. 11–12) practises this for a 2.3-style task. The fact's FK must not be NULL (an inner join would drop the row), so the date dimension gets a special row:

```
insert into leaf.dim_date (date_key, full_date, weekday, month, year)
values (-1, '9999-12-31', 'Not yet', 12, 9999);   -- full_date is unique and not null: use a placeholder

select f.order_id, p.full_date as paid_on,
       case when f.paid_date_key = -1 then 'Not paid yet' else 'Paid' end as status
from leaf.fact_order f
join leaf.dim_date p on p.date_key = f.paid_date_key;   -- the -1 rows stay
```

Tested 16 Dec: order 1 → 2027-01-10 Paid, order 2 → 9999-12-31 Not paid yet.

## Template: "Why does SCD1 give a different result?"

> With SCD type 1 the move would overwrite the city in the shop's single row. All facts of the shop point to that row, so all its sales, also those from before the move, would be reported under the new city, and the old city would disappear from the result. With SCD type 2 the move creates a new row with a new surrogate key: sales before the move keep the old key (old city) and sales after it get the new key (new city), so each sale counts for the city valid on the day of the sale.

Add the actual numbers from your query. In the example: "with type 1, Viby (270) would disappear and Hasselager would show 350 instead of 80; the total stays 495."

## Screenshots in DBeaver (exam hand-in)

- **Rows of a table**: double-click the table → Data tab (or run `select * from leaf.fact_sales;`). Show the column headers.
- **ER diagram**: right-click the schema → View Diagram (or select the tables → right-click → View Diagram). Check that the FK lines go from the fact table to every dimension.
- **Query result**: run the query, screenshot the SQL and the result grid together.
- After changes, refresh the schema in the Database Navigator (F5), or the diagram/data may be old.

## Checklist before handing in Q2

- [ ] Every dimension has a single-column PK; the fact table has a PK and one FK per dimension.
- [ ] No NULL FKs; unknown/not-yet rows if needed.
- [ ] The SCD2 dimension has durable key, effective/ineffective date, current indicator.
- [ ] Old row closed (ineffective date + current = false) **and** new row inserted.
- [ ] Revenue = quantity × unit price, summed (check a total by hand).
- [ ] Screenshots: fact rows, ER diagram, dimension rows after the change, query result.
