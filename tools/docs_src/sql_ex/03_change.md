# 3 · Views, update and delete

## Exercise 8 · A view (core, 10 min)

- a) Create the view `ex_sql.vw_customer_revenue` with the query from 6a (name, number of orders, revenue). Select from it.
- b) Emil places his first order: order 107 on 2026-12-05 in the shop, 1 Azul at 250. Insert it (2 statements). Select from the view again: what changed, and why didn't you have to change the view?

## Exercise 9 · Update (core, 10 min)

- a) DiceDen raises all **accessory** prices by 10 %. Update `product`. Did the amounts of the old orders change? Why not?
- b) David tells you he lives in Vejle. Update his row (use the primary key).
- c) The shop wants a region per customer. Run:

```
alter table ex_sql.customer add column region varchar(50);

create table ex_sql.city_region (
    city   varchar(100) primary key,
    region varchar(50) not null
);
insert into ex_sql.city_region
values ('Aarhus', 'Midtjylland'), ('Odense', 'Syddanmark'),
       ('Aalborg', 'Nordjylland'), ('Vejle', 'Syddanmark');
```

Then fill `customer.region` from `city_region` with **one** `update … from …` statement.

## Exercise 10 · Delete (core, 5 min)

Bo (customer 2) asks to be deleted (GDPR).

- a) Try `delete from ex_sql.customer where customer_id = 2;` first. Read the error.
- b) Delete Bo in the right order: his order lines, his orders, then Bo. Use subqueries, not typed order numbers.
- c) What does the view from exercise 8 show now?
