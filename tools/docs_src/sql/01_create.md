# 2 · Create: schemas, tables, constraints, inserts

## Schema and table

```
create schema if not exists bi;           -- a folder of tables, views, functions

create table bi.department (
    department_code     serial primary key,          -- auto-numbered 1, 2, 3 …
    department_name     varchar(255) not null,
    department_location varchar(255),
    last_update         timestamp(0) default current_timestamp(0)
);

drop table bi.department;                 -- remove (children first, or add cascade)
drop table if exists bi.department cascade;
drop schema if exists bi cascade;         -- removes the schema and everything in it
```

## Data types

| Type | Holds | Notes |
|---|---|---|
| `text` | Text of any length | Most flexible |
| `varchar(n)` | Text up to n characters | Longer → error *value too long* |
| `char(n)` | Exactly n characters | Padded with spaces |
| `smallint` / `integer` (`int`) / `bigint` | Whole numbers | int: ±2.1 billion |
| `serial` | Auto-incrementing integer | Insert `default` (or leave the column out) |
| `numeric(p, s)` = `decimal(p, s)` | Exact decimals: p digits in total, s after the point | `numeric(6,2)`: 1001.32 ok, 10011.32 error, 100.325 → 100.33. Use for money |
| `date` | `'2026-12-17'` | Always `YYYY-MM-DD` in quotes |
| `timestamp` / `timestamp(0)` | `'2026-12-17 09:00:00'` | `(0)` = whole seconds |
| `boolean` | true / false / null | Also accepts `'1'`/`'0'`, `'yes'`/`'no'`, `'t'`/`'f'` |

## Constraints

| Constraint | Meaning | Syntax (in the column, or as a line at the end) |
|---|---|---|
| Primary key | Unique and not null; one per table | `id serial primary key` · `constraint pk_x primary key (a, b)` |
| Composite PK | Unique across the columns together | `constraint pk_student_course primary key (student_number, course_id)` |
| Foreign key | Value must exist in the referenced column (or be NULL) | `constraint fk_dept foreign key (department_code) references bi.department (department_code)` · short: `department_code int references bi.department(department_code)` |
| Not null | A value is required | `name varchar(100) not null` |
| Unique | No duplicates (alternate key); NULL still allowed, several times | `constraint ak_username unique (username)` |
| Check | A true/false rule; NULL passes | `price numeric constraint positive_price check (price >= 0)` |
| Default | Value used when none is given | `created date default current_date` |

Name constraints (`constraint fk_…`) so the error message says which rule broke.

## Relationships in SQL (lecture 9)

| Relationship | How | Example |
|---|---|---|
| Identifying | Parent PK is **part of** the child PK | `student_course` PK (student_number, course_id), both FKs |
| Non-identifying mandatory | FK not in the child PK, `not null` | `sales_order.student_id int not null references …` |
| Non-identifying optional | FK not in the PK, NULL allowed | `student.department_code int references …` |
| One-to-one | FK that is also the PK (or unique) | `employee_contact.employee_id integer primary key references employee(id)` |
| Many-to-many | A **junction table** with two FKs and a composite PK | below |

```
create table bi.books   (id serial primary key, title varchar(250));
create table bi.authors (id serial primary key, name  varchar(250));

create table bi.books_authors (                 -- junction table
    book_id   int,
    author_id int,
    constraint pk_books_authors primary key (book_id, author_id),
    constraint fk_book   foreign key (book_id)   references bi.books (id),
    constraint fk_author foreign key (author_id) references bi.authors (id)
);
```

## Insert

```
-- All columns, in table order; default = next serial value
insert into bi.department
values (default, 'Computer Science', 'Aarhus C'),
       (default, 'Law', 'Aarhus C');          -- last_update left out → its default

-- Named columns (safer): serial and defaulted columns can be left out
insert into bi.department (department_name, department_location)
values ('Medicine', 'Aarhus C');

-- Rows from a query
insert into bi.dept_copy (name)
select department_name from bi.department where department_location = 'Aarhus C';
```

- Text and dates in single quotes; numbers without. NULL without quotes.
- If you insert your own numbers into a `serial` column, the sequence doesn't know: the next `default` collides (*duplicate key*). Either always use `default`, or never.

## Change a table (not in the lectures, but useful)

```
alter table bi.department add column phone varchar(20);
alter table bi.department drop column phone;
alter table bi.student add constraint fk_dept
    foreign key (department_code) references bi.department (department_code);
alter table bi.department rename to dept;
```

## See it in DBeaver

- Table structure: double-click the table → *Properties*: *Columns* (types, not null, defaults), *Constraints*, *Foreign Keys*.
- ER diagram: right-click the schema → *View Diagram*. A FK shows as a line with a black dot at the child; a dashed line = non-identifying.
- New tables don't show? Right-click the schema → *Refresh* (F5).
