# 6 · Answers

## Exercise 1

1. Conceptual: high-level entities and relationships, for talking with the business. Logical: entities, attributes, keys and relationships in detail, not yet for a specific DBMS. Physical: the real tables, columns, data types and keys in one DBMS.
2. Candidate key: attribute(s) that uniquely identify each row. Primary key: the candidate key chosen to identify rows. Alternate key: a candidate key that wasn't chosen.
3. Composite: a key of two or more columns. Compound: a composite key where every column is a foreign key; typical PK of a fact table.
4. It prevents child rows that point to a parent that doesn't exist (referential integrity), and it makes joins easy and safe.
5. Identifying: the parent's PK is part of the child's PK (`film_category`: PK film_id + category_id). Non-identifying: the parent's PK is a normal column in the child (`city.country_id`).
6. Normalization minimizes redundancy for fast, consistent inserts and updates. BI needs fast, simple queries, so dimensions are denormalized (star schema); redundancy is accepted.
7. What one row of the fact table represents, e.g. one product on one receipt.
8. Surrogate key: made in the warehouse (`serial`), no meaning outside it. Natural key: the key from the source system. Surrogates stay stable when sources change or reuse keys, allow several sources, allow SCD2 versions and special rows (`-1`).
9. A dimension key in the fact table without its own dimension table, e.g. a receipt number or an order number.
10. A dimension shared by several fact tables (date, product, store). The facts then mean the same thing and can be compared across processes.
11. Rows with NULL keys drop out of inner joins and give wrong totals. Point them to special dimension rows: `-1` not happened yet/unknown, `-888` missing, `-999` invalid.
12. Star: easier for business users, simpler and faster queries. Snowflaking saves little space.

## Exercise 2

1. 1NF is broken by the **repeating group** class1…/class2…. Entities: **Member** (member_no PK, member_name, club_code, club_name, club_city) and **MemberClass** (member_no PK/FK, class_id PK, class_name, class_instructor). PK of MemberClass: (member_no, class_id), composite.
2. 2NF: in MemberClass, class_name and class_instructor depend only on class_id, a **part** of the PK (partial dependency). New entity **Class** (class_id PK, class_name, instructor). MemberClass keeps (member_no FK, class_id FK), together the PK.
3. 3NF: in Member, club_name and club_city depend on club_code, a **non-key** attribute. New entity **Club** (club_code PK, club_name, club_city). Member keeps club_code as FK.
4. Final: Club (club_code PK, club_name, club_city) · Member (member_no PK, member_name, club_code FK) · Class (class_id PK, class_name, instructor) · MemberClass (member_no PK/FK, class_id PK/FK).
   - Member → MemberClass: identifying.
   - Class → MemberClass: identifying.
   - Club → Member: non-identifying mandatory (every member belongs to a club, NOT NULL).
5. Many-to-many: a member takes many classes, a class has many members. Implemented with the bridge table MemberClass.
6. Update anomaly: "Mads" is stored in several rows/columns; changing the instructor means updating all of them, and missing one makes the data inconsistent. A third class needs new columns (a schema change), and most rows have empty class columns. (Also: counting members per class means looking in several columns.)

## Exercise 3

