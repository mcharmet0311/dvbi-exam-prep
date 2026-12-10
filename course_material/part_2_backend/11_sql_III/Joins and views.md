# Joins and views

_Source: Joins and views.html — 39 slides_

## 1. Joins and views

## 2. Overview

1. Dimensional model
2. Inner joins
3. Left and right joins
4. Full joins
5. Views
6. Exercises

## 3. Introduction I

- Up until now, tables have existed rather independently of each other
- Today you will learn how you can merge (join) these tables together to form new tables
- Joining tables is an essential skill when using SQL
- We will go through these types of joins
  - Inner joins
  - Left and right joins
  - Full joins

## 4. Introduction II

- In the slides covering *inner join* we will also see some generic features that can/should be used for the other joins:
  - The use of aliases for tables
  - The use of aliases for columns
  - The possibility to make multiple joins in one query
  - The possibility to only return a subset of the columns in the return table
- We can also supplement a join query with some of the clauses we learned in the SQL I lecture (e.g. *where* or *group by*)

## 5. The tables for today (1/2)

Run these statements in your own database: copy them into a SQL editor and run them as a script with Alt+X. They create the tables of the examples and the exercises in your *bi* schema, and delete old tables with the same names, e.g. from exercise 8 in SQL in practice II.

```sql
create schema if not exists bi;

-- Delete the tables if they already exist
drop view if exists bi.vw_dimcurrency;
drop table if exists bi.left_table cascade;
drop table if exists bi.right_table cascade;
drop table if exists bi.Student_course cascade;
drop table if exists bi.Student cascade;
drop table if exists bi.Department cascade;
drop table if exists bi.Course cascade;
drop table if exists bi.Student_1 cascade;
drop table if exists bi.Department_1 cascade;

-- Left and right table
create table bi.left_table(ID integer, val varchar(10));
insert into bi.left_table
    values (1, 'L1'), (2, 'L2'), (3, 'L3'), (4, 'L4');

create table bi.right_table(ID integer, val varchar(10));
insert into bi.right_table
    values (5, 'R1'), (3, 'R2'), (6, 'R3'), (1, 'R4');

-- Department table
create table bi.Department (
    department_code serial primary key,
    department_name varchar(255),
    department_location varchar(255)
);
insert into bi.Department
    values (default, 'Computer Science', 'Aarhus C')
          ,(default, 'Economics and Business Economics', 'Aarhus V')
          ,(default, 'Law', 'Aarhus C')
          ,(default, 'Medicine', 'Aarhus C');

-- Student table
create table bi.Student (
    student_number serial primary key,
    student_name varchar(255),
    department_code integer,
    constraint FK_department_code foreign key(department_code)
    references bi.Department (department_code)
);
insert into bi.Student
    values (default, 'Birgit', 2)
          ,(default, 'Anders', 1)
          ,(default, 'Pia', 3)
          ,(default, 'Henrik', 3);
```

## 6. The tables for today (2/2)

Then run these statements the same way (they refer to *bi.Student*, so they come second).

