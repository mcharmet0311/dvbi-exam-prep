# SQL I: Select statements and data types

_Source: SQL in practice I.html — 35 slides_

## 1. SQL I: Select statements and data types

## 2. Overview

1. Introduction
2. Tables and Schemas
3. Select statements
4. Data types
5. Exercises

## 3. Introduction

- Learn by doing!
- If time permits, there will be short ”breaks” in the lectures where you can actively work with the SQL syntax
- Do not be afraid to make mistakes - experiment and ”play” with your SQL syntax
- Don’t stress if you don’t understand it immediately - your skill is a function of the time you spend working with the subject

## 4. Tables

- Collection of related data
- Organized by rows and columns
- In a relational database these tables are related to one another
- Restrictions can be imposed on the tables (e.g. a column cannot have duplicated values or NULL values)
- Tables have different types of *keys* (see Database theory I) - we will create them in SQL in practice II
- When the tables are depicted in the entity-relationship (ER) diagram (and in the book), only the columns are depicted

## 5. Schemas

- Collection of tables
- Can also contain other database objects such as functions
- Why use schemas?
  - Organizing the components of the database
  - E.g. one schema for each business unit
  - We can grant users restricted access to specific tables or schemas
- Let us look at the structure of a database in DBeaver

## 6. Select statement

- The *select* statement allows you to
  - Return records from your database
  - It is one of the most common types of commands
- We will go through common types of select statements
  - I will illustrate with a small ”toy-table” and the *dvdrental* database

## 7. Select statement

- The *dvdrental* data (the business event of customers renting DVDs)

![ER diagram of the dvdrental database in DBeaver: the tables rental, payment, customer, staff, store, address, city, country, inventory, film, film_actor, actor, film_category, category and language with their columns and the relations between them, and the views customer_list, sales_by_film_category, sales_by_store, actor_info, film_list, nicer_but_slower_film_list and staff_list](SQL in practice I_img/s07_1.png)

## 8. Manually creating a table

Create an empty table in your public schema

```sql
-- Create table in public schema
create table public.example_table (
    id serial primary key,
    first_name varchar(255),
    last_name varchar(255),
    height numeric(10),
    weight numeric(10),
    gender boolean,
    date_birth date
);
```

Insert values into the table

```sql
-- Insert values into the public schema (rowwise insertion)
insert into public.example_table(first_name, last_name, height, weight, gender, date_birth)
    values ('Anders', 'Madsen', 187, 90, '0', '1984-02-15')
           ,('Birgit', 'Hansen', 187, 78, '1', '1992-02-16')
           ,('Birgit', 'Kristiansen', 169, 50, '1', '1979-02-15')
           ,('Anders', 'Madsen', 175, 72, '0', '1995-08-25')
           ,('Anders', 'Madsen', 170, 55, '0', '2001-06-21')
           ,('Anne', 'Madsen', 170, 52, '1', '1997-06-21')
           ,('Pia', 'Henriksen', 168, 75, '1', '1989-06-21')
           ,('Pia', 'Henriksen', null, null, '1', '2021-06-21');
```

Structure of table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

Delete the tableOnly to reset the example Use this command only if you need to reset the example, e.g. to start over after you have made changes to the table Afterwards, run the two statements above again to create the table and insert the values

```sql
drop table public.example_table;
```

## 9. Select the entire table

SQL query

```sql
select *
from public.example_table;
```

Result

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

## 10. Select specific columns

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, last_name
from public.example_table;
```

Result

|  | first_name | last_name |
|---|---|---|
| 1 | Anders | Madsen |
| 2 | Birgit | Hansen |
| 3 | Birgit | Kristiansen |
| 4 | Anders | Madsen |
| 5 | Anders | Madsen |
| 6 | Anne | Madsen |
| 7 | Pia | Henriksen |
| 8 | Pia | Henriksen |

## 11. Select the top rows

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select *
from public.example_table
limit 3;
```

