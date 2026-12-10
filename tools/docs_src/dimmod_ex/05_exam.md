# 5 · Exam level

## Exercise 14 · Bus matrix (extra, 15 min)

A gym chain wants a data warehouse for these business processes: membership sign-ups, check-ins at the door, class bookings, a monthly snapshot of memberships, and the sale of drinks and bars in the gym shops.

Candidate dimensions: date, member, center, membership plan, class, product, employee.

1. Fill in the bus matrix (X where a process uses a dimension). Write the grain of each process next to it.
2. Which dimensions are conformed across most processes? Why is it important that they are the *same* tables?
3. Management wants to compare the number of check-ins with shop revenue per center per month. Why must you **not** join the check-in fact table directly to the shop sales fact table on `member_key` and `date_key`? How do you do it instead?

## Exercise 15 · A full Q2 in DBeaver: PageTurn (core, timed 50 min)

Do this like the exam: clock on, cheatsheet allowed, write the answers and screenshots in a Word document. Work in your own Postgres in DBeaver, in the schema **`ex_dm`**.

*PageTurn* has three bookshops. Management wants to analyse sales: how many items of each product each shop sells each day, and the revenue. Five receipt lines:

| Receipt | Date | Shop | City | Product | Category | Quantity | Unit price (DKK) |
|---|---|---|---|---|---|---|---|
| R501 | 2027-02-10 | PageTurn Center | Aarhus C | Dune | Fiction | 1 | 120 |
| R501 | 2027-02-10 | PageTurn Center | Aarhus C | Bookmark | Accessories | 2 | 15 |
| R502 | 2027-02-11 | PageTurn Harbour | Aalborg C | Dune | Fiction | 2 | 120 |
| R503 | 2027-02-11 | PageTurn Station | Odense C | SQL Basics | Non-fiction | 1 | 250 |
| R504 | 2027-02-20 | PageTurn Harbour | Aalborg C | Bookmark | Accessories | 4 | 15 |

1. Describe the four steps of the dimensional design process for PageTurn's sales.
2. Create the schema `ex_dm` with a star schema with PKs and FKs. The shop dimension is SCD type 2. Insert the five lines and the dimension rows they need. Screenshot the fact rows and the ER diagram.
3. On 1 March 2027 *PageTurn Harbour* moves from Aalborg C to Nørresundby. Record the move. Screenshot the shop dimension.
4. Insert receipt R505 on 2027-03-05 at PageTurn Harbour: 1 × SQL Basics at 250. Then write a query for the revenue per city, where each sale counts for the city the shop was in on the day of the sale. Screenshot the result.
5. Write a second query: revenue per city with each shop's **current** city.
6. Explain briefly why the query from 4 would give a different result if the move had been recorded as SCD type 1.

Check: the query from 4 returns four cities; their total is 950 DKK.

Afterwards compare with the answer in chapter 6, then run the cleanup (chapter 7).
