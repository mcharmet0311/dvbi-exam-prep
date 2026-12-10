# Connecting to databases

_Source: Connecting with DBeaver.html — 13 slides_

## 1. Connecting to databases

## 2. Overview

1. PostgreSQL
2. DBeaver

## 3. Databases

- You will connect to three databases
- A database in your own PostgreSQL container
- Two databases hosted externally (by me)
  1. A database where you have read and write permissions
  2. A database (called ”dvdrental”) where you only have read permission
- In order to create hosted databases I
  - Used R to create databases, users, and passwords
  - Used connection pooling with pgbouncer
- You will connect to the PostgreSQL servers using the Database Management program DBeaver

## 4. What is DBeaver?

![DBeaver logo](Connecting with DBeaver_img/s04_1.png)

- Free Graphical User Interface (GUI) *database management tool*
- Supports a range of SQL implementations, for example MySQL, PostgreSQL, MariaDB, SQL Server and Azure Databases
- DBeaver will be installed locally on your computer
- You can connect DBeaver to multiple databases
- You will send commands from DBeaver to the database, and you will see the results in DBeaver
- Install DBeaver on your computer: https://dbeaver.io/download/

## 5. Login to databases

- You have your own user and password on the PostgreSQL server I host:
Brightspace → Content → Learning material → BL - week 40 - 50 → 5.0 Connecting Postgres → dvbi2026_logins.pdf
- You will also use these credentials to enter a database with tutorial data (the *dvdrental* database)
  - The dvdrental database is a widely used tutorial database for PostgreSQL → easier for you to find online tutorials using this data
- To access your own PostgreSQL server in your container, you have the username ”postgres” and the password you set when initializing your postgresql container
- Do not put any personal information on any of your databases

## 6. Database connections

![DBeaver, the database management tool, connects to three databases: the externally hosted dvdrental database and the externally hosted, but personal database (IP 159.223.30.236, port 6432), and your containerized database (IP of your droplet, port 5432)](Connecting with DBeaver_img/s06_2.png)

## 7. Overview of logins

| Type of connection | Host (IP) | Port | Database name | Username | Password |
|---|---|---|---|---|---|
| SQL database in your container with admin permission. | IP address of your digital ocean droplet | 5432 | postgres | postgres | The password for your postgresql container |
| Personal SQL database with read and write permission and hosted externally | 159.223.30.236 | 6432 | See brightspace for your database name | See brightspace for your username | See brightspace for your password |
| dvdrental database with only read permission and hosted externally | 159.223.30.236 | 6432 | dvdrental | See brightspace for your username | See brightspace for your password |

* It is important that you use the correct port number for the externally hosted databases. By using the correct port number, your connection will go through a load balancer, and we thereby avoid the external database getting overwhelmed by the many connections (it is a relatively small droplet that is hosting the database).

## 8. Connect to your external database with DBeaver (1/2)

1. Click ”New Database Connection” in the upper left corner of the DBeaver window

![The upper left corner of DBeaver 26: the menu bar and, first in the toolbar, the New Database Connection button](Connecting with DBeaver_img/s08_3.png)

1. Search for ”post”, select ”PostgreSQL” and click ”Next”

![Connect to a database, Select your database: the search box with post, and the PostgreSQL tile selected](Connecting with DBeaver_img/s08_4.png)

1. Keep the driver ”PostgreSQL” and click ”Next”

![Connect to a database, Select a driver: PostgreSQL standard driver selected, Google Cloud SQL - PostgreSQL and PostgreSQL (Old) below](Connecting with DBeaver_img/s08_5.png)

## 9. Connect to your external database with DBeaver (2/2)

1. Click ”Test Connection …”. The first time, DBeaver asks to download the driver: click ”Download”

![Driver settings, Download driver files: You are about to download files for PostgreSQL standard driver, with the button Download](Connecting with DBeaver_img/s09_6.png)

1. When it says ”Connected”, click ”OK” and then ”Finish”

![Connection test: Connected, Server PostgreSQL 14.24, Driver PostgreSQL JDBC Driver 42.7.13, with the button OK](Connecting with DBeaver_img/s09_7.png)

![Connection settings for PostgreSQL: Host 159.223.30.236, Port 6432, Database user159db, Username user159 and the password, with the buttons Test Connection and Finish](Connecting with DBeaver_img/s09_8.png)

IP address of the machine hosting PostgreSQL

The port on which you connect to PostgreSQL

Database name

Username

Password

## 10. Query your personal, but external database from DBeaver

1. In ”Connections”, right click your connection → ”SQL Editor” → ”New SQL script”

![Right click on the connection user159db in Connections: the menu with SQL Editor, and its submenu with Open SQL script, Last edited SQL script, New SQL script and Open SQL console](Connecting with DBeaver_img/s10_9.png)

1. In the SQL editor, write `SELECT * FROM test_table;` and press the run button

![The SQL editor of user159db with SELECT * FROM test_table; and the run button to the left of the first line](Connecting with DBeaver_img/s10_10.png)

1. If you see the result below, you have made a successful query to your database from DBeaver!

![The result tab test_table 1: the column column1 with the value Hello world](Connecting with DBeaver_img/s10_11.png)

## 11. Connect to the dvdrental database

1. Make a new connection using the same IP address and port as before
2. Change the database name to ”dvdrental”
3. Use your user and password
4. After the connection is established, you can rename the connection: right click on the connection → ”Rename”

![The Rename Connection dialog with the new name user159_dvdrental](Connecting with DBeaver_img/s11_12.png)

![Connections with user159_dvdrental and user159db, both at 159.223.30.236:6432](Connecting with DBeaver_img/s11_13.png)

![Connection settings for the dvdrental database: Host 159.223.30.236, Port 6432, Database dvdrental, Username user159 and the password](Connecting with DBeaver_img/s11_14.png)

The dvdrental database name

Your username

Your password

## 12. Query the dvdrental database public schema

Fetch the ”actor” table: `SELECT * FROM actor;`

![The SQL editor of user159_dvdrental with SELECT * FROM actor;](Connecting with DBeaver_img/s12_15.png)

If you see a result like the one below, you have made a successful query to the dvdrental database

![The result tab actor 1 with actor_id, first_name, last_name and last_update: 1 Penelope Guiness, 2 Nick Wahlberg, 3 Ed Chase and so on; 200 rows fetched](Connecting with DBeaver_img/s12_16.png)

You can also point-and-click to investigate all the tables in the ”dvdrental” database

![Connections: user159_dvdrental, Databases, dvdrental, Schemas bi_five, depot_o, dim_mod and public, and the tables of public: actor, address, category, city, country, customer, film, film_actor, film_category, inventory, language, payment, rental, staff and store](Connecting with DBeaver_img/s12_17.png)

## 13. Connect to the PostgreSQL server in your container

- Assignment
  - Create a new connection to your containerized PostgreSQL
  - Verify that you have a ”schema” called ”public” by expanding the folder tree as in the previous slide.