Result

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |

## 12. Distinct values

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select distinct first_name
from public.example_table;
```

```sql
select distinct first_name, last_name
from public.example_table;
```

Result

|  | first_name |
|---|---|
| 1 | Anne |
| 2 | Anders |
| 3 | Pia |
| 4 | Birgit |

|  | first_name | last_name |
|---|---|---|
| 1 | Birgit | Hansen |
| 2 | Anne | Madsen |
| 3 | Birgit | Kristiansen |
| 4 | Pia | Henriksen |
| 5 | Anders | Madsen |

## 13. Where values satisfy condition

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, last_name, weight
from public.example_table
where first_name = 'Anders';
```

```sql
select first_name, height, weight
from public.example_table
where height > 169;
```

Result

|  | first_name | last_name | weight |
|---|---|---|---|
| 1 | Anders | Madsen | 90 |
| 2 | Anders | Madsen | 72 |
| 3 | Anders | Madsen | 55 |

|  | first_name | height | weight |
|---|---|---|---|
| 1 | Anders | 187 | 90 |
| 2 | Birgit | 187 | 78 |
| 3 | Anders | 175 | 72 |
| 4 | Anders | 170 | 55 |
| 5 | Anne | 170 | 52 |

Documentation: Comparison operators

## 14. Comparison and Logical operators: and, or

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, height, weight
from public.example_table
where (height > 170) and (first_name = 'Anders');
```

```sql
select first_name, height, weight
from public.example_table
where (height > 170) or (first_name = 'Anders');
```

Result

|  | first_name | height | weight |
|---|---|---|---|
| 1 | Anders | 187 | 90 |
| 2 | Anders | 175 | 72 |

|  | first_name | height | weight |
|---|---|---|---|
| 1 | Anders | 187 | 90 |
| 2 | Birgit | 187 | 78 |
| 3 | Anders | 175 | 72 |
| 4 | Anders | 170 | 55 |

Documentation: Comparison operators, Logical operators

## 15. Comparison and Logical operators: between, not

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, height, date_birth
from public.example_table
where date_birth between '1989-06-21' and '2001-06-22';
```

```sql
select first_name, height, date_birth
from public.example_table
where date_birth not between '1989-06-21' and '2001-06-22';
```

Result

|  | first_name | height | date_birth |
|---|---|---|---|
| 1 | Birgit | 187 | 1992-02-16 |
| 2 | Anders | 175 | 1995-08-25 |
| 3 | Anders | 170 | 2001-06-21 |
| 4 | Anne | 170 | 1997-06-21 |
| 5 | Pia | 168 | 1989-06-21 |

|  | first_name | height | date_birth |
|---|---|---|---|
| 1 | Anders | 187 | 1984-02-15 |
| 2 | Birgit | 169 | 1979-02-15 |
| 3 | Pia | NULL | 2021-06-21 |

Documentation: Comparison operators

## 16. Order By values in column

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, date_birth
from public.example_table
order by date_birth;
```

```sql
select first_name, date_birth
from public.example_table
order by date_birth desc;
```

Result

|  | first_name | date_birth |
|---|---|---|
| 1 | Birgit | 1979-02-15 |
| 2 | Anders | 1984-02-15 |
| 3 | Pia | 1989-06-21 |
| 4 | Birgit | 1992-02-16 |
| 5 | Anders | 1995-08-25 |
| 6 | Anne | 1997-06-21 |
| 7 | Anders | 2001-06-21 |
| 8 | Pia | 2021-06-21 |

|  | first_name | date_birth |
|---|---|---|
| 1 | Pia | 2021-06-21 |
| 2 | Anders | 2001-06-21 |
| 3 | Anne | 1997-06-21 |
| 4 | Anders | 1995-08-25 |
| 5 | Birgit | 1992-02-16 |
| 6 | Pia | 1989-06-21 |
| 7 | Anders | 1984-02-15 |
| 8 | Birgit | 1979-02-15 |

Documentation: Order By

## 17. Order By values across two columns

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, height
from public.example_table
order by first_name, height;
```

