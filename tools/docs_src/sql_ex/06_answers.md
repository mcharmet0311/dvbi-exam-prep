# 6 · Answers

All SQL below was run in this order on PostgreSQL, and the results shown are the real output. Other correct queries are possible: compare results, not wording.

## Exercise 1

```
create table ex_sql.orders (
    order_id    integer,
    customer_id integer not null,
    order_date  date not null default current_date,
    channel     varchar(10) not null,
    constraint pk_orders primary key (order_id),
    constraint fk_orders_customer foreign key (customer_id)
        references ex_sql.customer (customer_id),
    constraint chk_channel check (channel in ('shop', 'web'))
);

create table ex_sql.order_line (
    order_id   integer,
    product_id integer,
    quantity   integer not null,
    unit_price numeric(8,2) not null,
    constraint pk_order_line primary key (order_id, product_id),
    constraint fk_line_order   foreign key (order_id)
        references ex_sql.orders (order_id),
    constraint fk_line_product foreign key (product_id)
        references ex_sql.product (product_id),
    constraint chk_quantity   check (quantity > 0),
    constraint chk_unit_price check (unit_price >= 0)
);
```

- d) `order_line → orders` and `order_line → product` are **identifying**: the FK is part of the child's PK. `orders → customer` is **non-identifying mandatory**: not in the PK, but `not null`. (Optional would be a FK that allows NULL.) In DBeaver the non-identifying line is dashed.
- e) `unit_price` is the price **at the time of the sale**. Order 105 got 4 dice sets at 45 instead of 50 (a discount), and when product prices change later (exercise 9), the old orders must keep their amounts.

## Exercise 2

| | Works? | Stopped by |
|---|---|---|
| a | No | `ak_product_name` (unique): Catan exists |
| b | No | `positive_price` (check) |
| c | No | `fk_orders_customer`: customer 9 doesn't exist |
| d | No | `chk_channel`: 'phone' isn't allowed |
| e | No | `pk_order_line`: (101, 1) exists already |
| f | No | `fk_orders_customer`: Bo still has order 102 |
| g | **Yes** | The missing `order_date` gets its default, today's date |
| h | No | Not-null on `signup_date` (left out, and it has no default) |

```
select * from ex_sql.orders where order_id = 107;      -- i: today's date
delete from ex_sql.orders where order_id = 107;

insert into ex_sql.product (product_name, category, price)
values ('Chess', 'Board game', 150);
select product_id, product_name from ex_sql.product where product_name = 'Chess'; -- j
delete from ex_sql.product where product_name = 'Chess';
```

- j) Chess gets **8**. A serial takes its next number *before* the row is checked, so the failed inserts a and b used 6 and 7. Gaps in a serial are normal and harmless.

## Exercise 3

```
-- a
select * from ex_sql.product order by price desc;
-- b
select name, signup_date from ex_sql.customer where city = 'Aarhus';
-- c
select * from ex_sql.customer where city is null;
-- d
select * from ex_sql.orders where order_date between '2026-10-01' and '2026-10-31';
-- e
select product_name from ex_sql.product where product_name like '%a%';
select product_name from ex_sql.product where product_name ilike '%a%';
-- f
select distinct category from ex_sql.product order by category;
-- g
select * from ex_sql.product order by price limit 2;
-- h
select name, city, signup_date
from ex_sql.customer
where signup_date >= '2026-01-01' and (city = 'Aarhus' or city = 'Odense');
```

- a) Catan 300, Azul 250, Dixit 200, Dice set 50, Card sleeves 40.
- b) Ane 2025-03-01, Cecilie 2026-01-10. c) David. d) Orders 103 and 104.
- e) `like`: Catan, Card sleeves. `ilike`: also **Azul** (capital A).
- f) Accessory, Board game, Card game. g) Card sleeves 40, Dice set 50.
- h) Only **Cecilie**. Without brackets, `and` binds first: `(2026 and Aarhus) or Odense`, so Bo (Odense, 2025) is included too.

## Exercise 4

