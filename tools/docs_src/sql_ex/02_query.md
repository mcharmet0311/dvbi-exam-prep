# 2 · Query: select and joins

## Exercise 3 · Filter and sort (core, 20 min)

Write a query for each. All tables are in `ex_sql`.

- a) All products, the most expensive first.
- b) Name and signup date of the customers in Aarhus.
- c) The customers without a city.
- d) The orders placed in October 2026 (use `between`).
- e) The products whose name contains a lowercase *a*. Then the same, ignoring upper/lower case. Which product is the difference?
- f) The different categories, each once, alphabetically.
- g) The two cheapest products.
- h) The customers who signed up in 2026 **and** live in Aarhus or Odense. Then run your query without brackets around the `or` part: what changes, and why?

## Exercise 4 · Group, having, case when (core, 25 min)

- a) The number of customers per city. Write it once with `count(*)` and once with `count(city)`: why do the results differ for one row?
- b) The number of orders per channel.
- c) The total amount of each order (quantity × unit price, summed per order), highest first.
- d) As c, but only the orders with a total above 300.
- e) The average price per category, rounded to 2 decimals.
- f) Give each product a price band: below 100 *Cheap*, 100–249 *Mid*, 250 and up *Premium*. Show the product name, price and band.
- g) Count the products per price band (from f).
- h) One row with two columns: the number of web orders and the number of shop orders (`sum(case when …)`).

## Exercise 5 · Inner joins (core, 15 min)

- a) Every order line with the customer name, order date, product name, quantity and line amount (quantity × unit price). 9 rows, ordered by order date.
- b) The revenue per customer name, highest first. Who is missing, and why?
- c) The revenue per category, and the number of items sold per category.

## Exercise 6 · Left joins (core, 15 min)

- a) The revenue per customer, now with **all** customers: Emil gets 0, not NULL (hint: `coalesce`). Also show the number of orders per customer.
- b) The products that have **never** been sold.
- c) The number of customers per city, with `'Unknown'` instead of NULL.

## Exercise 7 · Right and full join (core, 10 min)

- a) Rewrite 6b with a `right join`.
- b) Run this and explain the rows where one side is NULL:

```
select c.name, o.order_id
from ex_sql.customer c
full join ex_sql.orders o on c.customer_id = o.customer_id
order by c.name;
```

Why are there no rows with a NULL **name**? What would have to be true for such a row to appear?

No NULLs at all in your result? Then Emil already has an order: the row from exercise 2g is still there. Remove it with `delete from ex_sql.orders where order_id = 107;` and run the query again.
