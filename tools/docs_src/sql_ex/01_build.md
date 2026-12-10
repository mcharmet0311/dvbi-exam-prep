# 1 · Build the database

## Exercise 1 · Create the DiceDen tables (core, 25 min)

Open a new SQL script on your Postgres connection in DBeaver. Run this part as given:

```
create schema ex_sql;

create table ex_sql.customer (
    customer_id serial primary key,
    name        varchar(100) not null,
    city        varchar(100),
    signup_date date not null
);

create table ex_sql.product (
    product_id   serial primary key,
    product_name varchar(100) not null,
    category     varchar(50)  not null,
    price        numeric(8,2) not null,
    constraint ak_product_name unique (product_name),
    constraint positive_price  check (price >= 0)
);
```

Now **write the two other tables yourself** from this description:

- a) `ex_sql.orders`: `order_id` is an integer **primary key**, not a serial (it's the receipt number from the till). `customer_id` is required and must refer to a customer. `order_date` is a date, required, and gets **today's date** if no date is given. `channel` is text of at most 10 characters, required, and can only be `'shop'` or `'web'`.
- b) `ex_sql.order_line`: one row per product on an order. `order_id` and `product_id` together form the primary key, and each refers to its table. `quantity` is a required integer above 0. `unit_price` is the price paid per item, required, at least 0, with 2 decimals.
- c) Give every constraint a name (`constraint pk_…`, `fk_…`, `chk_…`).

Then insert the data (copy as given):

```
insert into ex_sql.customer (name, city, signup_date)
values ('Ane',     'Aarhus',  '2025-03-01'),
       ('Bo',      'Odense',  '2025-06-15'),
       ('Cecilie', 'Aarhus',  '2026-01-10'),
       ('David',   null,      '2026-02-20'),
       ('Emil',    'Aalborg', '2026-05-05');

insert into ex_sql.product (product_name, category, price)
values ('Catan',        'Board game', 300),
       ('Azul',         'Board game', 250),
       ('Dixit',        'Card game',  200),
       ('Dice set',     'Accessory',   50),
       ('Card sleeves', 'Accessory',   40);

insert into ex_sql.orders (order_id, customer_id, order_date, channel)
values (101, 1, '2026-09-03', 'shop'),
       (102, 2, '2026-09-10', 'web'),
       (103, 1, '2026-10-01', 'web'),
       (104, 3, '2026-10-15', 'shop'),
       (105, 4, '2026-11-02', 'web'),
       (106, 3, '2026-11-20', 'web');

insert into ex_sql.order_line (order_id, product_id, quantity, unit_price)
values (101, 1, 1, 300), (101, 4, 2, 50),
       (102, 2, 1, 250),
       (103, 3, 2, 200), (103, 4, 1, 50),
       (104, 1, 1, 300), (104, 2, 1, 250),
       (105, 4, 4, 45),
       (106, 3, 1, 200);
```

- d) Refresh the schema (F5) and open its ER diagram. Which relationships are identifying, which non-identifying? Mandatory or optional?
- e) Why does `order_line` store a `unit_price` when `product` already has a price? (Look at order 105.)
- f) Check: `select count(*) from ex_sql.order_line;` gives 9.

## Exercise 2 · Constraints in action (core, 15 min)

For each statement, **first write down** whether it works, and if not, which constraint stops it. Then run it and compare. (Run them one by one with Ctrl+Enter.)

```
-- a
insert into ex_sql.product (product_name, category, price)
values ('Catan', 'Board game', 320);
-- b
insert into ex_sql.product (product_name, category, price)
values ('Chess', 'Board game', -10);
-- c
insert into ex_sql.orders values (107, 9, '2026-12-01', 'shop');
-- d
insert into ex_sql.orders values (107, 5, '2026-12-01', 'phone');
-- e
insert into ex_sql.order_line values (101, 1, 1, 300);
-- f
delete from ex_sql.customer where customer_id = 2;
-- g
insert into ex_sql.orders (order_id, customer_id, channel) values (107, 5, 'web');
-- h
insert into ex_sql.customer (name, city) values ('Frida', 'Vejle');
```

- i) **Important:** one of them worked and added a row that the later exercises don't expect. Find it, check what it inserted, and delete it again before you go on. (Answer: chapter 6, exercise 2. If you skip this, the results of exercises 4, 6 and 7 won't match the answers.)
- j) Run `insert into ex_sql.product (product_name, category, price) values ('Chess', 'Board game', 150);` once. Which `product_id` does it get, and why not 6? (Hint: b.) Then delete Chess again.