```sql
select first_name, height
from public.example_table
order by height, first_name;
```

Result

|  | first_name | height |
|---|---|---|
| 1 | Anders | 170 |
| 2 | Anders | 175 |
| 3 | Anders | 187 |
| 4 | Anne | 170 |
| 5 | Birgit | 169 |
| 6 | Birgit | 187 |
| 7 | Pia | 168 |
| 8 | Pia | NULL |

|  | first_name | height |
|---|---|---|
| 1 | Pia | 168 |
| 2 | Birgit | 169 |
| 3 | Anders | 170 |
| 4 | Anne | 170 |
| 5 | Anders | 175 |
| 6 | Anders | 187 |
| 7 | Birgit | 187 |
| 8 | Pia | NULL |

Documentation: Order By

## 18. Group By and find Min/Max within groupings

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, max(height)
from public.example_table
group by first_name;
```

```sql
select first_name, min(height)
from public.example_table
group by first_name;
```

Result

|  | first_name | max |
|---|---|---|
| 1 | Anne | 170 |
| 2 | Anders | 187 |
| 3 | Pia | 168 |
| 4 | Birgit | 187 |

|  | first_name | min |
|---|---|---|
| 1 | Anne | 170 |
| 2 | Anders | 170 |
| 3 | Pia | 168 |
| 4 | Birgit | 169 |

Documentation: Group By, Aggregate functions

## 19. Group By and taking sum within groupings

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, sum(height)
from public.example_table
group by first_name;
```

```sql
select first_name, last_name, sum(height)
from public.example_table
group by first_name, last_name;
```

Result

|  | first_name | sum |
|---|---|---|
| 1 | Anne | 170 |
| 2 | Anders | 532 |
| 3 | Pia | 168 |
| 4 | Birgit | 356 |

|  | first_name | last_name | sum |
|---|---|---|---|
| 1 | Birgit | Hansen | 187 |
| 2 | Anne | Madsen | 170 |
| 3 | Birgit | Kristiansen | 169 |
| 4 | Pia | Henriksen | 168 |
| 5 | Anders | Madsen | 532 |

Documentation: Group By, Aggregate functions

## 20. Group By and Count number of values within groupings

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, count(first_name)
from public.example_table
group by first_name;
```

```sql
select first_name, count(height)
from public.example_table
group by first_name;
```

Result

|  | first_name | count |
|---|---|---|
| 1 | Anne | 1 |
| 2 | Anders | 3 |
| 3 | Pia | 2 |
| 4 | Birgit | 2 |

|  | first_name | count |
|---|---|---|
| 1 | Anne | 1 |
| 2 | Anders | 3 |
| 3 | Pia | 1 |
| 4 | Birgit | 2 |

Documentation: Group by, Aggregate functions

## 21. Having with Group By

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, count(height)
from public.example_table
group by first_name
having count(height) > 1;
```

```sql
select first_name, sum(height)
from public.example_table
group by first_name
having sum(height) < 200;
```

Result

|  | first_name | count |
|---|---|---|
| 1 | Anders | 3 |
| 2 | Birgit | 2 |

|  | first_name | sum |
|---|---|---|
| 1 | Anne | 170 |
| 2 | Pia | 168 |

Documentation: Group by and Having

## 22. Order of Evaluation

Order of Evaluation

- FROM
- WHERE
- GROUP BY
- HAVING
- SELECT
- DISTINCT
- ORDER BY
- LIMIT

Order of Syntax

- SELECT
- DISTINCT
- FROM
- WHERE
- GROUP BY
- HAVING
- ORDER BY
- LIMIT

**Example**: dvdrental, payment table