1. customer: candidates customer_id, email → PK customer_id, AK email. category: PK category_id. product: candidates product_id, sku → PK product_id, AK sku. order_header: candidates order_id, order_number → PK order_id, AK order_number. order_line: PK (order_id, line_no). employee: PK employee_id.
2. order_line (order_id, line_no).
3. product.category_id → category.category_id; order_header.customer_id → customer.customer_id; order_line.order_id → order_header.order_id; order_line.product_id → product.product_id; employee.manager_id → employee.employee_id.
4. order_header → order_line: identifying (order_id is part of the child's PK). product → order_line: non-identifying mandatory. customer → order_header: non-identifying mandatory. category → product: non-identifying optional (may be NULL). employee → employee: recursive.
5. customer–order_header: one-to-many. order_header–product: many-to-many, resolved by order_line.

## Exercise 4

1. Four steps:
   - **Process:** bike rentals (a completed trip, from pick-up to return).
   - **Grain:** one row per rental.
   - **Dimensions:** date (start date, maybe also end date), time of day (start time, with time period), station (start station and end station: role-playing), bike (bike number as NK, bike type), customer (subscription type), discount (code, percentage, with a "No discount" row). The rental id is a degenerate dimension.
   - **Facts:** minutes ridden, distance km, price charged, discount amount: all additive.
2. Star:
   - `fact_rental` (rental_id DD **PK**, start_date_key FK, start_time_key FK, start_station_key FK, end_station_key FK, bike_key FK, customer_key FK, discount_key FK, minutes, distance_km, price, discount_amount)
   - `dim_date` (date_key PK, full_date, weekday, month, year, holiday…)
   - `dim_time` (time_key PK, time_value, hour, time_period)
   - `dim_station` (station_key PK, station_name, district, city)
   - `dim_bike` (bike_key PK, bike_number, bike_type)
   - `dim_customer` (customer_key PK, customer_number, subscription_type…)
   - `dim_discount` (discount_key PK, discount_code, discount_pct)
3. A **role-playing dimension** (`dim_station` as start and end station). Query it with two aliases (`join dim_station s on f.start_station_key = s.station_key join dim_station e on f.end_station_key = e.station_key`) or one view per role.
4. The key of a special row such as "No discount" (e.g. `-1`), not NULL, so the rentals stay in joins and can be grouped as "No discount".
5. In the fact table as a degenerate dimension (here also usable as the PK, because the grain is one rental).
6. minutes, distance_km, price, discount_amount: additive. Average speed is **nonadditive**: don't store it; compute it from sum(distance_km) / sum(minutes).

## Exercise 5

| Fact | Type | Why |
|---|---|---|
| deposits_amount | Additive | A flow: deposits of several months/accounts add up |
| transactions_count | Additive | A count of events |
| balance_end_of_month | Semiadditive | Add across accounts, **not across months** (a level) |
| interest_rate | Nonadditive | Rates can't be summed |
| avg_daily_balance | Nonadditive | Averages can't be summed |
| cars_entered | Additive | A flow per hour |
| cars_parked | Semiadditive | Add across garages, **not across hours** |
| occupancy_pct | Nonadditive | A percentage |

Store the parts: e.g. `sum_daily_balance` (sum of the end-of-day balances in the month) and `days_in_period`. Average for a quarter = sum of sum_daily_balance / sum of days. For all accounts together: sum(sum_daily_balance) / days (both are additive).

## Exercise 6

1. a) transaction · b) periodic snapshot · c) accumulating snapshot · d) factless (event) · e) consolidated · f) periodic snapshot · g) factless (coverage).
2. Products on display (coverage table) **EXCEPT** products sold (sales fact), for the same store and date (set difference).
3. ML-88 · 20261103 · 20261110 · `-1` · `-1` · 2400000 · 7 · NULL (empty).
4. The same row is **updated**: approved_date_key 20261120 and days_check_to_approval 10. No new row (one row per application).

## Exercise 7

1. `dim_product` (product_key PK, product_name, brand_name, category_name, department_name); `fact_sales` is unchanged.
2. A **centipede** fact table. Put week, month and year as attributes in `dim_date` and region in `dim_store`: `fact_sales` (date_key, store_key, product_key, quantity, amount).
3. Harder for business users to understand; more complex queries with more joins; often slower; saves only a little disk space.

## Exercise 8

1. W1 → 4 · W2 → `-888` · W3 → `-999`. Rows in `dim_customer`: (`-888`, "Missing: the source has no customer") and (`-999`, "Invalid: the customer id in the source is not valid").
2. With NULL the inner join drops W2: its amount disappears from the total and the guest orders don't show at all. With `-888` they appear as "Missing".
3. A role-playing date dimension, joined twice with aliases:

```
select f.flight_no, dep.full_date as departure_date, arr.weekday as arrival_weekday
from fact_flights f
join dim_date dep on f.departure_date_key = dep.date_key
join dim_date arr on f.arrival_date_key   = arr.date_key;
```

4. date_key `20261205`, time_key `930`. "Saturday" is the weekday attribute in `dim_date` (row 20261205), not in the fact table.
5. Attributes are ready for filtering and grouping without date functions (weekday, holiday, fiscal period, quarter); one consistent, conformed calendar for all fact tables.

## Exercise 9

1. Unbalanced (branches have different depths: Cia is 1 level under Anna, Finn 3).
2. (1, Anna, NULL) · (2, Bo, 1) · (3, Cia, 1) · (4, Dan, 2) · (5, Eva, 2) · (6, Finn, 4).
3. 15 rows (manager_key, employee_key, number_of_levels, bottom_indicator):

| manager | employee | levels | bottom |
|---|---|---|---|
| 1 | 1 | 0 | 0 |
| 1 | 2 | 1 | 0 |
| 1 | 3 | 1 | 1 |
| 1 | 4 | 2 | 0 |
| 1 | 5 | 2 | 1 |
| 1 | 6 | 3 | 1 |
| 2 | 2 | 0 | 0 |
| 2 | 4 | 1 | 0 |
| 2 | 5 | 1 | 1 |
| 2 | 6 | 2 | 1 |
| 3 | 3 | 0 | 1 |
| 4 | 4 | 0 | 0 |
| 4 | 6 | 1 | 1 |
| 5 | 5 | 0 | 1 |
| 6 | 6 | 0 | 1 |