```sql
-- Course table
create table bi.Course(
    course_id serial primary key,
    course_name varchar(250),
    course_major varchar(250)
);
insert into bi.Course
    values (default, 'Programming I', 'BSc in Computer Science')
          ,(default, 'Principles of Economics', 'BSc in Economics')
          ,(default, 'Distributed systems', 'BSc in Computer Science')
          ,(default, 'Animal Law', 'BSc in Law')
          ,(default, 'Biochemistry', 'BSc in Medicine');

-- Student course table
create table bi.Student_course(
    student_number integer,
    course_id integer,
    accepted varchar(50),
    constraint PK_student_course primary key (student_number, course_id),
    constraint FK_student_number foreign key (student_number)
    references bi.Student (student_number),
    constraint FK_course_id foreign key (course_id)
    references bi.Course (course_id)
);
insert into bi.Student_course
    values (1, 2, 'Accepted')
          ,(1, 3, 'Not accepted')
          ,(2, 1, 'Accepted')
          ,(3, 4, 'Accepted')
          ,(3, 3, 'Awaiting')
          ,(4, 2, 'Not accepted');

-- Department and student tables for the full join
create table bi.Department_1 (
    department_code serial primary key,
    department_name varchar(255),
    department_location varchar(255)
);
insert into bi.Department_1
    values (default, 'Computer Science', 'Aarhus C')
          ,(default, 'Economics and Business Economics', 'Aarhus V')
          ,(default, 'Law', 'Aarhus C')
          ,(default, 'Medicine', 'Aarhus C');

create table bi.Student_1 (
    student_number serial primary key,
    student_name varchar(255),
    department_code integer,
    constraint FK_department1_code foreign key(department_code)
    references bi.Department_1 (department_code)
);
insert into bi.Student_1
    values (default, 'Birgit', 2)
          ,(default, 'Anders', 1)
          ,(default, 'Pia', 3)
          ,(default, 'Henrik', 3)
          ,(default, 'Per', NULL);
```

## 7. The dimensional model dim_mod

- I have created a dimensional model (as a star schema) in each of your databases
- You can find it in the new schema called *dim_mod*
- It will be used in the lectures and you will use it in relation to the exercises

## 8. The dimensional model dim_mod

![ER diagram of the star schema dim_mod: the fact table fact_onlinesales has the composite primary key datekey_fk, storekey_fk, productkey_fk, customerkey_fk and currencykey_fk, and the measures salesquantity, unitprice and unitpricelocal. Each key references a dimension: dimdate (datenum_pk; date, year, quarter, month, week and day numbers and names), dimstore (storekey_pk; name and location), dimproduct (productkey_pk; name, color, listprice, size, weight, productcategoryid), dimcustomers (customerkey_pk; gender, title, first and last name, location) and dimcurrency (currencykey_pk; name, abrv, country)](Joins and views_img/s08_1.svg)

## 9. Inner Join - principle

- We join the tables based on the *id* columns
- Only rows that contain matching values in the id columns are retained

Left table

| id | val |
|---|---|
| 1 | L1 |
| 2 | L2 |
| 3 | L3 |
| 4 | L4 |

Right table

| id | val |
|---|---|
| 5 | R1 |
| 3 | R2 |
| 6 | R3 |
| 1 | R4 |

INNER JOIN

| L_id | L_val | R_id | R_val |
|---|---|---|---|
| 1 | L1 | 1 | R4 |
| 3 | L3 | 3 | R2 |

```sql
select *
from bi.left_table lt
inner join bi.right_table rt
on lt.ID = rt.ID;
```

![Venn diagram of the left and the right table: only the overlap is filled](Joins and views_img/s09_2.svg)

## 10. Inner Join - query

Tables

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

bi.Department

|  | student_number | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.Student

SQL query

```sql
select *
from bi.Student as s
inner join
bi.Department as d
on s.department_code = d.department_code;
```

`s` and `d`: aliases (short names) for the tables

`s.department_code`: the column *department_code* from the *Student* table

`d.department_code`: the column *department_code* from the *Department* table

Result

|  | student_number | student_name | department_code | department_code | department_name | department_location |
|---|---|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2 | Economics and Business Economics | Aarhus V |
| 2 | 2 | Anders | 1 | 1 | Computer Science | Aarhus C |
| 3 | 3 | Pia | 3 | 3 | Law | Aarhus C |
| 4 | 4 | Henrik | 3 | 3 | Law | Aarhus C |

## 11. Inner Join - Alias I

- By using the aliases of the tables we can specify which columns to select

SQL query

```sql
select s.student_name, d.department_name, d.department_location
from bi.Student as s
inner join
bi.Department as d
on s.department_code = d.department_code;
```

`s.student_name`: the *student_name* column from the *Student* table

`d.department_location`: the *department_location* column from the *Department* table

Result

