# 4 · Find the bug

Each query has one problem. Some give an error, some run but give the wrong answer, which is worse. Find it, explain it in one sentence, and fix it. Run them on the data as it is after exercise 10.

## Exercise 11 · Errors (core, 5 min)

```
-- a
select name, city from ex_sql.customer where city = "Aarhus";

-- b
select category, count(*) from ex_sql.product;

-- c
select customer_id, count(*) as n
from ex_sql.orders
where count(*) > 1
group by customer_id;

-- d
select order_id, product_name, quantity
from ex_sql.order_line
join ex_sql.product on product_id = product_id;
```

## Exercise 12 · Wrong answers (core, 7 min)

```
-- a: the customers without a city (should find nobody now, but should work)
select * from ex_sql.customer where city = null;

-- b: average quantity per order line (should be about 1.6)
select sum(quantity) / count(*) as avg_quantity from ex_sql.order_line;

-- c: web orders per customer, all customers listed (0 for those without)
select c.name, count(o.order_id) as web_orders
from ex_sql.customer c
left join ex_sql.orders o on c.customer_id = o.customer_id
where o.channel = 'web'
group by c.name;
```

## Exercise 13 · The order of things (core, 3 min)

Why does this fail, and what are two ways to fix it?

```
select order_id, sum(quantity * unit_price) as total
from ex_sql.order_line
group by order_id
having total > 300;
```