4. Under Bo: Dan 100 + Eva 50 + Finn 30 = **180**.

```
select sum(f.amount)
from fact_sales f
join bridge_employee b on f.employee_key = b.employee_key
where b.manager_key = 2;
```

5. Fill the region with "Not applicable", or repeat the value of the level above (region = "Monaco").

## Exercise 10

1. Junk dimension (many low-cardinality flags in one table).
2. Multivalued dimension with a bridge table (group key + diagnosis key).
3. Causal dimension (promotion).
4. Outrigger (dimension → geography dimension).
5. Mini-dimension, SCD type 4 (often banded), so the customer dimension doesn't get a new row every month.
6. Value band dimension/attribute.
7. Hot-swappable dimensions or custom dimension groups (an outrigger with one column per grouping).
8. Smart key: keep it as the natural key, split the parts into attributes (country, product, size, label), use a surrogate PK.
9. Add a SOR (source system) column; SOR + natural key is the alternate key; a surrogate key is the PK.

## Exercise 11

1. After the move:
   - a) Type 0: unchanged (7, Ida Hansen, Aalborg, Silver).
   - b) Type 1: (7, Ida Hansen, **Aarhus**, Silver); Aalborg is gone.
   - c) Type 2:

| customer_key | customer_durable_key | name | city | segment | effective_date | ineffective_date | current_indicator |
|---|---|---|---|---|---|---|---|
| 7 | 7 | Ida Hansen | Aalborg | Silver | 2024-01-01 | 2026-06-01 | false |
| 12 | 7 | Ida Hansen | Aarhus | Silver | 2026-06-01 | 9999-12-31 | true |

   (12 = the next free surrogate key.)

   - d) Type 3: (7, Ida Hansen, current_city **Aarhus**, previous_city **Aalborg**, Silver), optionally with the date the current city became effective.
2. a) type 1 · b) type 2 · c) type 0 · d) type 3 · e) type 4 (mini-dimension, possibly banded).
3. The durable key repeats. The fact table's FK points to the surrogate key (`customer_key`) of the version.

## Exercise 12

1. As was:

```
select c.city, sum(f.amount) as revenue
from fact_sales f
join dim_customer c on f.customer_key = c.customer_key
group by c.city;
```

Aalborg 300 (200 + 100) · Aarhus 300 · Odense 200.

2. As is:

```
select cur.city, sum(f.amount) as revenue
from fact_sales f
join dim_customer v   on f.customer_key = v.customer_key
join dim_customer cur on cur.customer_durable_key = v.customer_durable_key
                     and cur.current_indicator
group by cur.city;
```

Aarhus 600 · Odense 200.

3. Aarhus 600 · Odense 200 (the same as "as is"). With type 1 Ida has one row, overwritten with Aarhus, so all her sales, also the 300 from before the move, count for Aarhus and Aalborg disappears. Type 2 keeps the old row, so the sales before 1 June still point to Aalborg.
4. `customer_key` 3, the current row: `where customer_durable_key = 1 and current_indicator`.
5. `customer_key` 1, the version valid on 2026-05-30:

```
select customer_key from dim_customer
where customer_durable_key = 1
  and date '2026-05-30' >= effective_date
  and date '2026-05-30' <  ineffective_date;
```

## Exercise 13

1. 3 × 3 = **9** rows, whatever the number of customers (one row per combination of bands).
2. In the **fact table**: each sale holds the profile key valid on the day of the sale (Silver/High in March, Gold/High in October). The mini-dimension only lists the combinations.
3. A `customer_profile_key` (FK to the mini-dimension) in `dim_customer`, pointing to the **current** profile. In October it is overwritten (type 1) with the key of Gold/High.
4. As is: `customer_durable_key` → the type 1 current table. As was: `customer_key` → the type 2 history table.
5. The exact values (a credit score of 712 becomes "High"): you can't analyse finer than the bands or re-band later.

## Exercise 14

1. Bus matrix:

| Process (grain) | Date | Member | Center | Plan | Class | Product | Employee |
|---|---|---|---|---|---|---|---|
| Sign-ups (one row per new membership) | X | X | X | X | | | X |
| Check-ins (one row per check-in) | X | X | X | | | | |
| Class bookings (one row per booking) | X | X | X | | X | | X (instructor) |
| Membership snapshot (member × month) | X | X | X | X | | | |
| Shop sales (one product on one receipt) | X | X | X | | | X | X (cashier) |

   Reasonable variations are fine (e.g. plan on check-ins), as long as each X is single-valued at the grain. Shop sales to non-members point to an "unknown member" row.