|  | student_name | department_name | department_location |
|---|---|---|---|
| 1 | Birgit | Economics and Business Economics | Aarhus V |
| 2 | Anders | Computer Science | Aarhus C |
| 3 | Pia | Law | Aarhus C |
| 4 | Henrik | Law | Aarhus C |

## 12. Inner Join - Alias II

- We can also use aliases for the columns
- Notice how the result table has changed column names

SQL query

```sql
select s.student_name as student,
       d.department_name as department,
       d.department_location as location
from bi.Student as s
inner join
bi.Department as d
on s.department_code = d.department_code;
```

`as student`, `as department` and `as location`: aliases for the columns

Result

|  | student | department | location |
|---|---|---|---|
| 1 | Birgit | Economics and Business Economics | Aarhus V |
| 2 | Anders | Computer Science | Aarhus C |
| 3 | Pia | Law | Aarhus C |
| 4 | Henrik | Law | Aarhus C |

## 13. Inner Join - multiple tables

- We can join more than two tables in one query

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

bi.Department

|  | student_number | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.Student

|  | student_number | course_id | accepted |
|---|---|---|---|
| 1 | 1 | 2 | Accepted |
| 2 | 1 | 3 | Not accepted |
| 3 | 2 | 1 | Accepted |
| 4 | 3 | 4 | Accepted |
| 5 | 3 | 3 | Awaiting |
| 6 | 4 | 2 | Not accepted |

bi.Student_course

SQL query

```sql
select s.student_name as student,
       d.department_name as department,
       s.student_number,
       sc.course_id
from bi.Student as s
inner join
bi.Department as d
on s.department_code = d.department_code
inner join
bi.Student_course sc
on s.student_number = sc.student_number;
```

The second *inner join* also joins the *Student_course* table

Result

|  | student | department | student_number | course_id |
|---|---|---|---|---|
| 1 | Birgit | Economics and Business Economics | 1 | 2 |
| 2 | Birgit | Economics and Business Economics | 1 | 3 |
| 3 | Anders | Computer Science | 2 | 1 |
| 4 | Pia | Law | 3 | 4 |
| 5 | Pia | Law | 3 | 3 |
| 6 | Henrik | Law | 4 | 2 |

## 14. Inner Join - exercise I

[interactive widget (name=inner-join-1, Exercise: drag rows of bi.Customer and bi.Orders into the result of an inner join): Joins and views_widgets/widget1.html]

## 15. Inner Join - exercise II

[interactive widget (name=inner-join-2, Exercise: one more inner join, to bi.Product: choose the column names and the missing values of the result): Joins and views_widgets/widget1.html]

## 16. Inner Join - exercise III

[interactive widget (name=inner-join-3, Exercise: fill in the blanks of a query with an inner join, so that it gives the result shown): Joins and views_widgets/widget1.html]

## 17. Left Join

- We can think of a left join as the left table reaching out to the right table
- We keep all the information from the left table. Where we do not have matches on the id columns, *null* values will be inserted as the right table’s values

Left table

| id | val |
|---|---|
| 1 | L1 |
| 2 | L2 |
| 3 | L3 |
| 4 | L4 |

Right table

| id | val |
|---|---|
| 5 | R1 |
| 3 | R2 |
| 6 | R3 |
| 1 | R4 |

LEFT JOIN

| L_id | L_val | R_id | R_val |
|---|---|---|---|
| 1 | L1 | 1 | R4 |
| 2 | L2 |  |  |
| 3 | L3 | 3 | R2 |
| 4 | L4 |  |  |

```sql
select *
from bi.left_table lt
left join bi.right_table rt
on lt.ID = rt.ID;
```

![Venn diagram of the left and the right table: the whole left table is filled, including the overlap](Joins and views_img/s17_3.svg)

## 18. Left Join - example

Tables

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

bi.Department

|  | student_number | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.Student

SQL query

