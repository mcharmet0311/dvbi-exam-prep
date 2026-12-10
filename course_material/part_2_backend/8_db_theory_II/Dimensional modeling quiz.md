# Dimensional modeling quiz

_Source: Dimensional modeling quiz.html — 9 slides_

## 1. Question 1 Keys and their definitions

Drag each term to its definition.

- A key whose only purpose is to identify rows. It is not meaningful outside the dimensional model
- A candidate key that consists of two or more attributes that together uniquely identify an instance
- An attribute in a child that exists as a primary key in the parent
- A primary key of the source system, which we use in the data warehouse
- A primary key consisting of several attributes, where each individual attribute is a foreign key
- The candidate key we designate to uniquely identify each instance of an entity (if there are several candidate keys)

A compound key is a special composite key: a primary key whose attributes are all foreign keys, as in many fact tables. A natural key comes from the source system, while a surrogate key is made in the data warehouse and only identifies the rows.

## 2. Questions 2–4 A star schema

A shop loads its sales into the star schema below: the fact table `fact_sales` and three dimensions. The data comes from two source systems:

- The **cash register system** gives each receipt a unique receipt number. `fact_sales` has a row for each product on a receipt, with the quantity sold and the amount.
- The **ERP system** identifies each product by a unique product number, and each store by a unique store number.

The data warehouse gives each row of a dimension a key of its own. The columns marked with together make up the primary key of `fact_sales`.

- Question 2Choose the type of each column in `fact_sales`.
- Question 3Choose the type of each column in the three dimensions that has a dropdown.
- Question 4Draw the lines from the primary key of each dimension to the foreign key that points to it: click a column name and then the column in the other table (with a mouse you can also drag from one to the other). Click a line to remove it.

dim_date

fact_sales

dim_product

dim_store

Question 2

`date_key`, `product_key` and `store_key` are foreign keys: they point to the primary keys of the dimensions. `receipt_number` is the unique number the cash register system gives each receipt: a natural key from the source system (it has no dimension of its own, so it is also called a degenerate dimension). `quantity` and `sales_amount` are measures. The three foreign keys and `receipt_number` together make up the primary key: the foreign keys alone are not unique, as the same product can be sold twice in a store on the same day.

Question 3

In a dimension a single column holds the primary key: the key the data warehouse gives each row, `date_key`, `product_key` and `store_key` (surrogate keys; in the date dimension a meaningful integer, YYYYMMDD). `product_number` and `store_number` are the unique numbers of the ERP system: natural keys, which we keep in the dimensions. `product_name` is an attribute: it describes the product, but the ERP system identifies products by their product number.

Question 4

