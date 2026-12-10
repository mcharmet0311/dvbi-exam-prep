# Update, delete, triggers, like and indexes

_Source: Update, delete, triggers, like and indexes.html — 47 slides_

## 1. Update, delete, triggers, like and indexes

## 2. Overview

1. Default values
2. Update
3. Delete
4. Triggers
5. Like
6. Indexes
7. Exercises

## 3. The tables for today (1/2)

The following statements create the schema *bi_four* with the tables of the examples. The *drop* statement deletes the schema first if it is already there.

```sql
/* Delete schema and recreate */
drop schema if exists bi_four cascade;
create schema bi_four;

-- Department table
create table bi_four.Department (
    department_code serial primary key,
    department_name varchar(255),
    department_location varchar(255),
    last_update timestamp(0) without time zone default current_timestamp(0)
);

insert into bi_four.Department
    values (default, 'Computer Science', 'Aarhus C')
          ,(default, 'Economics and Business Economics', 'Aarhus V')
          ,(default, 'Law', 'Aarhus C')
          ,(default, 'Medicine', 'Aarhus C');

-- Student table
create table bi_four.Student (
    student_number serial primary key,
    student_name varchar(255),
    department_code integer,
    last_update timestamp(0) without time zone default current_timestamp(0),
    constraint FK_department_code foreign key(department_code)
    references bi_four.Department (department_code)
);

insert into bi_four.Student
    values (default, 'Birgit', 2)
          ,(default, 'Anders', 1)
          ,(default, 'Pia', null)
          ,(default, 'Henrik', 3);

-- Course table
create table bi_four.Course(
    course_id serial primary key,
    course_name varchar(250),
    course_major varchar(250),
    last_update timestamp(0) without time zone default current_timestamp(0)
);

insert into bi_four.Course
    values (default, 'Programming I', 'BSc in Computer Science')
          ,(default, 'Principles of Economics', 'BSc in Economics')
          ,(default, 'Distributed systems', 'BSc in Computer Science')
          ,(default, 'Animal Law', 'BSc in Law')
          ,(default, 'Biochemistry', 'BSc in Medicine');
```

## 4. The tables for today (2/2)

Then run these statements the same way (they refer to the tables of the first part, so they come second).

```sql
-- Student course table
create table bi_four.Student_course(
    student_number integer,
    course_id integer,
    accepted varchar(50),
    last_update timestamp(0) without time zone default current_timestamp(0),
    constraint PK_student_course primary key (student_number, course_id),
    constraint FK_student_number foreign key (student_number)
    references bi_four.Student (student_number),
    constraint FK_course_id foreign key (course_id)
    references bi_four.Course (course_id)
);

insert into bi_four.Student_course
    values (1, 2, 'Accepted')
          ,(1, 3, 'Not accepted')
          ,(2, 1, 'Accepted')
          ,(3, 4, 'Accepted')
          ,(3, 3, 'Awaiting')
          ,(4, 2, 'Not accepted');

-- Department history table (SCD type 2)
create table bi_four.department_hist (
    department_hist_sk serial primary key,
    department_code_durable integer,
    department_name varchar(255),
    department_location varchar(255),
    effective_date timestamp,
    ineffective_date timestamp,
    current_indicator boolean,
    constraint fk_department_hist foreign key (department_code_durable)
    references bi_four.department (department_code)
);

insert into bi_four.department_hist
    values (default, 1, 'Computer Science', 'Aarhus C',
                     current_timestamp(0), '3022-10-30 23:19:23', '1')
          ,(default, 2, 'Economics and Business Economics', 'Aarhus V',
                     current_timestamp(0), '3022-10-30 23:19:23', '1')
          ,(default, 3, 'Law', 'Aarhus C',
                     current_timestamp(0), '3022-10-30 23:19:23', '1')
          ,(default, 4, 'Medicine', 'Aarhus C',
                     current_timestamp(0), '3022-10-30 23:19:23', '1');
```

## 5. Default values

- Default values can be called when we use e.g. an *insert* statement or *update* statement
- The *serial* data type automatically sets a default value on the column (autoincrementing integers)

Create a table

```sql
create table bi_four.Department (
    department_code serial primary key,
    department_name varchar(255),
    department_location varchar(255),
    last_update timestamp(0) without time zone default current_timestamp(0)
);
```

`timestamp(0) without time zone`: the data type. The 0 is the precision: whole secondsThe precision: how many decimals the seconds keep (0 to 6) The time 12:39:19.4567 is stored as: `timestamp(0)`: 12:39:19, whole seconds `timestamp(1)`: 12:39:19.5, tenths of a second `timestamp(2)`: 12:39:19.46, hundredths of a second `timestamp` alone: 12:39:19.4567, up to 6 decimals (microseconds) The seconds are rounded, not cut off: 12:39:19.6 becomes 12:39:20 in a `timestamp(0)`. `current_timestamp(0)` rounds the current time the same way. DBeaver always shows three decimals, so the result below ends in .000

`default`: what comes after *default* is the default value

`current_timestamp(0)`: the current date and time

Insert values

```sql
insert into bi_four.Department
    values (default, 'Computer Science', 'Aarhus C')
          ,(default, 'Economics and Business Economics', 'Aarhus V')
          ,(default, 'Law', 'Aarhus C')
          ,(default, 'Medicine', 'Aarhus C');
```

`default`: the next value of the *serial* column

There is no value for *last_update*, so it gets its default value