```sql
select d.department_code, d.department_name, s.student_name
from bi.Department d
left join bi.Student s
on d.department_code = s.department_code;
```

Result

|  | department_code | department_name | student_name |
|---|---|---|---|
| 1 | 2 | Economics and Business Economics | Birgit |
| 2 | 1 | Computer Science | Anders |
| 3 | 3 | Law | Pia |
| 4 | 3 | Law | Henrik |
| 5 | 4 | Medicine | NULL |

The *Law* department appears twice, because two students have a match on the *department_code*

No student is associated with the *Medicine* department, so its *student_name* is *null*

## 19. Right Join

- The principle is the same as for the left join
- We keep all the information from the right table. Where we do not have matches on the id columns, *null* values will be inserted as the left table’s values

Left table

| id | val |
|---|---|
| 1 | L1 |
| 2 | L2 |
| 3 | L3 |
| 4 | L4 |

Right table

| id | val |
|---|---|
| 5 | R1 |
| 3 | R2 |
| 6 | R3 |
| 1 | R4 |

RIGHT JOIN

| L_id | L_val | R_id | R_val |
|---|---|---|---|
| 1 | L1 | 1 | R4 |
| 3 | L3 | 3 | R2 |
|  |  | 5 | R1 |
|  |  | 6 | R3 |

```sql
select *
from bi.left_table lt
right join bi.right_table rt
on lt.ID = rt.ID;
```

![Venn diagram of the left and the right table: the whole right table is filled, including the overlap](Joins and views_img/s19_4.svg)

## 20. Right Join - example

Tables

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

bi.Department

|  | student_number | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.Student

SQL query

```sql
select d.department_code, d.department_name, s.student_name
from bi.Department d
right join bi.Student s
on d.department_code = s.department_code;
```

Result

|  | department_code | department_name | student_name |
|---|---|---|---|
| 1 | 2 | Economics and Business Economics | Birgit |
| 2 | 1 | Computer Science | Anders |
| 3 | 3 | Law | Pia |
| 4 | 3 | Law | Henrik |

The *Law* department appears twice, because two students have a match on the *department_code*

In contrast to the left join, the *Medicine* department does not appear in the result, because no student is associated with it (check the values in *department_code* in the *Student* table)

## 21. Left Join - exercise

[interactive widget (name=left-join, Exercise: choose the missing values of a left join, some of them NULL): Joins and views_widgets/widget1.html]

## 22. Right Join - exercise

[interactive widget (name=right-join, Exercise: the same query with right join: choose the missing values, some of them NULL): Joins and views_widgets/widget1.html]

## 23. Full Join

- We join on matching pairs in the *id* columns, but still retain rows that do not have matches. Where we do not have matches on the id columns, *null* values will be inserted

Left table

| id | val |
|---|---|
| 1 | L1 |
| 2 | L2 |
| 3 | L3 |
| 4 | L4 |

Right table

| id | val |
|---|---|
| 5 | R1 |
| 3 | R2 |
| 6 | R3 |
| 1 | R4 |

FULL JOIN

| L_id | L_val | R_id | R_val |
|---|---|---|---|
| 1 | L1 | 1 | R4 |
| 2 | L2 |  |  |
| 3 | L3 | 3 | R2 |
| 4 | L4 |  |  |
|  |  | 5 | R1 |
|  |  | 6 | R3 |

```sql
select *
from bi.left_table lt
full join bi.right_table rt
on lt.ID = rt.ID;
```

![Venn diagram of the left and the right table: both tables are filled](Joins and views_img/s23_5.svg)

## 24. Full Join - example

Tables

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

bi.Department_1

|  | student_number | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |
| 5 | 5 | Per | NULL |

bi.Student_1

We have a student without a *department_code*

SQL query

```sql
select s.student_name, d.department_name, d.department_location
from bi.Department_1 d
full join bi.Student_1 s
on d.department_code = s.department_code;
```

Result

