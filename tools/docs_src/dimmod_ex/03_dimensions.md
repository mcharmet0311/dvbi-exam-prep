# 3 · Dimensions

## Exercise 7 · Snowflake and centipede (extra, 15 min)

1. Rewrite this snowflaked product dimension as one star-schema dimension:
   - `fact_sales` (date_key, product_key, store_key, quantity, amount)
   - `dim_product` (product_key, product_name, brand_key)
   - `dim_brand` (brand_key, brand_name, category_key)
   - `dim_category` (category_key, category_name, department_name)
2. A colleague designed `fact_sales` (date_key, week_key, month_key, year_key, store_key, region_key, product_key, quantity, amount), with a dimension table for each key. What is this anti-pattern called, and how do you fix it?
3. Give three reasons why snowflaking is discouraged.

## Exercise 8 · Unknown rows, dates and roles (core, 20 min)

1. Three web orders arrive in the ETL: order W1 by customer 4 (exists), order W2 without any customer (guest checkout), order W3 with the customer id `X17`, which isn't a valid id. Write their `customer_key` values and the two special rows of `dim_customer`, using the course codes.
2. Why not just store NULL for W2? What happens in `select c.customer_name, sum(f.amount) from fact_orders f join dim_customer c on …` if you do?
3. `fact_flights` has `departure_date_key` and `arrival_date_key`, both pointing to `dim_date` (date_key, full_date, weekday). Write a query that lists flight_no, the departure date and the **weekday of arrival**.
4. An order is placed on Saturday 5 December 2026 at 09:30. `dim_date` uses `YYYYMMDD`, `dim_time` uses `HMM`/`HHMM` like the lecture (`845` = 08:45). Which `date_key` and `time_key` does the fact row get? Where is "Saturday" stored?
5. Give two reasons for a date dimension instead of only a date column in the fact table.

## Exercise 9 · An unbalanced hierarchy (extra, 20 min)

The org chart of a small sales team:

| employee_key | name | reports to |
|---|---|---|
| 1 | Anna (head of sales) | nobody |
| 2 | Bo | Anna |
| 3 | Cia | Anna |
| 4 | Dan | Bo |
| 5 | Eva | Bo |
| 6 | Finn | Dan |

So: Anna → Bo and Cia; Bo → Dan and Eva; Dan → Finn. Draw the tree first.

Sales this month: Dan 100, Eva 50, Finn 30, Cia 70 (Anna and Bo sell nothing themselves).

1. Is this a balanced, ragged or unbalanced hierarchy?
2. Write the recursive pointer version: the rows of `dim_employee` (employee_key, name, manager_key).
3. Write all rows of the hierarchy bridge table (manager_key, employee_key, number_of_levels, bottom_indicator), including each employee with themselves. How many rows?
4. What are the total sales under Bo (including Bo)? Write the SQL with the bridge table (`fact_sales` has employee_key and amount).
5. In a geography hierarchy country → region → city, the city of Monaco has no region. What are the two ways to fill the gap?

## Exercise 10 · Pick the technique (extra, 15 min)

Name the dimension technique for each situation (one or two words + why).

1. Orders have 12 yes/no flags and codes: gift wrap, express, paid by card, order status (5 values), channel (3 values)…
2. A patient visit can have several diagnoses.
3. You want to know *why* a product sold: price cut, end-aisle display, newspaper ad, coupon.
4. The employee dimension needs the employee's geography, which another system maintains and updates on another schedule.
5. Customers' credit score and loyalty level change every month, but name and address rarely change.
6. Reports should show customer age as 18–29, 30–44, 45–64, 65+.
7. Marketing and finance group the products in different ways.
8. The source system's product code is `DK-OAT-1L-ECO` (country, product, size, label).
9. Two source systems both have a customer number 1001, for different people.