For each customer_id we want to see the sum of payments, but only considering payments above 1 dollar. In addition, we only want to see the customer_id with a total payment of more than 90 dollars, and we want the results to be sorted such that the lowest sum of payments is in the first row. Lastly, we only want to see the first three rows of this result set.

```sql
select sum(amount) sum_amount, customer_id
from public.payment
where amount > 1
group by customer_id
having sum(amount) > 90
order by sum_amount
limit 3;
```

|  | sum_amount | customer_id |
|---|---|---|
| 1 | 90.77 | 381 |
| 2 | 90.79 | 111 |
| 3 | 90.8 | 10 |

## 23. CASE WHEN, new values based on logical condition

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, gender,
    case gender
        when '0' then 'Male'
        when '1' then 'Female'
    end as gender_new
from public.example_table;
```

```sql
select first_name, last_name, height,
    case
        when height > 175 then 'Higher'
        when height = 175 then 'Average'
        when height < 175 then 'Lower'
        else 'No data'
    end as in_relation_to_average
from public.example_table;
```

Result

|  | first_name | gender | gender_new |
|---|---|---|---|
| 1 | Anders | [ ] | Male |
| 2 | Birgit | [v] | Female |
| 3 | Birgit | [v] | Female |
| 4 | Anders | [ ] | Male |
| 5 | Anders | [ ] | Male |
| 6 | Anne | [v] | Female |
| 7 | Pia | [v] | Female |
| 8 | Pia | [v] | Female |

|  | first_name | last_name | height | in_relation_to_average |
|---|---|---|---|---|
| 1 | Anders | Madsen | 187 | Higher |
| 2 | Birgit | Hansen | 187 | Higher |
| 3 | Birgit | Kristiansen | 169 | Lower |
| 4 | Anders | Madsen | 175 | Average |
| 5 | Anders | Madsen | 170 | Lower |
| 6 | Anne | Madsen | 170 | Lower |
| 7 | Pia | Henriksen | 168 | Lower |
| 8 | Pia | Henriksen | NULL | No data |

Documentation: CASE

## 24. Math across columns for each row

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name, last_name, height,
height/100 as height_meters
from public.example_table;
```

```sql
select first_name, last_name, height, weight,
(weight/(power(height/100, 2))) as bmi
from public.example_table;
```

Result

|  | first_name | last_name | height | height_meters |
|---|---|---|---|---|
| 1 | Anders | Madsen | 187 | 1.87 |
| 2 | Birgit | Hansen | 187 | 1.87 |
| 3 | Birgit | Kristiansen | 169 | 1.69 |
| 4 | Anders | Madsen | 175 | 1.75 |
| 5 | Anders | Madsen | 170 | 1.7 |
| 6 | Anne | Madsen | 170 | 1.7 |
| 7 | Pia | Henriksen | 168 | 1.68 |
| 8 | Pia | Henriksen | NULL | NULL |

|  | first_name | last_name | height | weight | bmi |
|---|---|---|---|---|---|
| 1 | Anders | Madsen | 187 | 90 | 25.737081415 |
| 2 | Birgit | Hansen | 187 | 78 | 22.3054705596 |
| 3 | Birgit | Kristiansen | 169 | 50 | 17.5063898323 |
| 4 | Anders | Madsen | 175 | 72 | 23.5102040816 |
| 5 | Anders | Madsen | 170 | 55 | 19.0311418685 |
| 6 | Anne | Madsen | 170 | 52 | 17.9930795848 |
| 7 | Pia | Henriksen | 168 | 75 | 26.5731292517 |
| 8 | Pia | Henriksen | NULL | NULL | NULL |

Documentation: Mathematical functions

## 25. Using aliases

public.example_table

