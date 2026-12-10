# 1 · ER foundations

## Exercise 1 · Terms warm-up (core, 15 min)

Answer in one or two sentences each, without notes.

1. What is the difference between a conceptual, a logical and a physical data model?
2. What are a candidate key, a primary key and an alternate key?
3. What is the difference between a composite key and a compound key? Where do you typically find a compound key?
4. What does a foreign key prevent, and what does it make easier?
5. Identifying vs non-identifying relationship: what is the difference? Give an example from dvdrental.
6. Operational systems aim for third normal form. Why doesn't a dimensional model?
7. What is the grain of a fact table?
8. Surrogate key vs natural key: what is each, and why do we use surrogate keys in the data warehouse?
9. What is a degenerate dimension? Give an example.
10. What is a conformed dimension, and why does it matter?
11. Why should the foreign keys of a fact table not be NULL, and what do you do instead?
12. Star or snowflake schema: which is generally preferred, and why?

## Exercise 2 · Normalize to 3NF (core, 25 min)

The cycling club *RideClub* keeps its class bookings in one flat table:

| member_no | member_name | club_code | club_name | club_city | class1_id | class1_name | class1_instructor | class2_id | class2_name | class2_instructor |
|---|---|---|---|---|---|---|---|---|---|---|
| 101 | Sara Holm | AAR | RideClub Aarhus | Aarhus | C1 | Spin 45 | Mads | C3 | Hill Climb | Lene |
| 102 | Jonas Berg | AAR | RideClub Aarhus | Aarhus | C1 | Spin 45 | Mads | | | |
| 103 | Nina Dahl | ODE | RideClub Odense | Odense | C2 | Core Ride | Lene | C3 | Hill Climb | Lene |

Assume each class has exactly one instructor, and each member belongs to exactly one club.

1. Which rule of **1NF** does the table break? Bring it to 1NF: which entities, which PKs?
2. Which **2NF** problem appears in your new entity? Fix it.
3. Which **3NF** problem is left? Fix it.
4. Draw the final entities with PK and FK. For each relationship: identifying or non-identifying (mandatory or optional)?
5. What is the cardinality between members and classes, and how is it implemented?
6. Name two problems the flat table causes when Mads is replaced by a new instructor for Spin 45, or when Sara books a third class.

## Exercise 3 · Keys and relationships (extra, 15 min)

An online shop has these tables (`unique` = no two rows have the same value):

- `customer` (customer_id, email unique not null, name)
- `category` (category_id, name)
- `product` (product_id, sku unique not null, name, category_id, may be NULL)
- `order_header` (order_id, order_number unique not null, customer_id not null, order_date)
- `order_line` (order_id, line_no, product_id not null, quantity), where (order_id, line_no) is unique
- `employee` (employee_id, name, manager_id, NULL for the CEO)

1. For each table, name the candidate keys, your primary key and any alternate keys.
2. Which primary key is composite?
3. List every foreign key (child column → parent column).
4. Classify each relationship: identifying, non-identifying mandatory, non-identifying optional, recursive.
5. Give the cardinality of customer–order_header and order_header–product (via order_line).
