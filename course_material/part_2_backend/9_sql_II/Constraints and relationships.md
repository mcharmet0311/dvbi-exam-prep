# Constraints and relationships

_Source: Constraints and relationships.html — 26 slides_

## 1. Constraints and relationships

## 2. Overview

1. Constraints
2. Inspecting DB using DBeaver
3. Types of relationships
4. Exercises

## 3. Data integrity - purpose

- The SQL database should ensure data is stored correctly: *Data integrity*
- Failure of data integrity: Inconsistent data and questioning the validity of the data
- To ensure data integrity we can provide *integrity constraints*
- We will consider the following constraints: **check**, **primary key**, **not null**, **unique**, and **foreign key** as well as the **serial** property related to primary keys1

Click **here** for PostgreSQL documentation on constraints.

1. The examples use the *bi* schema from SQL in practice I. Create it if your database does not have it, and delete the table *bi.books* from SQL in practice I if it is still there (an example creates a new *bi.books*):
```sql
create schema if not exists bi;
drop table if exists bi.books;
```

## 4. Check

- *Check*: Values must satisfy a Boolean (true/false) constraint1

Create an empty table

```sql
create table bi.sale (
    sale_id integer,
    sale_person_id integer,
    price numeric constraint positive_price check (price >= 0)
);
```

`positive_price`: the name of the constraint

`price >= 0`: the Boolean (true/false) constraint

Insert values

```sql
insert into bi.sale
    values(1, 1, 100);
```

Possible

```sql
insert into bi.sale
    values(2, 1, 0);
```

Possible

```sql
insert into bi.sale
    values(1, 1, -100);
```

ERROR: new row for relation "sale" violates check constraint "positive_price"

Structure of table

|  | sale_id | sale_person_id | price |
|---|---|---|---|
| 1 | 1 | 1 | 100 |
| 2 | 2 | 1 | 0 |

1. *Null* values do not fire a check constraint, as they cannot be deemed true or false: `price >= 0` is neither true nor false when the price is *null*, so the row is inserted

## 5. Primary Key

- *Primary key*: Must be unique and cannot contain *null* values

Create an empty table

```sql
create table bi.Student (
    student_id int primary key,
    student_name varchar(255),
    department_code int);
```

Insert values

```sql
insert into bi.Student
    values (1, 'Birgit', 2)
          ,(2, NULL, 1)
          ,(3, 'Pia', 3)
          ,(4, 'Henrik', 3);
```

Possible

```sql
insert into bi.Student
    values (NULL, 'Birgit', 2)
          ,(1, 'Anders', 1)
          ,(2, 'Pia', 3)
          ,(3, 'Henrik', 3);
```

ERROR: null value in column "student_id" of relation "student" violates not-null constraint

```sql
insert into bi.Student
    values (1, 'Birgit', 2)
          ,(1, 'Anders', 1)
          ,(3, 'Pia', 3)
          ,(4, 'Henrik', 3);
```

ERROR: duplicate key value violates unique constraint "student_pkey"

Structure of table

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | NULL | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

Delete the tableBefore the next slide The next slide creates *bi.student* again, with a *serial* column: delete this one first

```sql
drop table bi.Student;
```

## 6. Serial

- *Serial*: When a new row is inserted without a value for the column specified with *serial*, a new value is automatically inserted (typically increments with 1)
  - Uniqueness of values must be enforced with a *unique* or *primary key* constraint

Create an empty table

```sql
create table bi.Student (
    student_id serial primary key,
    student_name varchar(255),
    department_code int);
```

`serial`: automatically increments with new values

Insert values

```sql
insert into bi.Student
    values (default, 'Birgit', 2)
          ,(default, 'Anders', 1)
          ,(default, 'Pia', 3)
          ,(default, 'Henrik', 3);
```

`default`: PostgreSQL inserts the next value: 1, 2, 3, …Numbers of your own in a serial column? The counter behind the *serial* column only moves when PostgreSQL makes a value for *default* So if you insert numbers of your own, a later *default* can give a number that is already used, and the insert fails with a duplicate key

Structure of table

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