|  | student_name | department_name | department_location |
|---|---|---|---|
| 1 | Birgit | Economics and Business Economics | Aarhus V |
| 2 | Anders | Computer Science | Aarhus C |
| 3 | Pia | Law | Aarhus C |
| 4 | Henrik | Law | Aarhus C |
| 5 | Per | NULL | NULL |
| 6 | NULL | Medicine | Aarhus C |

*student_name* is *null* in the last row, because no student is associated with the *Medicine* department

*department_name* and *department_location* are *null* for Per, because Per is not associated with any of the departments in the *Department_1* table

## 25. Views

- Persistent base tables: Hold the actual SQL data
- Derived tables: The results you see after a query
- View: The view definition is stored as a database object, but no data is stored in association with the view
- Advantages of views
  - Can store complex queries
  - Instead of recreating queries - invoke the view
  - Handy way to restrict information available to users (e.g. not displaying pay rate information to some users)
  - Hide the complexity of the database and only display the information the user requested
  - Views are automatically updated when the persistent base tables are updated

## 26. Creating a View

A view of a table in the same schema

```sql
create view bi.vw_Department as
select *
from bi.Department;
```

`bi.vw_Department`: the schema and the name of the view

`as`: the keyword before the query expression

`select * from bi.Department`: the query expression (the view definition)

A view of a table in another schema

```sql
create view bi.vw_dimcurrency as
select *
from dim_mod.dimcurrency;
```

Creates a view in the *bi* schema using a table from the *dim_mod* schema

## 27. View in schema

Views appear in the ER diagram

![ER diagram of the bi schema: the tables department, student, student_course and course with their relations, and below them the views vw_department (department_code, department_name, department_location) and vw_dimcurrency (currencykey_pk, name, abrv, country), which have a view icon and no relations](Joins and views_img/s27_6.svg)

How the view is created

```sql
-- bi.vw_department source

CREATE OR REPLACE VIEW bi.vw_department
AS SELECT department.department_code,
    department.department_name,
    department.department_location
   FROM bi.department;
```

In DBeaver: open the view, and look at *Source* in its *Properties*

## 28. Updating base table

The view before

```sql
select * from bi.vw_department;
```

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

Insert a new value into the base table

```sql
insert into bi.Department
    values (default, 'History', 'Aarhus C');
```

Notice that the view itself is not changed

The view automatically runs the underlying query again

```sql
select * from bi.vw_department;
```

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |
| 5 | 5 | History | Aarhus C |

Delete the row againBefore the next slides The next slides and the exercises expect the four departments without *History*: delete it again

```sql
delete
from bi.Department
where department_code = 5;
```

## 29. Column names

Delete the view

```sql
drop view bi.vw_Department;
```

Give column names to the view: alternative I

```sql
create view bi.vw_Department as
select department_name as "Name of department",
       department_location as "Location of department"
from bi.Department;

select * from bi.vw_department;
```

Result

|  | Name of department | Location of department |
|---|---|---|
| 1 | Computer Science | Aarhus C |
| 2 | Economics and Business Economics | Aarhus V |
| 3 | Law | Aarhus C |
| 4 | Medicine | Aarhus C |

Alternative II

```sql
drop view bi.vw_Department;

create view bi.vw_Department
    ("Name of department", "Location of department") as
select department_name, department_location
from bi.Department;
```

The same view, with the column names in a list after its name

## 30. View students applied I

- Remember the tables registering students and courses (exercise 8 in SQL in practice II)

![ER diagram of four tables: department (primary key department_code; department_name, department_location), student (primary key student_number; student_name, department_code), student_course (primary key student_number and course_id; accepted) and course (primary key course_id; course_name, course_major), with the relations from student to department and from student_course to student and course](Joins and views_img/s30_7.svg)

- Assume you want to keep track of the number of students applying for different courses
- First: Build the query that gives the desired output
- Second: Save it as a view for easy access
- The desired output is

