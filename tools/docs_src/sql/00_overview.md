# 1 · Where to look + the rules that matter

Covers SQL in practice I–IV: lecture 7 (select, data types), 9 (constraints and relationships), 11 (joins and views), 13 (update, delete, triggers, like, indexes). PostgreSQL in DBeaver. The star schema / SCD2 script for Q2 is in the **dimensional modeling cheatsheet, chapter 6**.

## Which chapter for which task

| Task | Chapter |
|---|---|
| Create a schema, tables, PK/FK, constraints; insert rows | 2 |
| Data type for a column (text, numeric, date, boolean, serial) | 2 |
| Filter, sort, distinct, limit, `like`, `between`, `is null` | 3 |
| Count / sum / average per group, filter groups (`having`) | 3 |
| New column from a condition (`case when`), calculations | 3 |
| Combine tables: inner / left / right / full join | 4 |
| Save a query as a view | 4 |
| Change or remove rows (`update`, `delete`), FK order | 5 |
| Trigger that keeps a history table (SCD type 7) | 5 |
| Index, `explain analyze` | 5 |
| An error message you don't understand; DBeaver how-to | 6 |

## Write order vs run order

| You write | PostgreSQL runs |
|---|---|
| 1 `select` | 1 `from` (+ joins) |
| 2 `distinct` | 2 `where` |
| 3 `from` | 3 `group by` |
| 4 `where` | 4 `having` |
| 5 `group by` | 5 `select` |
| 6 `having` | 6 `distinct` |
| 7 `order by` | 7 `order by` |
| 8 `limit` | 8 `limit` |

Consequences:

- An alias made in `select` can't be used in `where` or `having` (they run before `select`). It **can** be used in `order by`.
- `where` filters rows before grouping; `having` filters groups after grouping. Aggregates (`sum`, `count`…) only in `having`, never in `where`.
- Every column in `select` must be in `group by` or inside an aggregate.

## Ten traps

1. Text in **single quotes** `'Aarhus'`. Double quotes are for names: `"Total sales"`. `where city = "Aarhus"` gives *column "Aarhus" does not exist*.
2. `= null` never matches: use `is null` / `is not null`.
3. `count(*)` counts rows; `count(column)` skips NULLs; `count(distinct column)` counts different values.
4. After a `left join`, count a column of the **right** table: `count(o.order_id)`, so customers without orders get 0, not 1.
5. Integer division truncates: `7/2` = 3. Write `7/2.0` or `7::numeric/2`.
6. `between a and b` includes both ends. For timestamps, `'2026-12-01' and '2026-12-02'` stops at 2 Dec 00:00:00.
7. `update`/`delete` without `where` changes **every** row.
8. A FK blocks: inserting a child before its parent, and deleting a parent that still has children. Create/insert parents first, delete children first.
9. Unquoted names are lowercased: `create table BI.Books` makes `bi.books`.
10. Without `order by`, the row order is random (an updated row often moves to the end).
