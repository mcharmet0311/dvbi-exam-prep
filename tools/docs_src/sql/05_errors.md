# 6 · Error messages and DBeaver

## Error → cause → fix

| Error (PostgreSQL) | Cause | Fix |
|---|---|---|
| `relation "x" does not exist` | Table not created, wrong name, schema missing, or connected to another database | Write `schema.table`; check the Database Navigator; refresh (F5) |
| `relation "x" already exists` | Ran `create` twice | `create … if not exists`, or `drop table if exists` first |
| `column "x" does not exist` | Typo; a text value in double quotes (`"Aarhus"`); an alias from `select` used in `where` | Single quotes for text; repeat the expression in `where` |
| `column "c.name" must appear in the GROUP BY clause or be used in an aggregate function` | A non-aggregated column missing in `group by` | Add it to `group by` |
| `aggregate functions are not allowed in WHERE` | `where sum(x) > 10` | Use `having` |
| `column reference "x" is ambiguous` | The column is in two joined tables | Prefix with the alias: `s.x` |
| `syntax error at or near "…"` | Missing/extra comma (often a comma before `)` or before `from`), missing `;` between statements, a keyword as a name | Look just **before** the word shown |
| `duplicate key value violates unique constraint "x_pkey"` | The PK value already exists; or you inserted your own numbers in a `serial` column | Use `default` for serial; check what's in the table |
| `insert or update on table "child" violates foreign key constraint` | The parent row doesn't exist (yet) | Insert the parent first; check the value |
| `there is no unique constraint matching given keys for referenced table "x"` | The FK points to a column that isn't the PK (or unique) of x on its own: e.g. one half of a composite PK, or the natural/durable key of an SCD2 dimension | Reference the surrogate key (`serial primary key`); give the durable key no FK |
| `column "x" is of type integer but expression is of type text` | `insert … values` without a column list: the values land in the wrong columns | Always write the column list: `insert into t (a, b, c) values …` |
| `INSERT has more expressions than target columns` | More values than columns (in the list or the table) | Match the values to the column list |
| `update or delete on table "parent" violates foreign key constraint … on table "child"` | Children still point to the row | Delete the children first |
| `cannot drop table x because other objects depend on it` | A FK or a view uses it | Drop the child/view first, or `drop … cascade` |
| `null value in column "x" … violates not-null constraint` | No value for a `not null` column (also when you left it out of the insert) | Give a value |
| `new row … violates check constraint "x"` | The value breaks the check rule | Fix the value |
| `value too long for type character varying(n)` | Text longer than n | Shorten it or make the column bigger |
| `invalid input syntax for type integer / date` | `'abc'` into a number; a date not in `YYYY-MM-DD` | Fix the value or format |
| `operator does not exist: integer = text` | Comparing a number with text | Remove the quotes or cast: `x::int` |
| `more than one row returned by a subquery used as an expression` | `= (select …)` returned several rows | Make the subquery return one row, or use `in (select …)` |
| `cannot change name of view column` | `create or replace view` with other columns | `drop view` first, then `create view` |
| `current transaction is aborted, commands ignored until end of transaction block` | An earlier error in manual-commit mode | Roll back (DBeaver toolbar), or switch to auto-commit |
| `division by zero` | Dividing by a 0 value | `x / nullif(y, 0)` |

## DBeaver

| Task | How |
|---|---|
| New SQL editor on a database | Select the connection → *SQL Editor → New SQL script* (Ctrl+]) |
| Run the statement under the cursor | Ctrl+Enter (Mac: ⌘+Enter) |
| Run the whole script | *Execute SQL Script*: Alt+X (Mac: ⌥X) |
| See new tables / views / indexes | Right-click the schema → *Refresh* (F5) |
| Table data / structure | Double-click the table → *Data* / *Properties* tab |
| ER diagram | Right-click the schema → *View Diagram* (or the table's *Diagram* tab) |
| Format the SQL | Ctrl+Shift+F |
| Comment lines | Ctrl+/ |
| Commit mode | Toolbar: *Auto-commit* (default) vs manual. In manual mode, *Commit* or nothing is saved |

Screenshots for the hand-in: the SQL and the result grid together, with the column headers; for the ER diagram, make sure every FK line shows.

Comments: `-- to the end of the line`, `/* several lines */`.