Each foreign key in `fact_sales` points to the primary key of its dimension: `date_key` to `dim_date`, `product_key` to `dim_product` and `store_key` to `dim_store`. Many sales point to the same row of a dimension (many-to-one: the crow's foot is at the fact table). The lines go to the primary keys, not to the natural keys from the ERP system. In the drawing, green lines are right, red lines wrong, and dashed lines were missing.

## 3. Question 5 Additive, semiadditive or nonadditive?

A fitness chain has the star schema below. The fact table `fact_membership` has one row per month, center and membership plan, and three dimensions: `dim_month`, `dim_center` and `dim_plan`.

dim_month

|  | month_key | month_name |
|---|---|---|
| 1 | 202609 | September 2026 |
| 2 | 202610 | October 2026 |

dim_center

|  | center_key | center_name |
|---|---|---|
| 1 | 1 | Aarhus C |
| 2 | 2 | Odense C |

fact_membership

|  | month_key | center_key | plan_key | new_members | active_members | avg_visits |
|---|---|---|---|---|---|---|
| 1 | 202609 | 1 | 1 | 40 | 1200 | 6.5 |
| 2 | 202609 | 1 | 2 | 15 | 300 | 9.0 |
| 3 | 202609 | 2 | 1 | 25 | 800 | 5.0 |
| 4 | 202610 | 1 | 1 | 35 | 1210 | 7.0 |

dim_plan

|  | plan_key | plan_name |
|---|---|---|
| 1 | 1 | Basic |
| 2 | 2 | Premium |

What type of fact is each of the three measures?

**Tip:** test one dimension at a time. Group by all the other dimensions and sum the fact: the sum then adds across the dimension you left out. If that sum means something, the fact is additive across that dimension.

- `new_members`: members who signed up during the month 
Show the three group by tests
Each test groups by the two other dimensions, so the sum adds across the one left out. Row 1 of each result adds two rows of `fact_membership`; the other rows have one row each.
Across months: leave out `month_key`
`select center_key, plan_key, sum(new_members)from fact_membershipgroup by center_key, plan_key;`
| | center_key | plan_key | sum |
|---|---|---|---|
| 1 | 1 | 1 | 75 |
| 2 | 1 | 2 | 15 |
| 3 | 2 | 1 | 25 |
Row 1 adds September and October for Aarhus C, Basic: 40 + 35 = 75
Across centers: leave out `center_key`
`select month_key, plan_key, sum(new_members)from fact_membershipgroup by month_key, plan_key;`
| | month_key | plan_key | sum |
|---|---|---|---|
| 1 | 202609 | 1 | 65 |
| 2 | 202609 | 2 | 15 |
| 3 | 202610 | 1 | 35 |
Row 1 adds Aarhus C and Odense C for September, Basic: 40 + 25 = 65
Across plans: leave out `plan_key`
`select month_key, center_key, sum(new_members)from fact_membershipgroup by month_key, center_key;`
| | month_key | center_key | sum |
|---|---|---|---|
| 1 | 202609 | 1 | 55 |
| 2 | 202609 | 2 | 25 |
| 3 | 202610 | 1 | 35 |
Row 1 adds Basic and Premium for September, Aarhus C: 40 + 15 = 55
In which of the three tests does the sum in row 1 still mean something?
- `active_members`: members with an active membership at the end of the month 
Show the three group by tests
Each test groups by the two other dimensions, so the sum adds across the one left out. Row 1 of each result adds two rows of `fact_membership`; the other rows have one row each.
Across months: leave out `month_key`
`select center_key, plan_key, sum(active_members)from fact_membershipgroup by center_key, plan_key;`
| | center_key | plan_key | sum |
|---|---|---|---|
| 1 | 1 | 1 | 2410 |
| 2 | 1 | 2 | 300 |
| 3 | 2 | 1 | 800 |
Row 1 adds September and October for Aarhus C, Basic: 1200 + 1210 = 2410
Across centers: leave out `center_key`
`select month_key, plan_key, sum(active_members)from fact_membershipgroup by month_key, plan_key;`
| | month_key | plan_key | sum |
|---|---|---|---|
| 1 | 202609 | 1 | 2000 |
| 2 | 202609 | 2 | 300 |
| 3 | 202610 | 1 | 1210 |
Row 1 adds Aarhus C and Odense C for September, Basic: 1200 + 800 = 2000
Across plans: leave out `plan_key`
`select month_key, center_key, sum(active_members)from fact_membershipgroup by month_key, center_key;`
| | month_key | center_key | sum |
|---|---|---|---|
| 1 | 202609 | 1 | 1500 |
| 2 | 202609 | 2 | 800 |
| 3 | 202610 | 1 | 1210 |
Row 1 adds Basic and Premium for September, Aarhus C: 1200 + 300 = 1500
In which of the three tests does the sum in row 1 still mean something?
- `avg_visits`: average number of visits per active member during the month 
Show the three group by tests
Each test groups by the two other dimensions, so the sum adds across the one left out. Row 1 of each result adds two rows of `fact_membership`; the other rows have one row each.
Across months: leave out `month_key`
`select center_key, plan_key, sum(avg_visits)from fact_membershipgroup by center_key, plan_key;`
| | center_key | plan_key | sum |
|---|---|---|---|
| 1 | 1 | 1 | 13.5 |
| 2 | 1 | 2 | 9.0 |
| 3 | 2 | 1 | 5.0 |
Row 1 adds September and October for Aarhus C, Basic: 6.5 + 7.0 = 13.5
Across centers: leave out `center_key`
`select month_key, plan_key, sum(avg_visits)from fact_membershipgroup by month_key, plan_key;`
| | month_key | plan_key | sum |
|---|---|---|---|
| 1 | 202609 | 1 | 11.5 |
| 2 | 202609 | 2 | 9.0 |
| 3 | 202610 | 1 | 7.0 |
Row 1 adds Aarhus C and Odense C for September, Basic: 6.5 + 5.0 = 11.5
Across plans: leave out `plan_key`
`select month_key, center_key, sum(avg_visits)from fact_membershipgroup by month_key, center_key;`
| | month_key | center_key | sum |
|---|---|---|---|
| 1 | 202609 | 1 | 15.5 |
| 2 | 202609 | 2 | 5.0 |
| 3 | 202610 | 1 | 7.0 |
Row 1 adds Basic and Premium for September, Aarhus C: 6.5 + 9.0 = 15.5
In which of the three tests does the sum in row 1 still mean something?

- `new_members` is additive: sign-ups can be added across months, centers and plans, e.g. 40 + 35 = 75 sign-ups for Aarhus C, Basic, in September and October.
- `active_members` is semiadditive: added across centers and plans, it gives all active members at the end of September (1200 + 300 + 800 = 2300). But added across months, it counts the same members twice (1200 + 1210 for Aarhus C, Basic).
- `avg_visits` is nonadditive: an average cannot be added across any dimension (6.5 + 9.0 is not the average for Aarhus C in September). To aggregate it, you need the number of visits and members.

## 4. Question 6 An accumulating snapshot

An insurance company follows each claim through three steps in an accumulating snapshot fact table: the claim is reported, approved and paid. The dates are stored as date keys (YYYYMMDD).

**Note:** a step that has not happened yet gets the date key `-1`.

Anna's phone screen cracked. On 2 October 2026 she reported a claim of 950.00 kr. to her insurance company (claim CL-2207), and on 9 October the claim was approved. Today is 12 October, and the money has not been paid yet.

Fill in the row of claim CL-2207 as it looks today. The first row is a claim that has been through all three steps.

|  | claim_number | reported_date_key | approved_date_key | paid_date_key | claim_amount |
|---|---|---|---|---|---|
| 1 | CL-2201 | 20260921 | 20260925 | 20260928 | 2400.00 |
| 2 | CL-2207 |  |  |  |  |

The row is CL-2207, 20261002, 20261009, `-1`, 950.00. An accumulating snapshot has one row per claim, with a date key for each step, and the row is updated as the claim moves on. The payment has not happened yet, so `paid_date_key` is `-1`: a row in `dim_date` for "not happened yet", since the foreign keys should not be NULL.

## 5. Question 7 A dimension hierarchy

The dimension `dim_geography` has the hierarchy country → region → city. Here are its rows:

|  | geography_key | city | region | country |
|---|---|---|---|---|
| 1 | 1 | Aarhus | Midtjylland | Denmark |
| 2 | 2 | Silkeborg | Midtjylland | Denmark |
| 3 | 3 | Odense | Syddanmark | Denmark |

Drag the values to their places in the hierarchy.

country

region

city

- 
  - 
    - 
    - 
  - 
    - 

Denmark is at the top, with the regions Midtjylland and Syddanmark under it. Aarhus and Silkeborg are under Midtjylland, and Odense is under Syddanmark. Each level has a one-to-many relationship with the level below, so we can drill up from cities to regions to the country (and down again) and aggregate along the hierarchy.

## 6. Question 8 Star or snowflake?

In a star schema the hierarchy of question 7 lies in one dimension table, `dim_geography`. How would a snowflake schema store it?

- As in the star schema: in one table, with a column for each level
- In a table for each level (city, region and country), with a foreign key from the fact table to each of the three tables
- In a table for each level, each with a foreign key to the level above (city → region → country). The fact table has a foreign key to the city table only
- In the fact table: city, region and country become degenerate dimensions

A snowflake schema normalizes the hierarchy into tables of their own: `dim_city` has a foreign key to `dim_region`, which has a foreign key to `dim_country`, and the fact table points to the lowest level of the hierarchy, the city. Snowflakes are generally discouraged, as business people find them harder to use than the star schema, where the whole hierarchy lies in one denormalized dimension.

## 7. Question 9 A multifact star model

The shop from questions 2–4 also stores its stock: how many of each product each store has at the end of each day. Both fact tables use the same three dimensions.

fact_sales

`date_key`

`product_key`

`store_key`

`sales_amount`

dim_date

`date_key`

`full_date`

dim_product

`product_key`

`product_name`

dim_store

`store_key`

`city`

fact_inventory

`date_key`

`product_key`

`store_key`

`quantity_on_hand`

Why is it useful to model sales and stock like this? Choose the **two** statements that are correct.

- Each fact table gets its own copy of the dimensions, so a change to a product made for the sales facts does not affect the inventory facts.
 No: copies would make the data inconsistent. The point is that both fact tables share the same dimensions.
- Sales and stock are two different business processes, and each gets its own fact table with its own measures and grain.
 Yes: enterprises require multiple facts, one fact table for each process.
- The two fact tables can be joined directly on their foreign keys (e.g. `product_key`), so the dimensions are not needed to compare sales and stock.
 No: joined directly, every sale of a product meets every stock row of that product, and the sums come out wrong. The facts are compared through the shared dimensions, e.g. by summing each fact table by product first.
- The shared dimensions make the data consistent: a product, store or date means the same in both fact tables, so sales and stock can be compared.
 Yes: these are conformed dimensions, and using conformed dimensions across facts makes the data consistent.
- Since both fact tables use the date dimension, `quantity_on_hand` can be added up over the days, just like `sales_amount`.
 No: quantity on hand is semiadditive, whatever schema it is in. Adding up the stock of several days gives a meaningless number.

Enterprises require multiple facts, and conformed dimensions (dimensions shared by several fact tables) make the data consistent across them. The explanation of each statement is under it.

## 8. Question 10 Date and time dimensions

Order SO-3017 was placed on Tuesday 6 October 2026 at 17:45. Drag the right cells from `dim_date` and `dim_time` into the empty cells of `fact_orders`, so the row is right for the order.

fact_orders

|  | order_number | date_key | time_key | amount |
|---|---|---|---|---|
| 1 | SO-3017 |  |  | 249.00 |

dim_date

|  | date_key | full_date | weekday | month_name |
|---|---|---|---|---|
| 1 | 20261005 | 2026-10-05 | Monday | October |
| 2 | 20261006 | 2026-10-06 | Tuesday | October |
| 3 | 20261007 | 2026-10-07 | Wednesday | October |

dim_time

|  | time_key | time_value | hour | time_period |
|---|---|---|---|---|
| 1 | 845 | 08:45 | 8 | Morning |
| 2 | 1245 | 12:45 | 12 | Lunch |
| 3 | 1745 | 17:45 | 17 | After work |
| 4 | 2045 | 20:45 | 20 | Evening |

`date_key` is 20261006 and `time_key` is 1745: the keys of the rows for Tuesday 6 October 2026 and for 17:45. The fact table holds the keys of the dimension rows. The date and the time themselves (2026-10-06 and 17:45), the weekday and the time period are attributes in the dimensions.

## 9.

Answered: 0 of 10

You got **0** of 10 questions right

The quiz is checked in your browser: your answers are not sent anywhere.