2. Date, member and center. If they are the same tables (conformed), a center or a member means the same in every process, so results can be compared and combined.
3. Joined directly, every check-in of a member on a day meets every shop sale of that member on that day, so rows multiply and the sums come out too high. Instead: sum each fact table separately per center and month (through `dim_center` and `dim_date`), then join the two **results** on center and month (drill across).

## Exercise 15

**1. Four steps**
- Process: sales at the shops' tills.
- Grain: one product on one receipt (one receipt line).
- Dimensions: date, product (title, category), shop (name, city; SCD type 2). Receipt number: degenerate dimension in the fact table.
- Facts: quantity (additive), unit price (nonadditive), sales amount = quantity × unit price (additive).

**2. Star schema**

```
create schema if not exists ex_dm;

create table ex_dm.dim_date (
    date_key  int primary key,
    full_date date not null unique,
    weekday   text not null,
    month     int  not null,
    year      int  not null
);

insert into ex_dm.dim_date
select to_char(d, 'YYYYMMDD')::int, d, to_char(d, 'FMDay'),
       extract(month from d), extract(year from d)
from generate_series('2027-02-01'::date, '2027-03-31'::date, interval '1 day') as d;

create table ex_dm.dim_product (
    product_key serial primary key,
    title       text not null,
    category    text not null
);

insert into ex_dm.dim_product (title, category)
values ('Dune', 'Fiction'), ('Bookmark', 'Accessories'), ('SQL Basics', 'Non-fiction');

create table ex_dm.dim_shop (
    shop_key          serial primary key,
    shop_durable_key  int  not null,
    shop_name         text not null,
    city              text not null,
    effective_date    date not null,
    ineffective_date  date not null default '9999-12-31',
    current_indicator boolean not null default true
);

insert into ex_dm.dim_shop (shop_durable_key, shop_name, city, effective_date)
values (1, 'PageTurn Center',  'Aarhus C',  '2027-01-01'),
       (2, 'PageTurn Harbour', 'Aalborg C', '2027-01-01'),
       (3, 'PageTurn Station', 'Odense C',  '2027-01-01');

create table ex_dm.fact_sales (
    receipt_number text not null,
    date_key       int  not null references ex_dm.dim_date(date_key),
    shop_key       int  not null references ex_dm.dim_shop(shop_key),
    product_key    int  not null references ex_dm.dim_product(product_key),
    quantity       int  not null,
    unit_price     numeric(10,2) not null,
    sales_amount   numeric(10,2) not null,
    primary key (receipt_number, product_key)
);

insert into ex_dm.fact_sales values
    ('R501', 20270210, 1, 1, 1, 120, 120),
    ('R501', 20270210, 1, 2, 2,  15,  30),
    ('R502', 20270211, 2, 1, 2, 120, 240),
    ('R503', 20270211, 3, 3, 1, 250, 250),
    ('R504', 20270220, 2, 2, 4,  15,  60);
```

The shops' effective date (2027-01-01) is an assumption: any date before the first sale works.

**3. The move (SCD type 2)**

```
update ex_dm.dim_shop
set ineffective_date = '2027-03-01', current_indicator = false
where shop_durable_key = 2 and current_indicator;

insert into ex_dm.dim_shop (shop_durable_key, shop_name, city, effective_date)
values (2, 'PageTurn Harbour', 'Nørresundby', '2027-03-01');
```

The shop dimension now has 4 rows: Harbour twice (key 2 Aalborg C, closed; key 4 Nørresundby, current).

**4. New sale + revenue per city "as was"**

```
insert into ex_dm.fact_sales
select 'R505', 20270305, s.shop_key, p.product_key, 1, 250, 250
from ex_dm.dim_shop s, ex_dm.dim_product p
where s.shop_durable_key = 2 and s.current_indicator
  and p.title = 'SQL Basics';

select s.city, sum(f.sales_amount) as revenue
from ex_dm.fact_sales f
join ex_dm.dim_shop s on f.shop_key = s.shop_key
group by s.city
order by s.city;
```

| city | revenue |
|---|---|
| Aalborg C | 300.00 |
| Aarhus C | 150.00 |
| Nørresundby | 250.00 |
| Odense C | 250.00 |

**5. "As is"**

```
select cur.city, sum(f.sales_amount) as revenue
from ex_dm.fact_sales f
join ex_dm.dim_shop v   on f.shop_key = v.shop_key
join ex_dm.dim_shop cur on cur.shop_durable_key = v.shop_durable_key
                       and cur.current_indicator
group by cur.city
order by cur.city;
```

Aarhus C 150 · Nørresundby 550 · Odense C 250.

**6. SCD type 1**: the move would overwrite the city in Harbour's only row. R502 and R504 point to that row too, so their 300 DKK would count for Nørresundby (550 in total) and Aalborg C would disappear from the result, although the shop was in Aalborg C when they were sold. With type 2 they keep pointing to the old version.
