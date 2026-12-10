# 5 · Extra

## Exercise 14 · A price history trigger: SCD type 7 (extra, 20 min)

DiceDen wants to know every price a product has had. `product` stays the type 1 table (current price). Build a type 2 history table that a trigger fills.

- a) Create `ex_sql.product_hist`: a serial surrogate key `product_hist_sk`, `product_durable_key` (FK to `product`), `product_name`, `price`, `effective_date` and `ineffective_date` (dates), `current_indicator` (boolean).
- b) Fill it with one current row per product: today as the effective date, `9999-12-31` as the ineffective date (one `insert … select` from `product`).
- c) Write the trigger function `ex_sql.log_price_changes()` and the trigger: on every update of `product` where the **price** changes, close the current history row and insert a new one. Use `current_date`.
- d) Test: Dixit gets a new price of 220. Show the history of Dixit. Then update Dixit's **category** to *Party game*: does the history get a new row?
- e) Why is it `before update … for each row`, and what would happen without `return new`?

## Exercise 15 · An index (extra, 10 min)

- a) Make a big table and time a query:

```
create table ex_sql.big_orders as
select g as order_id, (g % 5000) + 1 as customer_id,
       date '2026-01-01' + (g % 365) as order_date
from generate_series(1, 200000) as g;

explain analyze select * from ex_sql.big_orders where customer_id = 42;
```

- b) Create an index on `customer_id` and run the `explain analyze` again. What changed in the plan, and in the execution time?
- c) Name two costs of an index. Why not index every column?
- d) Drop `big_orders` again (it is the only big table; the cleanup would also do it).

## Exercise 16 · Challenge (extra, 10 min)

- a) The best-selling product (by quantity) in each category. Hint: a subquery that finds the max per category, joined back.
- b) The revenue per month (`to_char(order_date, 'YYYY-MM')`) with the number of orders, oldest month first.
