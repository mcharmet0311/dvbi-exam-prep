# 4 · Joins and views

## The four joins

| Join | Keeps | Missing side |
|---|---|---|
| `inner join` (or `join`) | Only rows with a match in both tables | Rows without a match disappear |
| `left join` | **All** rows of the left (first) table | Right columns NULL |
| `right join` | All rows of the right table | Left columns NULL. Same as swapping the tables in a left join |
| `full join` | All rows of both | NULL on whichever side is missing |

```
select s.student_name, sc.accepted
from bi.student as s
inner join bi.student_course sc
    on s.student_number = sc.student_number;
```

- Give every table an alias and prefix every column (`s.`, `sc.`). Otherwise a column in both tables gives *column reference is ambiguous*.
- The `on` condition pairs FK = PK. Forgetting `on` (or a wrong one) multiplies rows.

## Several tables

Chain the joins; each `on` links the new table to one already in the query:

```
select s.student_name, c.course_name, sc.accepted
from bi.student s
inner join bi.student_course sc on s.student_number = sc.student_number
inner join bi.course c          on sc.course_id = c.course_id;
```

A fact table with its dimensions works the same way:

```
select dd.dayname, sum(f.unitprice * f.salesquantity) as "Total sales"
from dim_mod.fact_onlinesales f
inner join dim_mod.dimdate dd on f.datekey_fk = dd.datenum_pk
group by dd.dayname
order by "Total sales" desc;
```

## Left join for "also those with none"

```
-- rentals per customer, customers without rentals get 0
select c.customer_id, c.first_name, count(r.rental_id) as number_rentals
from public.customer c
left join public.rental r on c.customer_id = r.customer_id
group by c.customer_id, c.first_name
order by number_rentals desc;

-- only those with none (anti-join)
select c.*
from public.customer c
left join public.rental r on c.customer_id = r.customer_id
where r.rental_id is null;
```

- Count a column of the **right** table: `count(c.customer_id)` would give 1 for a customer with no rentals.
- In a chain of left joins, keep **all** of them `left`. One `inner join` after a left join removes the NULL rows again.
- A condition on the right table in `where` (`where r.staff_id = 1`) also removes the NULL rows. Put it in `on` instead if the rows without a match must stay: `left join rental r on c.customer_id = r.customer_id and r.staff_id = 1`.

## Full join

```
select d.department_name, s.student_name
from bi.department_1 d
full join bi.student_1 s on d.department_code = s.department_code;
-- departments without students AND students without a department both appear
```

## Role-playing: the same table twice

```
select f.flight_no, dep.full_date as departure, arr.weekday as arrival_weekday
from fact_flights f
join dim_date dep on f.departure_date_key = dep.date_key
join dim_date arr on f.arrival_date_key   = arr.date_key;
```

## Views

A view stores a **query**, not data. Each `select` from it runs the query again, so it always shows the current data of the base tables.

```
create view bi.vw_students_course_major as
select c.course_major, count(sc.student_number) as "Students applied"
from bi.course c
left join bi.student_course sc on c.course_id = sc.course_id
group by c.course_major;

select * from bi.vw_students_course_major;      -- use it like a table

create or replace view bi.vw_department as …;   -- change it (same columns)
drop view bi.vw_department;                     -- remove (to rename/drop columns)

-- column names in a list instead of aliases
create view bi.vw_department ("Name of department", "Location of department") as
select department_name, department_location from bi.department;
```

Why views: store a complex query once, hide columns from some users (e.g. pay), hide the complexity of the joins. In DBeaver a view appears in the ER diagram (no relationships) and under *Views*; its SQL is under *Properties → Source*.