|  | id | first_name | last_name | height | weight | gender | date_birth |
|---|---|---|---|---|---|---|---|
| 1 | 1 | Anders | Madsen | 187 | 90 | [ ] | 1984-02-15 |
| 2 | 2 | Birgit | Hansen | 187 | 78 | [v] | 1992-02-16 |
| 3 | 3 | Birgit | Kristiansen | 169 | 50 | [v] | 1979-02-15 |
| 4 | 4 | Anders | Madsen | 175 | 72 | [ ] | 1995-08-25 |
| 5 | 5 | Anders | Madsen | 170 | 55 | [ ] | 2001-06-21 |
| 6 | 6 | Anne | Madsen | 170 | 52 | [v] | 1997-06-21 |
| 7 | 7 | Pia | Henriksen | 168 | 75 | [v] | 1989-06-21 |
| 8 | 8 | Pia | Henriksen | NULL | NULL | [v] | 2021-06-21 |

SQL query

```sql
select first_name as fi, last_name as la
from public.example_table;
```

```sql
select *,
    case
        when p.bmi > 25 then 'Above 25'
        when p.bmi <= 25 and p.bmi >=20 then 'Normal'
        when p.bmi < 20 then 'Under 20'
        else 'No data'
    end bmi_classification
from (select first_name, last_name, height, weight, (weight/(power(height/100, 2))) as bmi
      from public.example_table) as p;
```

Result

|  | fi | la |
|---|---|---|
| 1 | Anders | Madsen |
| 2 | Birgit | Hansen |
| 3 | Birgit | Kristiansen |
| 4 | Anders | Madsen |
| 5 | Anders | Madsen |
| 6 | Anne | Madsen |
| 7 | Pia | Henriksen |
| 8 | Pia | Henriksen |

|  | first_name | last_name | height | weight | bmi | bmi_classification |
|---|---|---|---|---|---|---|
| 1 | Anders | Madsen | 187 | 90 | 25.737081415 | Above 25 |
| 2 | Birgit | Hansen | 187 | 78 | 22.3054705596 | Normal |
| 3 | Birgit | Kristiansen | 169 | 50 | 17.5063898323 | Under 20 |
| 4 | Anders | Madsen | 175 | 72 | 23.5102040816 | Normal |
| 5 | Anders | Madsen | 170 | 55 | 19.0311418685 | Under 20 |
| 6 | Anne | Madsen | 170 | 52 | 17.9930795848 | Under 20 |
| 7 | Pia | Henriksen | 168 | 75 | 26.5731292517 | Above 25 |
| 8 | Pia | Henriksen | NULL | NULL | NULL | No data |

## 26. Data types

- We can specify the data format of each of the columns in our data tables
- Tradeoff between flexibility, data storage requirements and resilience to erroneous data
- Best to specify data type at table creation
- We can change the datatype later, but this might have unintended consequences if we already have values in the column (values that do not adhere to the specified datatype)

## 27. Data types

For each data type there is a range of subcategories. Correctly specifying the data type will use storage more efficiently

- Text
- Numeric
- Temporal
- Boolean
- Other data types and more detailed descriptions can be found **here**

## 28. Text

This data type gives the greatest flexibility

- TEXT
  - Strings of variable and (almost) unlimited length
  - E.g. written customer feedback and news articles
- VARCHAR(N)
  - Variable character length
  - *N*: Max length of string
- CHAR(N)
  - *N*: Exact number of characters
  - If we insert less than *N* characters, white space will be padded at the end

## 29. Integers

- smallint
  - Integers in the interval [−32768; +32767]
- integer
  - Integers in the interval [−2147483648; +2147483647]
- bigint
  - Integers in the interval [−9223372036854775808; +9223372036854775807]
- serial
  - Autoincrementing integer (1 to 2147483647)

## 30. Decimals

- decimal(precision, scale)
  - Precision: Total number of digits before and after the decimal point (up to 1000 digits)
  - Scale: Number of digits to the right of the decimal point
  - e.g. decimal(6,2) allows for 1001.32 but not for 10011.32, and 100.325 is rounded to 100.33
  - Numeric is a synonym for decimal, and they can be used interchangeably

## 31. Temporal and Boolean

