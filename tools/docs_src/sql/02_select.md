# 3 · Select: filter, sort, group, case when

## The full pattern

```
select   customer_id, sum(amount) as total          -- columns + aggregates
from     public.payment
where    amount > 1                                 -- rows, before grouping
group by customer_id
having   sum(amount) > 90                           -- groups, after grouping
order by total desc                                 -- alias allowed here
limit    3;
```

## Filter rows (`where`)

| Want | Write |
|---|---|
| Equal / not equal | `city = 'Aarhus'` · `city <> 'Aarhus'` (or `!=`) |
| Compare | `>`, `<`, `>=`, `<=` |
| Both / either / not | `(a > 1) and (b = 'x')` · `or` · `not` (use brackets when mixing `and` + `or`) |
| Range, ends included | `price between 100 and 200` · `not between` |
| Date range | `order_date between '2026-10-01' and '2026-10-31'` |
| One of a list | `city in ('Aarhus', 'Odense')` · `not in (…)` |
| Missing value | `city is null` · `is not null` |
| Text pattern | `like` (below) |

## `like` patterns

| Pattern | Matches |
|---|---|
| `like 'Ca%'` | Starts with *Ca* (`%` = any number of characters, also none) |
| `like '%game'` | Ends with *game* |
| `like '%Henry%'` | Contains *Henry* anywhere |
| `like '_a%'` | *a* as the 2nd character (`_` = exactly one character) |
| `like '%p_'` | *p* as the second-to-last character |
| `like '%\%%'` | Contains a real `%` (`\` = escape: the next character is literal) |
| `like '%\\%'` | Contains a real backslash |
| `ilike 'aarhus%'` | Like `like`, but ignores upper/lower case (PostgreSQL) |

`like` is case-sensitive: `'catan'` doesn't match `'Catan'`.

## Shape the result

```
select distinct city from customer;                 -- each value once
select distinct first_name, last_name from …;       -- each combination once
select * from rental order by rental_date;          -- ascending (default)
select * from rental order by rental_date desc;     -- newest first
select … order by last_name, first_name;            -- 2nd column breaks ties
select * from customer limit 10;                    -- first 10 rows
select first_name as fi, last_name la from …;       -- aliases ("as" optional)
select department_name as "Name of department" …;   -- spaces/capitals: double quotes
```

NULLs sort **last** ascending and first with `desc`.

## Aggregates

| Function | Gives | NULLs |
|---|---|---|
| `count(*)` | Number of rows | Counted |
| `count(col)` | Rows where col is not NULL | Skipped |
| `count(distinct col)` | Number of different values | Skipped |
| `sum(col)`, `avg(col)` | Total, mean | Skipped |
| `min(col)`, `max(col)` | Smallest, largest (also dates and text) | Skipped |
| `round(x, 2)` | Round to 2 decimals | `round(avg(price), 2)`; on a double: `round(x::numeric, 2)` |

Without `group by`, an aggregate gives one row for the whole table: `select avg(amount) from payment;`

## Group by and having

```
select first_name, count(height) as n
from public.example_table
group by first_name
having count(height) > 1;                -- not "having n > 1"

select c.category, sum(l.quantity * l.unit_price) as revenue
from …
group by c.category
order by revenue desc;
```

Group by every non-aggregated column in `select` (e.g. `group by customer_id, first_name`).

## `case when`: a new column from conditions

```
-- searched form: any conditions, first true one wins
select first_name, height,
    case
        when height > 175 then 'Higher'
        when height = 175 then 'Average'
        when height < 175 then 'Lower'
        else 'No data'                    -- NULL heights land here
    end as in_relation_to_average
from public.example_table;

-- simple form: compare one column with values
select case gender when '0' then 'Male' when '1' then 'Female' end as gender_new
from public.example_table;

-- count per condition (a pivot)
select sum(case when channel = 'web' then 1 else 0 end) as web_orders,
       count(*) as all_orders
from orders;
```

Without `else`, a row that matches nothing gets NULL.

## Calculations and subqueries

```
select height / 100 as height_m,                    -- math per row
       weight / power(height / 100, 2) as bmi
from public.example_table;

select sum(amount * 0.8) as after_vat from payment;  -- math inside an aggregate

-- a query in "from" (must have an alias), e.g. to reuse a computed column
select p.*, case when p.bmi > 25 then 'Above 25' else 'Not above' end as bmi_class
from (select first_name, weight / power(height / 100, 2) as bmi
      from public.example_table) as p;

-- count distinct values the long way
select count(a.postal_code)
from (select distinct postal_code from address) as a;

-- a single value from a query (in where or set)
select * from film where length > (select avg(length) from film);
```

Useful extras (PostgreSQL, not in the slides): `coalesce(city, 'Unknown')` replaces NULL; `nullif(x, 0)` avoids division by zero; `extract(month from order_date)`, `to_char(order_date, 'YYYY-MM')`, `date_trunc('month', ts)`; `current_date`, `now()`; `'a' || 'b'` joins text.