Result

|  | department_code | department_name | department_location | last_update |
|---|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 |
| 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 |
| 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 |
| 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 |

## 6. Update row

Table

|  | course_id | course_name | course_major | last_update |
|---|---|---|---|---|
| 1 | 1 | Programming I | BSc in Computer Science | 2026-11-09 12:39:19.000 |
| 2 | 2 | Principles of Economics | BSc in Economics | 2026-11-09 12:39:19.000 |
| 3 | 3 | Distributed systems | BSc in Computer Science | 2026-11-09 12:39:19.000 |
| 4 | 4 | Animal Law | BSc in Law | 2026-11-09 12:39:19.000 |
| 5 | 5 | Biochemistry | BSc in Medicine | 2026-11-09 12:39:19.000 |

bi_four.course

SQL query

```sql
update bi_four.course
set course_name = 'Programming 1.01',
    last_update = default
where course_id = 1;
```

`course_name`, `last_update`: the columns to be updated, each with its new value

`where course_id = 1`: the rows satisfying this condition will be updated (without *where*, every row is updated)

Result

|  | course_id | course_name | course_major | last_update |
|---|---|---|---|---|
| 1 | 2 | Principles of Economics | BSc in Economics | 2026-11-09 12:39:19.000 |
| 2 | 3 | Distributed systems | BSc in Computer Science | 2026-11-09 12:39:19.000 |
| 3 | 4 | Animal Law | BSc in Law | 2026-11-09 12:39:19.000 |
| 4 | 5 | Biochemistry | BSc in Medicine | 2026-11-09 12:39:19.000 |
| 5 | 1 | Programming 1.01 | BSc in Computer Science | 2026-11-09 12:40:07.000 |

The updated row comes last: without *order by*, PostgreSQL returns the rows in no particular order

## 7. The bi_four schema

- You created the schema below with the statements of The tables for today
- We have a student who has changed department. We will focus on updating the *student* table accordingly

![ER diagram of the bi_four schema: course (primary key course_id; course_name, course_major, last_update), student_course (primary key student_number and course_id; accepted, last_update), student (primary key student_number; student_name, department_code, last_update), department (primary key department_code; department_name, department_location, last_update) and department_hist (primary key department_hist_sk; department_code_durable, department_name, department_location, effective_date, ineffective_date, current_indicator). student_course references student and course; student.department_code and department_hist.department_code_durable reference department, with dashed lines. student.department_code and department.department_code are highlighted in green](Update, delete, triggers, like and indexes_img/s07_1.svg)

## 8. Update rows where a value is null

- Pia has no department yet: her *department_code* is *null*. We put her in the *Law* department.

Table

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | NULL | 2026-11-09 12:39:19.000 |
| 4 | 4 | Henrik | 3 | 2026-11-09 12:39:19.000 |

bi_four.student

SQL query

```sql
update bi_four.student
set department_code = 3,
    last_update = default
where department_code is null;
```

`is null`: the condition for a missing value

Result

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 4 | Henrik | 3 | 2026-11-09 12:39:19.000 |
| 4 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |

## 9. Update row using another table

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 4 | Henrik | 3 | 2026-11-09 12:39:19.000 |
| 4 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |

bi_four.student

|  | department_code | department_name | department_location | last_update |
|---|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 |
| 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 |
| 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 |
| 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 |

bi_four.department

SQL query

```sql
update bi_four.student
set department_code = d.department_code,
    last_update = default
from bi_four.department d
where (d.department_name = 'Medicine') and (student_name = 'Henrik');
```

`from bi_four.department d`: allows us to use values from the *department* table

`d.department_code`: the value from the *department* table that goes into the *student* table

`where`: notice we have restrictions on both tables

`student_name = 'Henrik'`: if more students were named Henrik, all of them would be updated. In practice, we would use the primary key instead, e.g. `student_number = 4`

Result

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |
| 4 | 4 | Henrik | 4 | 2026-11-09 12:41:26.000 |

## 10. Update row using another table - alternative

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |
| 4 | 4 | Henrik | 4 | 2026-11-09 12:41:26.000 |

bi_four.student

|  | department_code | department_name | department_location | last_update |
|---|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 |
| 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 |
| 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 |
| 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 |

bi_four.department

SQL query

```sql
update bi_four.student
set department_code = (select d.department_code
                       from bi_four.department d
                       where d.department_name = 'Medicine'),
    last_update = default
where student_name = 'Henrik';
```

`(select ...)`: explicitly specifying which value to get from the *department* table

The same update as on the previous slide: use one of them

Result

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |
| 4 | 4 | Henrik | 4 | 2026-11-09 12:41:49.000 |

Henrik is already in *Medicine*, so only *last_update* changes

## 11. Delete student

- We need to remove a student who has dropped out. The student is registered in the *student_course* and *student* tables
- There is a foreign key from the *student_course* to the *student* table, so we need to delete in *student_course* before we can delete in *student*

![ER diagram of the bi_four schema, as on the slide The bi_four schema, with student_course.student_number and student.student_number highlighted in green](Update, delete, triggers, like and indexes_img/s11_2.svg)

```sql
delete from bi_four.student s
where s.student_name = 'Henrik';
```

ERROR: update or delete on table "student" violates foreign key constraint "fk_student_number" on table "student_course"

Deleting the student first fails: Henrik (*student_number* 4) is still in *student_course*

## 12. Delete in child table holding foreign key