|  | student_applied | course_name |
|---|---|---|
| 1 | 1 | Animal Law |
| 2 | 1 | Programming I |
| 3 | 2 | Distributed systems |
| 4 | 2 | Principles of Economics |
| 5 | 0 | Biochemistry |

## 31. View students applied II

Tables

|  | student_number | course_id | accepted |
|---|---|---|---|
| 1 | 1 | 2 | Accepted |
| 2 | 1 | 3 | Not accepted |
| 3 | 2 | 1 | Accepted |
| 4 | 3 | 4 | Accepted |
| 5 | 3 | 3 | Awaiting |
| 6 | 4 | 2 | Not accepted |

bi.Student_course

|  | course_id | course_name | course_major |
|---|---|---|---|
| 1 | 1 | Programming I | BSc in Computer Science |
| 2 | 2 | Principles of Economics | BSc in Economics |
| 3 | 3 | Distributed systems | BSc in Computer Science |
| 4 | 4 | Animal Law | BSc in Law |
| 5 | 5 | Biochemistry | BSc in Medicine |

bi.Course

Step 1: build the query

```sql
select *
from bi.Course c
left join bi.Student_course sc
on sc.course_id = c.course_id;
```

Result

|  | course_id | course_name | course_major | student_number | course_id | accepted |
|---|---|---|---|---|---|---|
| 1 | 2 | Principles of Economics | BSc in Economics | 1 | 2 | Accepted |
| 2 | 3 | Distributed systems | BSc in Computer Science | 1 | 3 | Not accepted |
| 3 | 1 | Programming I | BSc in Computer Science | 2 | 1 | Accepted |
| 4 | 4 | Animal Law | BSc in Law | 3 | 4 | Accepted |
| 5 | 3 | Distributed systems | BSc in Computer Science | 3 | 3 | Awaiting |
| 6 | 2 | Principles of Economics | BSc in Economics | 4 | 2 | Not accepted |
| 7 | 5 | Biochemistry | BSc in Medicine | NULL | NULL | NULL |

## 32. View students applied III

Step 2: count the students and create the view

```sql
create view bi.vw_student_applied as
select count(sc.student_number) as student_applied, c.course_name
from bi.Course c
left join bi.Student_course sc
on sc.course_id = c.course_id
group by c.course_name;

select * from bi.vw_student_applied;
```

Result

|  | student_applied | course_name |
|---|---|---|
| 1 | 1 | Animal Law |
| 2 | 1 | Programming I |
| 3 | 2 | Distributed systems |
| 4 | 2 | Principles of Economics |
| 5 | 0 | Biochemistry |

## 33. Views - exercises

[interactive widget (name=views, Exercises: fill in the blanks of a statement that creates a view, and of a query that uses it): Joins and views_widgets/widget1.html]

## 34. Exercises I

![ER diagram of the tables department, student, student_course and course, as on the slide View students applied I](Joins and views_img/s34_8.svg)

1. Consider the tables given in the figure above. Make an inner join between *Student_course* and *Student*
2. Make the same inner join as in the previous exercise, but only select the columns *accepted* and *student_name*
3. Consider the tables given in the figure above. Make an inner join between *Student_course*, *Student* and *Course* but only select the columns *accepted*, *student_name* and *course_name*

## 35. Exercises II

![ER diagram of the tables department, student, student_course and course, as on the slide View students applied I](Joins and views_img/s35_9.svg)

1. Consider the tables given in the figure above. Make a view that gives the number of students who applied for the different course majors (i.e. replicate the table below)

|  | Students applied | course_major |
|---|---|---|
| 1 | 3 | BSc in Computer Science |
| 2 | 1 | BSc in Law |
| 3 | 2 | BSc in Economics |
| 4 | 0 | BSc in Medicine |

## 36. Exercises III

![ER diagram of the tables department, student, student_course and course, as on the slide View students applied I](Joins and views_img/s36_10.svg)