- timestamp
  - E.g. *2020-09-21 16:31:13*
- date
  - E.g. 2020-09-21
- boolean
  - ”true” state: true, yes, on, 1
  - ”false” state: false, no, off, 0
  - ”unknown” state: null

## 32. Data types - Example

```sql
-- Create a schema called BI
create schema BI;

-- Data types
create table BI.books (
    ID serial primary key,
    Title char(250),
    Description varchar(250),
    price decimal(5,2),
    register_time timestamp,
    publish_date date,
    hardback boolean,
    own_ranking integer,
    own_notes text);
-- Insert into table
insert into BI.books
    values (default, 'SQL cookbook', 'Interesting read', 100.32, '2015-09-10 00:00:00', '2014-02-01', '0', 3, 'Possibly long note 1' )
    ,(default, 'SQL for beginners', 'Nice introduction',  13.475, '2001-02-04 00:00:00', '1999-12-01', '1', 5, null)
    ,(default, 'Advanced SQL', 'Good for the experienced user', 15, '2019-11-01 00:00:00', '2018-11-15', null, 8, 'Possibly long note 3');
-- View table
select *
from BI.books;
```

No need to input specific values for the ’ID’ column - use ’default’ instead. This allows auto incrementing integers to be generated with no manual bookkeeping.

## 33. Exercises I

For exercises 1-14 you need to connect to the *dvdrental* database. For exercise 15, you need to connect to one of your own databases.

1. Return the first 10 rows of the *customer* table (include all columns)
2. Return the distinct postal codes from the *address* table
3. Return the title of the films (from the *film* table) with a length above 90 minutes.
4. Return the title, length, and rental rate of all films which have a length below 90 minutes and a rental rate above 4 dollars.
5. Return the payment id, the payment date, and the amount (from the *payment* table) where the payment date falls in the interval [19 February 2007 at 7 p.m.; 20 February 2007 at 7 p.m.].
6. You can use brackets, (), to nest logical operators. Make the same query as in exercise 5, but only return rows where the amount is above 7 dollars.
7. Make two queries that return the *rental* table. The first query returns the rows sorted with respect to the *rental_date* column such that the first rental date is in the first row. The second query is similar to the first but returns the opposite sorting of the *rental_date* column.

## 34. Exercises II

1. Explain in words what the following query does:
```sql
select customer_id, amount, payment_id
from payment
order by customer_id, amount;
```
2. Using the *payment* table: Write a query that gets the number of payments for each customer. The returned table should have the customer id and the number of payments as columns and only show the 10 rows which have the highest number of payments.
3. Using the *payment* table: Write a query that gets the number of payments for each customer. The returned table should have the customer id and the number of payments as columns and only show the customers where the number of payments is between 15 and 17. Use the `<=` and `>=` comparison operators in your query.
4. Compute the average value of the amount column in the payment table.
5. Assume the average amount in the payment table is approximately 4.2. Write a query that returns a table with a column that indicates whether a payment is either ’At the average’, ’Above average’, ’Below the average’, or if there is ’No data available’.

## 35. Exercises III

1. The query given below can be written shorter (and easier to read). Rewrite the query below into a new and shorter query that returns the same result.
```sql
select sum(a.after_vat)
from (select amount*0.8 as after_vat
 from payment) as a;
```
2. The following query counts the number of distinct postal codes from the *address* table
```sql
select count(distinct postal_code)
from address;
```
write an alternative (and longer) query that returns the same output, but uses aliases. This code should first get a table of distinct values of postal codes, and secondly, use that table to count the number of rows. Use the previous exercise as inspiration.
3. Create your own table in one of your personal databases. This table should have an autoincrementing id column, an integer column, a text column where each cell can have a maximum of 200 characters, a numeric column that allows a total of 10 digits and 3 digits after the decimal point, a column that contains dates and times, and a boolean column. After the table is created, insert two rows of data. Run the insert statement two times and check that your id column increments.