Delete the tableBefore the next example The Foreign Key slides create *bi.student* again: delete this one first

```sql
drop table bi.Student;
```

## 7. Composite primary key

- A composite primary key consists of multiple columns, and rows are uniquely identified across the columns holding the primary key

Create an empty table

```sql
create table bi.Student_course(
    student_number int,
    course_id int,
    accepted varchar(50),
    constraint PK_student_course primary key (student_number, course_id)
    );
```

`PK_student_course`: the name of the primary key constraint

`(student_number, course_id)`: the primary key is held by two columns

Insert values

```sql
insert into bi.student_course
    values (1, 2, 'Accepted')
          ,(1, 3, 'Not accepted')
          ,(2, 1, 'Accepted')
          ,(3, 4, 'Accepted')
          ,(3, 3, 'Awaiting')
          ,(4, 2, 'Not accepted');
```

Possible

```sql
insert into bi.student_course
    values (1, 2, 'Awaiting');
```

ERROR: duplicate key value violates unique constraint "pk_student_course"

Structure of table

|  | student_number | course_id | accepted |
|---|---|---|---|
| 1 | 1 | 2 | Accepted |
| 2 | 1 | 3 | Not accepted |
| 3 | 2 | 1 | Accepted |
| 4 | 3 | 4 | Accepted |
| 5 | 3 | 3 | Awaiting |
| 6 | 4 | 2 | Not accepted |

The values across *student_number* and *course_id* are unique for each row: student 1 can take course 2 and course 3, but not course 2 twice

Delete the tableBefore exercise 8 Exercise 8 creates *bi.student_course* again: delete this one first

```sql
drop table bi.Student_course;
```

## 8. Not Null

- *Null* indicates that a value is absent (not the same as zero)
- By default columns accept *null* values
- By using a *not null* constraint, a column will not accept *null* values
- For example a table containing personal identification numbers and names might have *not null* constraints on both columns

## 9. Unique - Alternate key

- The column holding an alternate key uniquely identifies instances in an entity, but is not chosen as the primary key
- We can create an alternate key by creating a *unique* constraint
  - A *unique* column still accepts *null*, even in several rows: add *not null* when every row must have a value

Create an empty table

```sql
create table bi.app_logins (
    employee_ID serial primary key,
    username varchar(100) not null,
    password varchar(100) not null,
    constraint AK_username unique(username));
```

`AK_username`: the name of the constraint

`username`: the column with the unique constraint

Insert values

```sql
insert into bi.app_logins
    values (default, 'Simon', 'sms123#dd')
          ,(default, 'Mette', 'myunbreakablepassword123')
          ,(default, 'Christian', 'mysecretpassword11$');
```

Possible

```sql
insert into bi.app_logins
    values (default, 'Mette', 'anotherpassword7');
```

ERROR: duplicate key value violates unique constraint "ak_username"

Structure of table

|  | employee_id | username | password |
|---|---|---|---|
| 1 | 1 | Simon | sms123#dd |
| 2 | 2 | Mette | myunbreakablepassword123 |
| 3 | 3 | Christian | mysecretpassword11$ |

## 10. Foreign Key

- If we have *referential integrity*, then the relations between tables are meaningful
- Foreign keys are used to maintain *referential integrity*
- A foreign key is a *referential constraint* - it is concerned with how data in one table relates to another table

## 11. Foreign Key

- *Foreign Key*: Any value in the column that holds the foreign key must exist in the column that the foreign key points to (references).1
- The foreign key must point to (reference) either a primary or a candidate key

Parent table, as on the Serial slide

```sql
create table bi.Student (
    student_id serial primary key,
    student_name varchar(255),
    department_code int);
```

```sql
insert into bi.Student
    values (default, 'Birgit', 2)
          ,(default, 'Anders', 1)
          ,(default, 'Pia', 3)
          ,(default, 'Henrik', 3);
```

Child table

```sql
create table bi.student_contact (
    student_id int primary key,
    City varchar(100),
    Phone varchar(100),
    constraint FK_student foreign key (student_id)
    references bi.Student(student_id));
```