1. Consider the tables given in the figure above. Make a view (call the view *vw_students_all_info*) that gives, for each department, the number of its students who applied for each course, with the course major. Include all the departments, also those without any applications (i.e. replicate the table below)

|  | Students applied | department_name | course_name | course_major |
|---|---|---|---|---|
| 1 | 1 | Law | Animal Law | BSc in Law |
| 2 | 1 | Law | Distributed systems | BSc in Computer Science |
| 3 | 1 | Economics and Business Economics | Distributed systems | BSc in Computer Science |
| 4 | 0 | Medicine | NULL | NULL |
| 5 | 1 | Law | Principles of Economics | BSc in Economics |
| 6 | 1 | Economics and Business Economics | Principles of Economics | BSc in Economics |
| 7 | 1 | Computer Science | Programming I | BSc in Computer Science |

## 37. Exercises IV

![ER diagram of the tables department, student, student_course and course, as on the slide View students applied I](Joins and views_img/s37_11.svg)

1. A new student, *Magnus*, is accepted to take the course *Biochemistry* at *BSc in Medicine* in the *Medicine* department. Update the base table(s) accordingly. Run the view *vw_students_all_info* and confirm it is updated correctly (i.e. the view should look like the table below)

|  | Students applied | department_name | course_name | course_major |
|---|---|---|---|---|
| 1 | 1 | Medicine | Biochemistry | BSc in Medicine |
| 2 | 1 | Law | Animal Law | BSc in Law |
| 3 | 1 | Law | Distributed systems | BSc in Computer Science |
| 4 | 1 | Economics and Business Economics | Distributed systems | BSc in Computer Science |
| 5 | 1 | Law | Principles of Economics | BSc in Economics |
| 6 | 1 | Economics and Business Economics | Principles of Economics | BSc in Economics |
| 7 | 1 | Computer Science | Programming I | BSc in Computer Science |

## 38. Exercises V

- For the exercises on this slide, you should use the *dvdrental* database

1. What is the *customer_id* and *first_name* of the customer with the most DVD rentals?
2. How many DVD rentals has each staff member made to the customer with *customer_id* = 148?
3. Which customer (indicated by *customer_id*, *first_name*, and *last_name*) has the highest average film length on their rented DVDs?
4. Inspect the view definition of the view *public.sales_by_film_category* and describe in words what this view shows. Hint: Inspect *Source* in the *Properties* pane of the view.

## 39. Exercises VI

- Consider the *dim_mod* schema for the exercises on this slide

1. What is the first and the last date of a unit sold?
2. Define a sale as *salesquantity* · *unitprice*. Make a query that gives the total sale per weekday over the entire period. Sort the results such that the weekday with the highest total sale is listed first in the returned table.

## Interactive widgets (JS-rendered; text not extractable statically)

**widget1:** The exercises on the slides of SQL in practice III ("Joins and views.qmd"). Each slide shows this page in an iframe, and the iframe's name says which exercise to show: inner-join-1 drag rows of bi.Customer and bi.Orders into the result of an inner join inner-join-2 one more inner join, to bi.Product: choose the column names and the missing values inner-join-3 fill in the blanks of a query, so that it gives the result shown left-join choose the missing values of a left join: where do the NULLs go? right-join the same query with right join instead of left join views two queries with blanks: create a view, and use it Opened on its own, the page shows the exercise named after # in the address (exercises.html#left-join). Everything is checked in the browser, so the page works without a server or internet, also when the deck is packed into one file (make-single-file.ps1 turns the iframes into data: addresses; the name stays). bi.Customer, bi.Orders and bi.Product are made up for the join exercises: they are not in the students' databases. The views exercises use bi.Student and bi.Department, two of the tables for today, so the students can run their answers. All results are the ones PostgreSQL 14 returns, in its order (checked 2026-11-04): the joins come in the order of bi.Orders, and the left join puts the customers without orders last. Built on the quizzes of Database Theory II and III: the same look, and the same drag and drop (with a mouse or a finger, or click a row and then the place where it goes).