```
-- a
select city, count(*) as customers from ex_sql.customer group by city;
select city, count(city) as customers from ex_sql.customer group by city;
-- b
select channel, count(*) as orders from ex_sql.orders group by channel;
-- c
select order_id, sum(quantity * unit_price) as total
from ex_sql.order_line
group by order_id
order by total desc;
-- d
select order_id, sum(quantity * unit_price) as total
from ex_sql.order_line
group by order_id
having sum(quantity * unit_price) > 300
order by total desc;
-- e
select category, round(avg(price), 2) as avg_price
from ex_sql.product
group by category;
-- f
select product_name, price,
    case
        when price < 100 then 'Cheap'
        when price < 250 then 'Mid'
        else 'Premium'
    end as price_band
from ex_sql.product;
-- g
select b.price_band, count(*) as products
from (select case
                 when price < 100 then 'Cheap'
                 when price < 250 then 'Mid'
                 else 'Premium'
             end as price_band
      from ex_sql.product) as b
group by b.price_band;
-- h
select sum(case when channel = 'web'  then 1 else 0 end) as web_orders,
       sum(case when channel = 'shop' then 1 else 0 end) as shop_orders
from ex_sql.orders;
```

- a) Aarhus 2, Odense 1, Aalborg 1, and the NULL city 1. With `count(city)` the NULL row shows **0**: `count(column)` skips NULLs.
- b) web 4, shop 2.
- c) 104: 550, 103: 450, 101: 400, 102: 250, 106: 200, 105: 180 (total 2,030).
- d) 104, 103, 101. e) Accessory 45.00, Board game 275.00, Card game 200.00.
- f) Catan and Azul Premium, Dixit Mid, Dice set and Card sleeves Cheap. In f, the order of the `when`s does the work: a price of 300 never reaches `'Mid'`.
- g) Cheap 2, Mid 1, Premium 2. h) web 4, shop 2.

## Exercise 5

```
-- a
select c.name, o.order_date, p.product_name, l.quantity,
       l.quantity * l.unit_price as line_amount
from ex_sql.order_line l
join ex_sql.orders o   on l.order_id = o.order_id
join ex_sql.customer c on o.customer_id = c.customer_id
join ex_sql.product p  on l.product_id = p.product_id
order by o.order_date;
-- b
select c.name, sum(l.quantity * l.unit_price) as revenue
from ex_sql.customer c
join ex_sql.orders o     on c.customer_id = o.customer_id
join ex_sql.order_line l on o.order_id = l.order_id
group by c.customer_id, c.name
order by revenue desc;
-- c
select p.category, sum(l.quantity * l.unit_price) as revenue, sum(l.quantity) as items
from ex_sql.order_line l
join ex_sql.product p on l.product_id = p.product_id
group by p.category
order by revenue desc;
```

- b) Ane 850, Cecilie 750, Bo 250, David 180. **Emil** is missing: he has no orders, and an inner join keeps only rows with a match.
- c) Board game 1,100 (4 items), Card game 600 (3), Accessory 330 (7).
- Group by `c.customer_id, c.name`, not only the name: two customers can have the same name.

## Exercise 6

```
-- a
select c.name,
       count(distinct o.order_id) as orders,
       coalesce(sum(l.quantity * l.unit_price), 0) as revenue
from ex_sql.customer c
left join ex_sql.orders o     on c.customer_id = o.customer_id
left join ex_sql.order_line l on o.order_id = l.order_id
group by c.customer_id, c.name
order by revenue desc;
-- b
select p.*
from ex_sql.product p
left join ex_sql.order_line l on p.product_id = l.product_id
where l.product_id is null;
-- c
select coalesce(city, 'Unknown') as city, count(*) as customers
from ex_sql.customer
group by coalesce(city, 'Unknown');
```

- a) Ane 2 orders 850, Cecilie 2 / 750, Bo 1 / 250, David 1 / 180, Emil 0 / 0. `count(distinct o.order_id)`: after joining the lines, an order with 2 lines appears twice, so `count(o.order_id)` would give Ane 4. Both joins must be `left`.
- b) Card sleeves. c) Aarhus 2, Odense 1, Aalborg 1, Unknown 1.

## Exercise 7

```
-- a
select p.*
from ex_sql.order_line l
right join ex_sql.product p on p.product_id = l.product_id
where l.product_id is null;
```