`FK_student`: the name of the constraint

`(student_id)`: the foreign key column in the created table

`bi.Student(student_id)`: the table and column that the foreign key is pointing to

1. *Null* values can be inserted in the column holding the foreign key without triggering the constraint

## 12. Foreign Key

Insert values into the child table

```sql
insert into bi.student_contact
    values (2, 'Aarhus', '61818192')
          ,(3, 'Vejle', '51729824')
          ,(1, 'Aarhus N', '31838102')
          ,(4, 'Aarhus V', '55018190');
```

The two tables

|  | student_id | city | phone |
|---|---|---|---|
| 1 | 2 | Aarhus | 61818192 |
| 2 | 3 | Vejle | 51729824 |
| 3 | 1 | Aarhus N | 31838102 |
| 4 | 4 | Aarhus V | 55018190 |

bi.student_contact

The column that holds the foreign key

references

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.student

The column that holds the primary key

## 13. Foreign key and referential integrity

The two tables

|  | student_id | city | phone |
|---|---|---|---|
| 1 | 2 | Aarhus | 61818192 |
| 2 | 3 | Vejle | 51729824 |
| 3 | 1 | Aarhus N | 31838102 |
| 4 | 4 | Aarhus V | 55018190 |

bi.student_contact

The column that holds the foreign key

references

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.student

The column that holds the primary key

Insert into the child table

```sql
insert into bi.student_contact
    values(5, 'Aarhus V', '55008190');
```

ERROR: insert or update on table "student_contact" violates foreign key constraint "fk_student"

We cannot insert the value of 5 in the *student_id* column of the *student_contact* table: all the values of the column holding the foreign key must exist in the referenced column

## 14. Foreign key and referential integrity

The two tables

|  | student_id | city | phone |
|---|---|---|---|
| 1 | 2 | Aarhus | 61818192 |
| 2 | 3 | Vejle | 51729824 |
| 3 | 1 | Aarhus N | 31838102 |
| 4 | 4 | Aarhus V | 55018190 |

bi.student_contact

references

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.student

Delete from the parent table

```sql
delete from bi.student
where student_name = 'Birgit';
```

ERROR: update or delete on table "student" violates foreign key constraint "fk_student" on table "student_contact"

Deleting the row with Birgit breaks referential integrity: the value 1 in the column holding the foreign key would no longer exist in the referenced column

Delete from the child table

```sql
delete from bi.student_contact
where student_id = 1;
```

Possible

We can delete the row where *student_id* = 1 in the *student_contact* table: all the values of the column holding the foreign key still exist in the referenced column. Afterwards no row refers to Birgit, so she can be deleted from *bi.student* too

## 15. Inspecting ER diagram

- Right click on schema → ”View Diagram”
- After you have made changes to the database (e.g. created a table or made a new foreign key), you have to right click on the schema and push *refresh* in order to see the changes in the ER diagram
- Location of the foreign key is denoted with a black dot.
- Try it on the *bi* schema in your own database, with *student_contact* and *student*

