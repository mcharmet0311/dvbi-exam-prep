# 1 · Where to look + core terms

Covers Database Theory I–IV: lectures 6 (ER and normalization), 8 (dimensional modeling + quiz), 10 (hierarchies, SCD, other dimensions), 12 (four-step process, retail, inventory, procurement). The SQL is in the SQL cheatsheet (Day 4); chapter 5 here has the SCD2 SQL you need for Q2.

## Which chapter for which exam task

| Exam task (style of mock Q2) | Chapter |
|---|---|
| "Describe the four steps of the dimensional design process" | 3 (four steps) + 6 (answer template) |
| **Build a star schema in SQL + SCD2 move + "city on the day of the sale" query** | **6 (the full script: copy and adapt)** |
| Design a star schema: which tables, keys, PK/FK | 3 (facts), 4 (dimensions) |
| Which fact table type? Additive or not? | 3 |
| Surrogate, natural, durable, degenerate, compound key | 2 (ER keys), 4 (dimension keys) |
| Missing values, "not happened yet" dates | 3 (`-1`), 4 (unknown rows) |
| Star vs snowflake, conformed dimensions, bus matrix | 4 |
| Hierarchies, bridge tables, outriggers, junk/causal/multivalued | 4 |
| SCD type 0–7: define, choose, apply | 5 |
| How SCD2 works in SQL, "as is" vs "as was" | 5 |
| "Explain why SCD1 gives a different result" | 5 + 6 (answer template) |
| Normalize a table to 3NF, cardinality, identifying relationships | 2 |

## Core terms in one line each

| Term | Meaning |
|---|---|
| Fact table | Measurements of a business process (numbers) + foreign keys to the dimensions. Long and narrow |
| Dimension | The context of a fact: who, what, where, when, why, how. Descriptive text, wide |
| Grain | What one row of the fact table is, e.g. "one product on one receipt" |
| Measure / fact | A number in the fact table, e.g. quantity, amount |
| Surrogate key (SK) | A key made in the data warehouse, meaningless outside it (often `serial`) |
| Natural key (NK) | The key from the source system (product number, receipt number) |
| Durable key | Stays the same for one real-world thing across all its SCD2 rows |
| Degenerate dimension (DD) | A dimension key in the fact table with no dimension table, e.g. receipt number |
| Compound key | A composite PK where every column is a foreign key (typical fact table PK) |
| Conformed dimension | One dimension shared by several fact tables, so they mean the same thing |
| Star schema | Fact table in the middle, one denormalized table per dimension |
| Snowflake schema | Dimension hierarchies normalized into several tables. Generally discouraged |
| SCD | Slowly changing dimension: how a dimension keeps (or not) history |
| "As is" / "as was" | Report with today's values / with the values valid when the fact happened |

## Traps

- The grain comes **before** dimensions and facts: every measure must be true at exactly that grain.
- Fact foreign keys should **never be NULL**: point to an "unknown"/"not happened yet" row (`-1`, `-888`, `-999`).
- A dimension has a **single-column** PK (surrogate). A fact table usually has a **compound** PK (or a surrogate).
- Semiadditive (stock levels, balances) must not be summed over time; nonadditive (prices, averages, temperatures) not summed at all.
- In SCD2 the fact points to the **surrogate key of the version** valid at the time of the fact, not to the natural key.