|  | student_number | course_id | accepted | last_update |
|---|---|---|---|---|
| 1 | 1 | 2 | Accepted | 2026-11-09 12:39:19.000 |
| 2 | 1 | 3 | Not accepted | 2026-11-09 12:39:19.000 |
| 3 | 2 | 1 | Accepted | 2026-11-09 12:39:19.000 |
| 4 | 3 | 4 | Accepted | 2026-11-09 12:39:19.000 |
| 5 | 3 | 3 | Awaiting | 2026-11-09 12:39:19.000 |
| 6 | 4 | 2 | Not accepted | 2026-11-09 12:39:19.000 |

bi_four.student_course

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |
| 4 | 4 | Henrik | 4 | 2026-11-09 12:41:49.000 |

bi_four.student

SQL query

```sql
delete
from bi_four.student_course sc
where sc.student_number =
    (select s.student_number
     from bi_four.student s
     where s.student_name = 'Henrik');
```

`(select ...)`: getting the *student_number* value from the *student* table

Result

|  | student_number | course_id | accepted | last_update |
|---|---|---|---|---|
| 1 | 1 | 2 | Accepted | 2026-11-09 12:39:19.000 |
| 2 | 1 | 3 | Not accepted | 2026-11-09 12:39:19.000 |
| 3 | 2 | 1 | Accepted | 2026-11-09 12:39:19.000 |
| 4 | 3 | 4 | Accepted | 2026-11-09 12:39:19.000 |
| 5 | 3 | 3 | Awaiting | 2026-11-09 12:39:19.000 |

## 13. Delete in parent table

- Now *student_number* 4 does not appear in the *student_course* table, and we can delete the student from the *student* table without violating any foreign key constraint

Table

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |
| 4 | 4 | Henrik | 4 | 2026-11-09 12:41:49.000 |

bi_four.student

SQL query

```sql
delete
from bi_four.student s
where s.student_name = 'Henrik';
```

Result

|  | student_number | student_name | department_code | last_update |
|---|---|---|---|---|
| 1 | 1 | Birgit | 2 | 2026-11-09 12:39:19.000 |
| 2 | 2 | Anders | 1 | 2026-11-09 12:39:19.000 |
| 3 | 3 | Pia | 3 | 2026-11-09 12:40:45.000 |

## 14. Default values - exercise