![DBeaver's diagram of the table film in dvdrental: film in the middle with the primary key film_id, film_actor, film_category and inventory on the left and language on the right. The relation between inventory and film is clicked, so film_id is highlighted in both tables](Constraints and relationships_img/s15_1.png)

Primary key

Click relation for highlighting columns involved in foreign key

## 16. Inspecting a table

- Inspect a table by double-clicking on it (in the ER diagram or in ”Connections”)

![DBeaver's editor for the table student in the bi schema: the tabs Properties, Data and Diagram, the table name student and the owner user159, the pages Columns, Constraints and Foreign Keys on the left, and the columns student_id (serial4, not null, default nextval('bi.student_student_id_seq'::regclass)), student_name (varchar(255)) and department_code (int4)](Constraints and relationships_img/s16_2.png)

View the data in the table

View the ER diagram for the relations of the selected table

- Columns: Column data types, not null constraint, default values etc.
- Constraints: Such as primary keys and check constraints. The rows can be unfolded so you can see the columns involved
- Foreign Keys: Foreign keys in the table. The rows can be unfolded so you can see the columns involved

## 17. Identifying relationship

- The relation created on the Foreign Key slides is an identifying relationship because the primary key of the parent migrates to the child primary key. This relation is enforced by the foreign key in the *bi.student_contact* table.

The two tables

|  | student_id | city | phone |
|---|---|---|---|
| 1 | 2 | Aarhus | 61818192 |
| 2 | 3 | Vejle | 51729824 |
| 3 | 4 | Aarhus V | 55018190 |

bi.student_contact

Primary key and foreign key

references

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.student

Primary key

Delete the tablesBefore the next example The next example creates *bi.student* again: delete these tables first The child table goes first: PostgreSQL does not drop *bi.student* while *bi.student_contact* refers to it

```sql
drop table bi.student_contact;
drop table bi.Student;
```

## 18. Non-identifying mandatory relationship

- *Non-identifying mandatory relationship*: The parent entity’s primary key *must* occur in the child entity, but it does not identify the rows of the child entity uniquely (it is not part of the child’s primary key)

Parent entity

```sql
create table bi.Student (
    student_id serial primary key,
    student_name varchar(255),
    department_code int);
```

```sql
insert into bi.Student
    values (default, 'Birgit', 2),
           (default, 'Anders', 1),
           (default, 'Pia', 3),
           (default, 'Henrik', 3);
```

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

Child entity

```sql
create table bi.book_sales_order (
    book_sales_id serial primary key,
    student_id int not null,
    constraint FK_book_student_id foreign key (student_id)
    references bi.Student(student_id));
```

```sql
insert into bi.book_sales_order
    values (default, 2),
           (default, 2),
           (default, 1),
           (default, 2),
           (default, 3),
           (default, 4),
           (default, 3);
```

|  | book_sales_id | student_id |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 2 | 2 |
| 3 | 3 | 1 |
| 4 | 4 | 2 |
| 5 | 5 | 3 |
| 6 | 6 | 4 |
| 7 | 7 | 3 |

The *not null* makes the relation mandatory: the *student_id* column in the *book_sales_order* table must have values (cannot be *null*), and at the same time the values must exist in the *student_id* column of the *student* table

- Seen from the parent entity: one-to-many relationship
- Seen from the child entity: many-to-one relationship
- Removing the *not null* constraint → non-identifying *optional* relationship

Delete the tablesBefore the next example The next example creates *bi.student* again: delete these tables first The child table goes first: PostgreSQL does not drop *bi.student* while *bi.book_sales_order* refers to it

```sql
drop table bi.book_sales_order;
drop table bi.Student;
```

## 19. Non-identifying optional relationship

Parent entity

```sql
create table bi.Department (
    department_code serial primary key,
    department_name varchar(255));
```

```sql
insert into BI.Department
    values (default, 'Computer Science'),
           (default, 'Economics and Business Economics'),
           (default, 'Law'),
           (default, 'Medicine');
```

|  | department_code | department_name |
|---|---|---|
| 1 | 1 | Computer Science |
| 2 | 2 | Economics and Business Economics |
| 3 | 3 | Law |
| 4 | 4 | Medicine |

Child entity

```sql
create table bi.Student (
    student_id serial primary key,
    student_name varchar(255),
    department_code int,
    constraint FK_department foreign key (department_code)
    references bi.department(department_code));
```

```sql
insert into BI.Student
    values (default, 'Birgit', 2)
          ,(default, 'Anders', 1)
          ,(default, 'Pia', 3)
          ,(default, 'Henrik', null);
```

|  | student_id | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | NULL |

The column holding the foreign key can have cells with *null*, but only values existing in the referenced column (*department_code* in *bi.student* cannot take the value of e.g. 5)

Delete the tablesBefore exercise 8 Exercise 8 creates *bi.student* and *bi.department* again: delete these tables first The child table goes first: PostgreSQL does not drop *bi.department* while *bi.student* refers to it

```sql
drop table bi.Student;
drop table bi.Department;
```

## 20. Many-to-many relationship

Most difficult to implement: Cannot be implemented directly, so we need a junction table.

![ER diagram: the junction table books_authors with the composite primary key book_id and author_id, each a foreign key: book_id to the primary key id of books (with title and description), and author_id to the primary key id of authors (with name)](Constraints and relationships_img/s20_3.svg)

|  | id | title | description |
|---|---|---|---|
| 1 | 1 | SQL cookbook | Interesting read |
| 2 | 2 | SQL for beginners | Nice introduction |
| 3 | 3 | Advanced SQL | Good for the experienced user |

bi.books

foreign key

|  | book_id | author_id |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 1 | 3 |
| 3 | 2 | 2 |
| 4 | 3 | 1 |

bi.books_authors

The junction table

foreign key

|  | id | name |
|---|---|---|
| 1 | 1 | Lynn Beighley |
| 2 | 2 | Anthony DeBarros |
| 3 | 3 | Thomas Nield |

bi.authors

Many-to-many relation between the *books* and *authors* tables

## 21. Many-to-many relationship: the SQL

Books

```sql
create table bi.books (
    ID serial primary key,
    Title varchar(250),
    Description varchar(250));
```

```sql
insert into bi.books
    values (default, 'SQL cookbook', 'Interesting read')
          ,(default, 'SQL for beginners', 'Nice introduction')
          ,(default, 'Advanced SQL', 'Good for the experienced user');
```

Authors

```sql
create table bi.authors (
    ID serial primary key,
    Name varchar(250));
```

```sql
insert into bi.authors
    values (default, 'Lynn Beighley')
          ,(default, 'Anthony DeBarros')
          ,(default, 'Thomas Nield');
```

Junction table

```sql
create table bi.books_authors (
    book_ID int,
    author_ID int,
    constraint pk_books_authors primary key (book_ID, author_ID),
    constraint fk_authors foreign key (author_ID)
    references bi.authors(ID),
    constraint fk_book foreign key (book_ID)
    references bi.books(ID)
);
```

```sql
insert into BI.books_authors
    values (1, 2)
          ,(1, 3)
          ,(2, 2)
          ,(3, 1);
```

Delete the tablesBefore exercise 7 Exercise 7 creates these tables again: delete them first The junction table goes first: PostgreSQL does not drop *bi.books* or *bi.authors* while *bi.books_authors* refers to them

```sql
drop table bi.books_authors;
drop table bi.authors;
drop table bi.books;
```

## 22. Exercises I

1. Create a table (in e.g. your *bi* schema) with the name *employee* containing the columns *id*, *name* and *business_unit*. Let the *id* hold the primary key, and ensure that a new value is automatically inserted in this column when values in *name* and *business_unit* are inserted. Insert 4 rows in this table (you can decide what the values should be).
2. Create a table with the name *employee_contact* containing the columns *employee_id*, *phone* and *email*. Let the *employee_id* hold the primary key. Also, specify a foreign key from *employee_id* that references the *id* column in the *employee* table.
3. Insert one row of values in the *employee_contact* table that maintains referential integrity with the employee table. Which values of *employee_id* in the *employee_contact* table would not be allowed in your table?

## 23. Exercises II

1. Which tables in the *dvdrental* database have composite primary keys?
2. Find two identifying relations and one non-identifying mandatory relation in the *dvdrental* database.
3. What kind of relationship would we have between *film.language_id* and *language.language_id* if *film.language_id* were allowed to have null values?
4. Consider the many-to-many relation on the slide Many-to-many relationship. Write these tables in your bi schema, but also include the book ”Database Systems for real” and assume it is authored by Ramez Elmasri and Thomas Nield.

## 24. Exercises III

1. Write SQL queries such that you reproduce the tables, constraints, and values given below. Hint: Consider the order in which you create tables and remember that a black dot in a relation in the ER diagram signifies the location of the foreign key.

![ER diagram of four tables: department (primary key department_code; department_name, department_location), student (primary key student_number; student_name, department_code), student_course (primary key student_number and course_id; accepted) and course (primary key course_id; course_name, course_major). A dashed line goes from department_code in student to department, with a diamond at department and a black dot at student; solid lines go from student_number and course_id in student_course to student and course, with a black dot at student_course](Constraints and relationships_img/s24_4.svg)

|  | student_number | student_name | department_code |
|---|---|---|---|
| 1 | 1 | Birgit | 2 |
| 2 | 2 | Anders | 1 |
| 3 | 3 | Pia | 3 |
| 4 | 4 | Henrik | 3 |

bi.student

|  | course_id | course_name | course_major |
|---|---|---|---|
| 1 | 1 | Programming I | BSc in Computer Science |
| 2 | 2 | Principles of Economics | BSc in Economics |
| 3 | 3 | Distributed systems | BSc in Computer Science |
| 4 | 4 | Animal Law | BSc in Law |
| 5 | 5 | Biochemistry | BSc in Medicine |

bi.course

|  | department_code | department_name | department_location |
|---|---|---|---|
| 1 | 1 | Computer Science | Aarhus C |
| 2 | 2 | Economics and Business Economics | Aarhus V |
| 3 | 3 | Law | Aarhus C |
| 4 | 4 | Medicine | Aarhus C |

bi.department

|  | student_number | course_id | accepted |
|---|---|---|---|
| 1 | 1 | 2 | Accepted |
| 2 | 1 | 3 | Not accepted |
| 3 | 2 | 1 | Accepted |
| 4 | 3 | 4 | Accepted |
| 5 | 3 | 3 | Awaiting |
| 6 | 4 | 2 | Not accepted |

bi.student_course

## 25. Exercises IV

1. A coworker has begun registration of employees, their units, and potential customers in a table. The coworker’s script for constructing the table is on the next slide. Currently, the only restriction on the table is that the ”employee_id” column holds the primary key. The purpose is to be able to link employees in terms of their contact with a potential customer (i.e. the leads). For example, the initial table shows that the employee John Smith is within the ’Sales’ unit (the sales unit is located in ’Aarhus’), and he is the lead responsible for the contact with ’Danske Commodities’. Another example is Jane Morgan and Vicki Adams who are both leads on the potential customer ’Copenhagen Economics’, but Vicki Adams has the main responsibility for this contact. The relationship between the potential customers and the employees should be a many-to-many relationship. Your job is to bring the initial table into the third normal form.

## 26. Exercise 9: the coworker’s table

The coworker’s script

```sql
create table bi.leads(
    employee_id integer primary key,
    employee_name varchar(250),
    lead_responsible boolean,
    unit_name varchar(250),
    unit_city varchar(250),
    customer_id1 integer,
    customer_name1 varchar(250),
    customer_id2 integer,
    customer_name2 varchar(250),
    customer_id3 integer,
    customer_name3 varchar(250)
);

insert into bi.leads
    values (1, 'John Smith', 'TRUE', 'Sales', 'Aarhus', 1, 'Danske Commodities', null, null, null, null),
           (2, 'Vicki Adams', 'TRUE', 'Marketing', 'Copenhagen', null, null, 2, 'Copenhagen Economics', null, null),
           (3, 'Jane Morgan', 'FALSE', 'Marketing', 'Copenhagen', null, null, 2, 'Copenhagen Economics', null, null),
           (4, 'Dennis Shoemaker', 'TRUE', 'Business Intelligence', 'Aalborg', null, null, null, null, 3, 'Aalborg Portland');

select * from bi.leads;
```

|  | employee_id | employee_name | lead_responsible | unit_name | unit_city | customer_id1 | customer_name1 | customer_id2 | customer_name2 | customer_id3 | customer_name3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | John Smith | [v] | Sales | Aarhus | 1 | Danske Commodities | NULL | NULL | NULL | NULL |
| 2 | 2 | Vicki Adams | [v] | Marketing | Copenhagen | NULL | NULL | 2 | Copenhagen Economics | NULL | NULL |
| 3 | 3 | Jane Morgan | [ ] | Marketing | Copenhagen | NULL | NULL | 2 | Copenhagen Economics | NULL | NULL |
| 4 | 4 | Dennis Shoemaker | [v] | Business Intelligence | Aalborg | NULL | NULL | NULL | NULL | 3 | Aalborg Portland |