- b) Emil appears with a NULL `order_id`: the customer side has a row, the order side doesn't. A NULL **name** would need an order whose customer doesn't exist. The FK and `not null` on `orders.customer_id` make that impossible, so here the full join gives the same as a left join from customer.

## Exercise 8

```
-- a
create view ex_sql.vw_customer_revenue as
select c.name,
       count(distinct o.order_id) as orders,
       coalesce(sum(l.quantity * l.unit_price), 0) as revenue
from ex_sql.customer c
left join ex_sql.orders o     on c.customer_id = o.customer_id
left join ex_sql.order_line l on o.order_id = l.order_id
group by c.customer_id, c.name;

select * from ex_sql.vw_customer_revenue order by revenue desc;
-- b
insert into ex_sql.orders values (107, 5, '2026-12-05', 'shop');
insert into ex_sql.order_line values (107, 2, 1, 250);

select * from ex_sql.vw_customer_revenue order by revenue desc;
```

- b) Emil now has 1 order and 250. A view stores the query, not the result: every `select` runs it again on the current data.

## Exercise 9

```
-- a
update ex_sql.product
set price = price * 1.10
where category = 'Accessory';
-- b
update ex_sql.customer
set city = 'Vejle'
where customer_id = 4;
-- c (after the alter table / create table / insert from the exercise)
update ex_sql.customer c
set region = r.region
from ex_sql.city_region r
where c.city = r.city;

select * from ex_sql.customer order by customer_id;
```

- a) Dice set 55.00, Card sleeves 44.00. The old orders are unchanged: their amounts come from `order_line.unit_price`, not from `product.price` (exercise 1e).
- c) Ane and Cecilie Midtjylland, Bo and David Syddanmark, Emil Nordjylland. In `set`, write the column without the alias (`set region = …`, not `set c.region = …`).

## Exercise 10

- a) *update or delete on table "customer" violates foreign key constraint "fk_orders_customer" on table "orders"*.

```
-- b
delete from ex_sql.order_line
where order_id in (select order_id from ex_sql.orders where customer_id = 2);

delete from ex_sql.orders where customer_id = 2;

delete from ex_sql.customer where customer_id = 2;
-- c
select * from ex_sql.vw_customer_revenue order by revenue desc;
```

- b) `in (…)`, not `=`: a customer can have several orders, and `=` with a subquery that returns more than one row gives an error.
- c) Bo is gone: Ane 850, Cecilie 750, Emil 250, David 180.

## Exercise 11

```
-- a: "Aarhus" in double quotes is a column name → column "Aarhus" does not exist
select name, city from ex_sql.customer where city = 'Aarhus';
-- b: category is neither grouped nor aggregated → must appear in the GROUP BY clause
select category, count(*) from ex_sql.product group by category;
-- c: aggregates are not allowed in WHERE → use HAVING (after group by)
select customer_id, count(*) as n
from ex_sql.orders
group by customer_id
having count(*) > 1;
-- d: product_id is in both tables → column reference "product_id" is ambiguous
select l.order_id, p.product_name, l.quantity
from ex_sql.order_line l
join ex_sql.product p on l.product_id = p.product_id;
```

- c) gives customers 1 and 3 (2 orders each).

## Exercise 12

```
-- a: "= null" is never true (no error, just no rows) → is null
select * from ex_sql.customer where city is null;
-- b: integer / integer truncates: 14 / 9 = 1 → numeric division, or avg
select round(avg(quantity), 2) as avg_quantity from ex_sql.order_line;
-- c: the where on the right table removes the customers without web orders
--    → move the condition into the join
select c.name, count(o.order_id) as web_orders
from ex_sql.customer c
left join ex_sql.orders o on c.customer_id = o.customer_id
                         and o.channel = 'web'
group by c.customer_id, c.name
order by c.name;
```

- a) Nobody (David lives in Vejle now). b) 1.56 instead of 1.
- c) Ane 1, Cecilie 1, David 1, **Emil 0**. The broken version leaves Emil out.

## Exercise 13

`having` runs before `select`, so the alias `total` doesn't exist yet: *column "total" does not exist*. Fix 1: repeat the expression, `having sum(quantity * unit_price) > 300`. Fix 2: wrap the query and filter outside:

```
select *
from (select order_id, sum(quantity * unit_price) as total
      from ex_sql.order_line
      group by order_id) as t
where t.total > 300;
```

## Exercise 14

```
-- a
create table ex_sql.product_hist (
    product_hist_sk     serial primary key,
    product_durable_key integer not null references ex_sql.product (product_id),
    product_name        varchar(100) not null,
    price               numeric(8,2) not null,
    effective_date      date not null,
    ineffective_date    date not null default '9999-12-31',
    current_indicator   boolean not null default true
);
-- b
insert into ex_sql.product_hist
    (product_durable_key, product_name, price, effective_date)
select product_id, product_name, price, current_date
from ex_sql.product;
-- c
create or replace function ex_sql.log_price_changes()
    returns trigger
    language plpgsql
    as
$$
begin
    if new.price <> old.price then
        update ex_sql.product_hist
        set ineffective_date = current_date,
            current_indicator = false
        where product_durable_key = old.product_id
          and current_indicator;
        insert into ex_sql.product_hist
            (product_durable_key, product_name, price, effective_date)
        values (old.product_id, new.product_name, new.price, current_date);
    end if;
    return new;
end;
$$;

create or replace trigger price_changes
    before update
    on ex_sql.product
    for each row
    execute function ex_sql.log_price_changes();
-- d
update ex_sql.product set price = 220 where product_name = 'Dixit';
select * from ex_sql.product_hist
where product_durable_key = 3
order by product_hist_sk;

update ex_sql.product set category = 'Party game' where product_name = 'Dixit';
select count(*) from ex_sql.product_hist where product_durable_key = 3;
```

- d) Dixit has 2 history rows: 200 (closed, current false) and 220 (current). The category change fires the trigger too, but the `if` is false, so no new row: still 2.
- Here the old and new rows both have today's date (the change happened on the day of loading). On real data the effective dates would differ.
- The function is created in `ex_sql`, so the cleanup's `drop schema … cascade` removes it too.
- e) `before update`: the function runs before the row is written. `for each row`: once per changed row (a statement-level trigger runs once per statement). The function must return a row: `return new` is the row that gets written. Without any `return`, the update fails (*control reached end of trigger procedure without RETURN*); `return null` would silently skip the update.

## Exercise 15

```
-- b
create index idx_big_orders_customer on ex_sql.big_orders (customer_id);
explain analyze select * from ex_sql.big_orders where customer_id = 42;
-- d
drop table ex_sql.big_orders;
```

- b) Before: *Seq Scan* on big_orders (reads all 200,000 rows to find 40). After: an *Index Scan* or *Bitmap Index Scan* on `idx_big_orders_customer`, and the execution time drops a lot (in the test: about 30 ms → 0.1 ms; your numbers will differ).
- c) An index takes storage, and every insert/update/delete must also update it (slower writes). Index the columns you often filter, join or sort on, mainly in big tables.

## Exercise 16

```
-- a
select p.category, p.product_name, s.qty
from (select product_id, sum(quantity) as qty
      from ex_sql.order_line group by product_id) as s
join ex_sql.product p on p.product_id = s.product_id
join (select p2.category, max(s2.qty) as max_qty
      from (select product_id, sum(quantity) as qty
            from ex_sql.order_line group by product_id) as s2
      join ex_sql.product p2 on p2.product_id = s2.product_id
      group by p2.category) as m
  on m.category = p.category and m.max_qty = s.qty
order by p.category, p.product_name;
-- b
select to_char(o.order_date, 'YYYY-MM') as month,
       count(distinct o.order_id) as orders,
       sum(l.quantity * l.unit_price) as revenue
from ex_sql.orders o
join ex_sql.order_line l on o.order_id = l.order_id
group by to_char(o.order_date, 'YYYY-MM')
order by month;
```

- a) Accessory: Dice set 7. Board game: **Azul and Catan, 2 each** (a tie: both are shown). Party game: Dixit 3 (Card game, if you skipped exercise 14).
- b) 2026-09: 1 order, 400 (Bo's order 102 was deleted) · 2026-10: 2, 1,000 · 2026-11: 2, 380 · 2026-12: 1, 250.