[interactive widget (name=default-values, Exercise: fill in the blanks of a create table and two inserts, so that the rows get their default values): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 15. Update - exercise I

[interactive widget (name=update-1, Exercise: choose the missing values of the course table after an update): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 16. Update - exercise II

[interactive widget (name=update-2, Exercise: tick every statement that moves Birgit, and only her, to the Law department): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 17. Delete - exercise

[interactive widget (name=delete, Exercise: drag statements into an order that cancels a course without foreign key errors): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 18. Default values, update and delete - terms

[interactive widget (name=terms, Exercise: drag each term onto what it does): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 19. Triggers overview

- Triggers are user-defined functions related to a table
- They are automatically called into action when a specified event (e.g. *update* or *delete*) occurs on the table
- Two types of triggers
  - Row-level trigger: the trigger function is called as many times as the number of rows affected
  - Statement-level trigger: the trigger function is called once for each statement
- Two steps in creating a trigger
  - Creating the trigger function
  - Creating the trigger
- We will look at a row-level trigger to show how we can mimic the behavior of a Slowly Changing Dimension type 7 (our simple example is not a dimensional model, but you will encounter one in the exercise)

Click **here** for PostgreSQL documentation on trigger functions.

## 20. Tracking department name changes

- We will set up a trigger that stores historical values of a department name whenever the department name is changed in the *department* table

![ER diagram of the bi_four schema, as on the slide The bi_four schema, with department.department_code and department_hist.department_code_durable highlighted in green](Update, delete, triggers, like and indexes_img/s20_3.svg)

## 21. Creating the trigger function

```sql
create or replace function log_department_changes()
    returns trigger
    language plpgsql
    as
$$
begin
    if new.department_name <> old.department_name then
        -- Update ineffective date and current indicator on old row
        update bi_four.department_hist
        set ineffective_date = now(),
            current_indicator = '0'
        where department_hist_sk = (select max(department_hist_sk)
                                    from bi_four.department_hist dh
                                    where dh.department_code_durable = old.department_code);
        -- Insert new values in new row
        insert into bi_four.department_hist(department_hist_sk, department_code_durable,
                                            department_name, department_location,
                                            effective_date, ineffective_date, current_indicator)
        values (default, old.department_code, new.department_name,
                old.department_location, now(), '3022-10-30 23:19:23', '1');
    end if;
    return new;
end;
$$;
```

`create or replace function`: creates a user-defined function (or replaces it, if it already exists)

`log_department_changes`: the name of the function

`()`: we do not provide any arguments to the trigger function

`returns trigger`: specifies that we are dealing with a trigger function

`language plpgsql`: the language we write the function in. Here we use PL/pgSQL, PostgreSQL’s procedural language (it can also be others, like Python or R)

Between the two `$$`: here we write the actual function (next slide)

## 22. Creating the trigger function II

```sql
if new.department_name <> old.department_name then
    -- Update ineffective date and current indicator on old row
    update bi_four.department_hist
    set ineffective_date = now(),
        current_indicator = '0'
    where department_hist_sk = (select max(department_hist_sk)
                                from bi_four.department_hist dh
                                where dh.department_code_durable = old.department_code);
    -- Insert new values in new row
    insert into bi_four.department_hist(department_hist_sk, department_code_durable,
                                        department_name, department_location,
                                        effective_date, ineffective_date, current_indicator)
    values (default, old.department_code, new.department_name,
            old.department_location, now(), '3022-10-30 23:19:23', '1');
end if;
return new;
```

Has the department name changed? `if ... then ... end if`: the function only does something if the new *department_name* is different from the old *department_name* `new`: the row as it will be after the update. `old`: the row as it was before the update. `<>`: different from The function does not say which table these rows, and so *department_name*, come from: that is set when the trigger is created on the next slide (`on bi_four.department`)

First, the `update` changes the history table’s row for the old name: its *ineffective_date* and *current_indicator*

Second, the `insert` adds a new row with the new name to the history table

`return new`: the row that the update then writes to the *department* table

|  | department_code | department_name | department_location | last_update |
|---|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 |
| 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 |
| 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 |
| 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 |

bi_four.department

|  | department_hist_sk | department_code_durable | department_name | department_location | effective_date | ineffective_date | current_indicator |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 2 | 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 3 | 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 4 | 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |

bi_four.department_hist

## 23. Creating the trigger

```sql
create or replace trigger department_name_changes
    before update
    on bi_four.department
    for each row
    execute function log_department_changes();
```

`department_name_changes`: the name of the trigger

`before update on bi_four.department`: the trigger is activated before an update on the *department* table is conducted

`for each row`: specifies that we are dealing with a row-level trigger

`execute function log_department_changes()`: the trigger function (we just created it) that should be run on the updated rows

## 24. Running an update with the trigger

Tables

|  | department_code | department_name | department_location | last_update |
|---|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 |
| 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 |
| 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 |
| 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 |

bi_four.department

|  | department_hist_sk | department_code_durable | department_name | department_location | effective_date | ineffective_date | current_indicator |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 2 | 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 3 | 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 4 | 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |

bi_four.department_hist

SQL query

```sql
update bi_four.department
set department_name = 'Clinical Medicine',
    last_update = default
where department_code = 4;
```

```sql
update bi_four.department
set department_name = 'Law and Justice',
    last_update = default
where department_code = 3;
```

We change the names of two departments, and the trigger writes the history

Result

|  | department_code | department_name | department_location | last_update |
|---|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 |
| 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 |
| 3 | 4 | Clinical Medicine | Aarhus C | 2026-11-09 12:43:52.000 |
| 4 | 3 | Law and Justice | Aarhus C | 2026-11-09 12:43:53.000 |

bi_four.department

The two departments have their new names, and *last_update* is the time of the update

|  | department_hist_sk | department_code_durable | department_name | department_location | effective_date | ineffective_date | current_indicator |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | Computer Science | Aarhus C | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 2 | 2 | 2 | Economics and Business Economics | Aarhus V | 2026-11-09 12:39:19.000 | 3022-10-30 23:19:23.000 | [v] |
| 3 | 4 | 4 | Medicine | Aarhus C | 2026-11-09 12:39:19.000 | 2026-11-09 12:43:51.766 | [ ] |
| 4 | 5 | 4 | Clinical Medicine | Aarhus C | 2026-11-09 12:43:51.766 | 3022-10-30 23:19:23.000 | [v] |
| 5 | 3 | 3 | Law | Aarhus C | 2026-11-09 12:39:19.000 | 2026-11-09 12:43:53.175 | [ ] |
| 6 | 6 | 3 | Law and Justice | Aarhus C | 2026-11-09 12:43:53.175 | 3022-10-30 23:19:23.000 | [v] |

bi_four.department_hist

*Medicine* and *Law*: the rows of the old names get the time of the update as *ineffective_date*, and *current_indicator* false

*Clinical Medicine* and *Law and Justice*: new rows, current from the time of the update. The *department_code_durable* stays the same

## 25. Trigger - exercise

[interactive widget (name=trigger, Exercise: drag the row that the trigger inserts into department_hist): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 26. Like

- Finding text matches
- *like* compares a text with a pattern: `%` matches any sequence of characters (also none), and `_` matches any single character
- PostgreSQL also has other ways of matching text, such as regular expressions: see documentation **here**
- When used in a *where* clause it evaluates to true/false for each row
- The examples use the table *bi_five.training* in the *dvdrental* database: lines from Jane Austen’s novels (more about it under Indexes)

## 27. Match beginning of string

- SQL keywords such as *select* are not case sensitive, but the text matching is: *Whi* and *whi* match different rows
- `%` placed last indicates that we are matching on the beginning of the string

```sql
select *
from bi_five.training t
where t.text like 'Whi%';
```

31 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 16136 | 5886 | While they were at breakfast the letters were brought in. Among the | Sense & Sensibility | 1981 | 13 |
| 2 | 53002 | 399 | Whitwell till you return." | Sense & Sensibility | 2077 | 13 |
| 3 | 21608 | 6564 | While the family were in this confusion, Charlotte Lucas came to spend | Pride & Prejudice | 3882 | 20 |
| 4 | 48135 | 8796 | While they were dressing, he came two or three times to their different | Pride & Prejudice | 5431 | 29 |
| 5 | 44244 | 2304 | While settling this point, she was suddenly roused by the sound of the | Pride & Prejudice | 6358 | 34 |

```sql
select *
from bi_five.training t
where t.text like 'whi%';
```

307 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 1685 | 9219 | which overpowered them at first, was voluntarily renewed, was sought | Sense & Sensibility | 147 | 1 |
| 2 | 37451 | 6286 | while she lives, rather than for them--something of the annuity kind I | Sense & Sensibility | 258 | 2 |
| 3 | 53660 | 4351 | which, in her opinion, could alone be called taste. Yet, though | Sense & Sensibility | 549 | 4 |
| 4 | 49166 | 3233 | which, if it did not denote indifference, spoke of something almost as | Sense & Sensibility | 651 | 4 |
| 5 | 58148 | 5764 | which recollection called forth as they entered the house were soon | Sense & Sensibility | 849 | 6 |

## 28. Match end or anywhere

- `%` placed first: the string ends with the pattern. `%` on both sides: the pattern is anywhere in the string

```sql
select *
from bi_five.training t
where t.text like '%Dashwood';
```

Matches on the end of the string: 7 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 10698 | 9742 | She concluded with a very kind invitation to Mr. and Mrs. John Dashwood | Sense & Sensibility | 746 | 5 |
| 2 | 24177 | 9964 | the most suitable period for its accomplishment. But Mrs. Dashwood | Sense & Sensibility | 797 | 5 |
| 3 | 45355 | 2661 | amazement. For a few moments every one was silent. Mrs. Dashwood | Sense & Sensibility | 2466 | 15 |
| 4 | 3603 | 8908 | all sides. Sir John was ready to like anybody, and though Mr. Dashwood | Sense & Sensibility | 7550 | 33 |
| 5 | 58709 | 3273 | appearance to think his acquaintance worth having; and Mr. Dashwood | Sense & Sensibility | 7553 | 33 |

```sql
select *
from bi_five.training t
where t.text like '%Dashwood%';
```

Matches anywhere in the string: 283 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 47576 | 5299 | The family of Dashwood had long been settled in Sussex. Their estate | Sense & Sensibility | 13 | 1 |
| 2 | 41581 | 1975 | into his house the family of his nephew Mr. Henry Dashwood, the legal | Sense & Sensibility | 22 | 1 |
| 3 | 29304 | 160 | Mrs. Henry Dashwood to his wishes, which proceeded not merely from | Sense & Sensibility | 27 | 1 |
| 4 | 1392 | 2827 | By a former marriage, Mr. Henry Dashwood had one son: by his present | Sense & Sensibility | 32 | 1 |
| 5 | 16959 | 3182 | bequest. Mr. Dashwood had wished for it more for the sake of his wife | Sense & Sensibility | 49 | 1 |

## 29. Using the _ wildcard

- `_` matches exactly one character, which can be any character

```sql
select *
from bi_five.training t
where t.text like '_s%';
```

The first character can be any character, and the second character should be an ‘s’: 899 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 51127 | 1115 | as she had already imbibed a good deal of Marianne's romance, without | Sense & Sensibility | 158 | 1 |
| 2 | 18477 | 926 | As such, however, they were treated by her with quiet civility; and by | Sense & Sensibility | 169 | 2 |
| 3 | 15918 | 3573 | establishment at Norland, and who had since spent the greatest part of | Sense & Sensibility | 408 | 3 |
| 4 | 37367 | 2031 | as this, it was impossible for Elinor to feel easy on the subject. She | Sense & Sensibility | 660 | 4 |
| 5 | 58990 | 9444 | As a house, Barton Cottage, though small, was comfortable and compact; | Sense & Sensibility | 840 | 6 |

```sql
select *
from bi_five.training t
where t.text like '%_s';
```

The second last character can be any character, and the last character should be an ‘s’: 4,532 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 48307 | 5263 | man, who lived to a very advanced age, and who for many years of his | Sense & Sensibility | 18 | 1 |
| 2 | 43934 | 7877 | children, the old Gentleman's days were comfortably spent. His | Sense & Sensibility | 25 | 1 |
| 3 | 35337 | 918 | lady, three daughters. The son, a steady respectable young man, was | Sense & Sensibility | 33 | 1 |
| 4 | 56474 | 4158 | marriage, likewise, which happened soon afterwards, he added to his | Sense & Sensibility | 36 | 1 |
| 5 | 21141 | 8098 | and daughters than for himself or his son;--but to his son, and his | Sense & Sensibility | 50 | 1 |

## 30. Using the escape character \

- To match `%` or `_` themselves, put the escape character `\` in front of them

```sql
select *
from bi_five.training t
where t.text like '%\%';
```

The last character should be ‘%’: 1 row

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 9935 | 585 | not the entreaty of her eldest girl induced her first to reflect on the % | Sense & Sensibility | 123 | 1 |

```sql
select *
from bi_five.training t
where t.text like '\_%';
```

The first character should be ‘_’: 135 rows, the first 5 here

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 7137 | 1584 | _ unaccountably follow me out of the room. And Elinor, in quitting | Sense & Sensibility | 1206 | 8 |
| 2 | 41218 | 4715 | _may_ fall in love with one of them, and therefore you must visit him as | Pride & Prejudice | 58 | 1 |
| 3 | 39355 | 7728 | _did_--I heard something about it--but I hardly know what--something | Pride & Prejudice | 552 | 5 |
| 4 | 16846 | 3 | _his_ pride, if he had not mortified _mine_." | Pride & Prejudice | 606 | 5 |
| 5 | 29038 | 8946 | _begin_ freely--a slight preference is natural enough; but there are | Pride & Prejudice | 660 | 6 |

## 31. Matching on the escape character \

- To match the escape character `\` itself, write it twice

```sql
select *
from bi_five.training t
where t.text like '%\\%';
```

Matches if ‘\’ exists anywhere in the string: 1 row

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 11296 | 4674 | \ given to Norland half its charms were engaged in again with far greater | Sense & Sensibility | 1219 | 9 |

## 32. Like - exercise

[interactive widget (name=like, Exercise: drag the rows that each of five like queries returns into its result): Update, delete, triggers, like and indexes_widgets/widget1.html]

## 33. Indexes overview

- We can use indexes to improve the data retrieval time
- They are specified on one (or more) column(s) in a table
- Indexes use more storage and require more write operations in the background
- It takes longer to update or insert into tables with indexes
- PostgreSQL automatically indexes primary keys (and unique constraints)
- You should not index every column
- Focus on columns you often filter on (or sort on)
- In general, indexing is more beneficial for larger tables compared to smaller tables

## 34. Types of indexes

- There is a range of different index types
- By default PostgreSQL uses the B-tree type
- Other types can be seen in the documentation **here**

## 35. Creating an index

- The example indexes the *department_name* column of *bi_four.department*, the table from today

Create an index

```sql
create index idx_department_name
on bi_four.department(department_name);
```

`idx_department_name`: the name of the index

`bi_four.department(department_name)`: the schema, table and column to hold the index. We can index multiple columns, by separating the column names with a comma1

Delete an index

```sql
drop index bi_four.idx_department_name;
```

The index is in the schema of its table. Delete it after the next slide, where we inspect it in DBeaver

1. Useful when queries often filter on the same columns together. For example, `where book = 'Pride & Prejudice' and chapter = 20` on *bi_five.training*

## 36. Inspecting indexes in DBeaver

- In the Database Navigator, open your database → *Schemas* → *bi_four* → *Indexes* (refresh the schema with F5 to see a new index), and double-click the index

![DBeaver's Database Navigator: Schemas, bi_four, and its folders Tables, Views, Materialized Views, Indexes and Functions. Indexes is open: course.course_pkey, department.department_pkey, department.idx_department_name (selected), department_hist.department_hist_pkey, student.student_pkey and student_course.pk_student_course](Update, delete, triggers, like and indexes_img/s36_4.svg)

The indexes of the schema

![DBeaver's page Index columns of the index: the column department_name, with table column department_name, ascending, not nullable, operator class text_ops. Below it, the page Source](Update, delete, triggers, like and indexes_img/s36_5.svg)

*Index columns*: the column holding the index

```sql
CREATE INDEX idx_department_name ON bi_four.department USING btree (department_name)
```

*Source*: we can also inspect the call using DBeaver

## 37. Sample data I

- The schema *bi_five* in the *dvdrental* database: about 59,000 lines of Jane Austen’s novels (*training*), each labelled by one of 10,000 made-up crowd workers, “turkers” (*turkers*)
- Each table is there twice: without and with extra indexes

![ER diagrams of training (primary key text_sk; turk_fk, text, book, line, chapter) and turkers (primary key turk_pk; phone, mail, name), and below them the same tables as training_indexes and turkers_indexes. turk_fk references the turkers, with a dashed line](Update, delete, triggers, like and indexes_img/s37_6.svg)

← *training* and *turkers*: only indexes on primary keys

← *training_indexes* and *turkers_indexes*: additional indexes specified

![DBeaver's Database Navigator: dvdrental, Schemas, bi_five, Indexes: training_indexes.idx_id_training_indexes, training_indexes.idx_line_chapter_training_indexes, training_indexes.idx_text_training_indexes, training_indexes.training_indexes_pkey, turkers_indexes.idx_phone_turkers_indexes, turkers_indexes.turkers_indexes_pkey, training.training_pkey and turkers.turkers_pkey](Update, delete, triggers, like and indexes_img/s37_7.svg)

## 38. Sample data II

|  | text_sk | turk_fk | text | book | line | chapter |
|---|---|---|---|---|---|---|
| 1 | 23788 | 2053 | SENSE AND SENSIBILITY | Sense & Sensibility | 1 | 0 |
| 2 | 47576 | 5299 | The family of Dashwood had long been settled in Sussex. Their estate | Sense & Sensibility | 13 | 1 |
| 3 | 51947 | 4981 | was large, and their residence was at Norland Park, in the centre of | Sense & Sensibility | 14 | 1 |
| 4 | 19834 | 9493 | their property, where, for many generations, they had lived in so | Sense & Sensibility | 15 | 1 |
| 5 | 17374 | 2812 | respectable a manner as to engage the general good opinion of their | Sense & Sensibility | 16 | 1 |
| 6 | 28892 | 2351 | surrounding acquaintance. The late owner of this estate was a single | Sense & Sensibility | 17 | 1 |
| 7 | 48307 | 5263 | man, who lived to a very advanced age, and who for many years of his | Sense & Sensibility | 18 | 1 |

bi_five.training

The first rows of the table: one line of a novel in each row

|  | turk_pk | phone | mail | name |
|---|---|---|---|---|
| 1 | 1 | (159)-924-2914 | dowxpzi@jkbv.zrb | Dwana Marquardt |
| 2 | 2 | (956)-428-3189 | tve@qbs.mvn | Agnus Mante |
| 3 | 3 | (457)-542-8321 | datq@bcxgwpuf.bjp | Zane Sporer |
| 4 | 4 | (863)-624-4625 | abpexwty@dbnaeq.yrz | Geraldo Langosh |
| 5 | 5 | (542)-823-8715 | cboiswxdum@hysognfcb.cip | Kristie Strosin |
| 6 | 6 | (268)-243-6529 | xncligbzyu@hwdpvla.vyb | Arica Cassin |

bi_five.turkers

![ER diagram of training and turkers: training.turk_fk references turkers.turk_pk, with a dashed line](Update, delete, triggers, like and indexes_img/s38_8.svg)

## 39. Benchmarking I

- `explain analyze`: get information about our query, the plan PostgreSQL chooses and the time it takes
- Both queries use an index on *text_sk*: the primary key’s index, and an extra index of *training_indexes*, so they take about the same time

```sql
explain analyze select *
from bi_five.training t
where t.text_sk > 132 and t.text_sk < 52000
order by t.text_sk;
```

|  | QUERY PLAN |
|---|---|
| 1 | Index Scan using training_pkey on training t (cost=0.29..5380.40 rows=51814 width=95) (actual time=0.019..14.947 rows=51867 loops=1) |
| 2 | Index Cond: ((text_sk > 132) AND (text_sk < 52000)) |
| 3 | Planning Time: 0.300 ms |
| 4 | Execution Time: 16.775 ms |

```sql
explain analyze select *
from bi_five.training_indexes ti
where ti.text_sk > 132 and ti.text_sk < 52000
order by ti.text_sk;
```

|  | QUERY PLAN |
|---|---|
| 1 | Index Scan using idx_id_training_indexes on training_indexes ti (cost=0.29..5389.02 rows=52057 width=95) (actual time=0.010..14.902 rows=51867 loops=1) |
| 2 | Index Cond: ((text_sk > 132) AND (text_sk < 52000)) |
| 3 | Planning Time: 0.244 ms |
| 4 | Execution Time: 16.697 ms |

The times differ from run to run: run each query a few times before you compare them

![training and training_indexes of bi_five in DBeaver's style. In both tables text_sk, the column the queries use, is green: it has an index. training: training_pkey, the primary key's index. training_indexes: training_indexes_pkey, the primary key's index, and idx_id_training_indexes](Update, delete, triggers, like and indexes_img/s39_9.svg)

## 40. Benchmarking II

- Without an index on *text*, PostgreSQL reads the whole table (*Seq Scan*) and sorts it, on disk as the rows do not fit in its working memory
- With the index on *text*, it reads the rows in the order of the index (*Index Scan*): about six times faster here

```sql
explain analyze select *
from bi_five.training t
order by t.text;
```

|  | QUERY PLAN |
|---|---|
| 1 | Sort (cost=9305.79..9454.50 rows=59482 width=95) (actual time=101.307..122.516 rows=59482 loops=1) |
| 2 | Sort Key: text |
| 3 | Sort Method: external merge Disk: 6320kB |
| 4 | -> Seq Scan on training t (cost=0.00..1536.82 rows=59482 width=95) (actual time=0.004..4.355 rows=59482 loops=1) |
| 5 | Planning Time: 0.051 ms |
| 6 | Execution Time: 125.307 ms |

```sql
explain analyze select *
from bi_five.training_indexes ti
order by ti.text;
```

The index is used

|  | QUERY PLAN |
|---|---|
| 1 | Index Scan using idx_text_training_indexes on training_indexes ti (cost=0.41..7380.64 rows=59482 width=95) (actual time=0.149..18.494 rows=59482 loops=1) |
| 2 | Planning Time: 0.051 ms |
| 3 | Execution Time: 20.971 ms |

![training and training_indexes of bi_five in DBeaver's style, for the column the queries sort on, text. training: no index on text. training_indexes: text is green, it has the index idx_text_training_indexes](Update, delete, triggers, like and indexes_img/s40_10.svg)

## 41. Exercises I

- For these exercises connect to one of your own databases

1. Run the statements of The tables for today again, so that you start from new tables. Update the *department* table such that *Computer Science* is changed to *Computer and Data Science*.
2. Update the department code of the student *Pia* such that she is associated with the *Computer and Data Science* department.
3. Delete the student *Pia* from the *student* table.
4. Create a history table, of the SCD2 type, which is related to the *course* table. Then create a trigger such that this history table automatically gets updated whenever the *course_name* in the *course* table gets updated. Test that the trigger works correctly (i.e. check that the history table gets updated).

## 42. Exercises II

- For these exercises connect to the *dvdrental* database

1. Return all rows in the *bi_five.training* table where the *text* column contains *Henry*.
2. Return all rows in the *bi_five.training* table where the *text* column has *p* as its second last character.

## 43. Exercises III

- For these exercises connect to the *dvdrental* database

1. Compare the query time between *bi_five.turkers* and *bi_five.turkers_indexes* when ordering on the *phone* column.
2. Compare the query time between *bi_five.training* and *bi_five.training_indexes* when ordering on the *line* and *chapter* columns simultaneously. Use point-and-click in DBeaver to figure out which columns hold the index.
3. Do a left join with *bi_five.training* being the left table and *bi_five.turkers* being the right table. Also, do a left join with *bi_five.training_indexes* being the left table and *bi_five.turkers_indexes* being the right table. In both cases, after the join is completed you should sort on the *phone* column. Can you generally say that one operation is faster than another? Do we still use an index after the join operation?

## 44. Exercises IV

- For this exercise connect to one of your own databases

1. Create a small table with an id column and a text column with some random text. Create an index on the text column. Verify that the index is created by point-and-click in DBeaver.

## 45. Exercise 11 - SCD type 7: explanation I

- In this exercise, you will implement an SCD type 7 schema
- The exercise can be broken up into three phases

1. Create the schema given on the slide Exercise 11 - the schema bi_trigger (either in your own containerized PostgreSQL, or in the personal database I have made available to you) and populate it with the values given on the slide.
  - Remember to use appropriate data types when creating tables, and also specify the appropriate constraints, e.g., foreign keys. The statements of The tables for today contain many useful commands.
  - Hint: the SQL function *current_date* will return the current date, and behaves similarly to the functions *current_timestamp(0)* or *now()*, when setting default column values, or when inserting values.

## 46. Exercise 11 - SCD type 7: explanation II

1. Create a trigger function and the trigger
  - Create a trigger function such that updates to the *customer_current* table trigger a new row to be written in *customer_history*.
  - Hint: You can use parts of the trigger function and the trigger on the slides Creating the trigger function and Creating the trigger, and modify them for this exercise.
2. Make updates to the *location_postcode* column in the *customer_current* table:
  1. Update Donald’s postcode to 32584
  2. Update Victoria’s postcode to 73611

- Check that the updates are implemented in the *customer_current* table, and that the *customer_history* table has been updated appropriately.

## 47. Exercise 11 - the schema bi_trigger

![ER diagram of bi_trigger: customer_current (primary key customer_durable_sk; firstname, location_postcode, last_update), fact_sale (primary key customer_sk, customer_durable_sk, product_sk and date_sk; sales_quantity, unit_price), customer_history (primary key customer_sk; customer_durable_sk, effective_date, ineffective_date, current_indicator, firstname, location_postcode) and products (primary key product_sk; name, color). fact_sale references customer_current, customer_history and products](Update, delete, triggers, like and indexes_img/s47_11.svg)

|  | customer_durable_sk | firstname | location_postcode | last_update |
|---|---|---|---|---|
| 1 | 1 | Donald | 67133 | 2023-11-09 |
| 2 | 2 | Victoria | 46908 | 2023-10-10 |

Rows in *customer_current*

|  | customer_sk | customer_durable_sk | effective_date | ineffective_date | current_indicator | firstname | location_postcode |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 2023-02-01 | 2023-11-09 | [ ] | Donald | 98052 |
| 2 | 2 | 2 | 2023-10-10 | 9999-12-31 | [v] | Victoria | 46908 |
| 3 | 3 | 1 | 2023-11-09 | 9999-12-31 | [v] | Donald | 67133 |

Rows in *customer_history*

|  | customer_sk | customer_durable_sk | product_sk | date_sk | sales_quantity | unit_price |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 2 | 20230202 | 1 | 349 |
| 2 | 2 | 2 | 3 | 20231018 | 1 | 20 |
| 3 | 1 | 1 | 4 | 20230915 | 1 | 503 |

Rows in *fact_sale*

|  | product_sk | name | color |
|---|---|---|---|
| 1 | 1 | HL Road Frame - Black, 58 | Black |
| 2 | 2 | AWC Logo Cap | Multi |
| 3 | 3 | Long-Sleeve Logo Jersey, L | Multi |
| 4 | 4 | Road-150, 52 | Red |

Rows in *products*

## Interactive widgets (JS-rendered; text not extractable statically)

**widget1:** The exercises after the slide "Delete in parent table" of SQL in practice IV ("Update, delete, triggers, like and indexes.qmd"). Each slide shows this page in an iframe, and the iframe's name says which exercise to show: default-values fill in the blanks of a create table and two inserts, so the table gets its default values update-1 choose the missing values of bi_four.course after an update of two rows update-2 tick every statement that moves Birgit to the Law department delete drag statements into an order that cancels a course without foreign key errors terms drag each term onto what it does (one is left over) trigger after the trigger example: which row does the trigger insert into department_hist when an update renames a department? Drag it into the empty row (five rows to choose from) like after the Like part: drag the rows of a small table that each of five like queries returns into its result (a row can go into several results, some places stay empty) Opened on its own, the page shows the exercise named after # in the address (exercises.html#delete). Everything is checked in the browser, so the page works without a server or internet, also when the deck is packed into one file (make-single-file.ps1 turns the iframes into data: addresses; the name stays). The tables are the bi_four tables as the slides leave them after "Delete in parent table" (Henrik deleted, Pia in Law, Programming 1.01), and bi_four.room is new. The delete exercise is the exception: it has tables of its own (course and student_course, no schema, the students' names instead of their numbers), so it stands on its own and reads without looking up numbers (the user's choice). The trigger exercise starts from department_hist as the slides make it, before the example's updates. Every statement, result, error message and wrong answer that the feedback talks about was run in PostgreSQL (2026-11-11): the results and the messages are the ones it returns. The times continue the slides' story (the tables were made at 12:39:19). Built on the exercises of SQL in practice III (widgets/exercises.html there): the same look, grids, dropdowns, blanks and buttons; the chips are dragged as in the quizzes of Database Theory II and III (with a mouse or a finger, or click a chip and then the place where it goes).
