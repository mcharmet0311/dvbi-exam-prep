# 5 · Update, delete, triggers, indexes

## Update

```
update bi_four.course
set course_name = 'Programming 1.01',
    last_update = default                 -- back to the column's default (now)
where course_id = 1;                      -- without where: EVERY row

update bi_four.student
set department_code = 3
where department_code is null;            -- not "= null"

-- a value from another table: with from …
update bi_four.student
set department_code = d.department_code
from bi_four.department d
where d.department_name = 'Medicine' and student_name = 'Henrik';

-- … or with a subquery (must return exactly one value)
update bi_four.student
set department_code = (select d.department_code from bi_four.department d
                       where d.department_name = 'Medicine')
where student_number = 4;                 -- prefer the PK: names can repeat
```

Run the `where` as a `select * from … where …` first to see which rows will change.

## Delete

```
delete from bi_four.student_course sc     -- 1. children (the table with the FK)
where sc.student_number = (select s.student_number from bi_four.student s
                           where s.student_name = 'Henrik');

delete from bi_four.student s             -- 2. then the parent
where s.student_name = 'Henrik';
```

- The other order fails: *update or delete on table "student" violates foreign key constraint … on table "student_course"*.
- `delete from t;` empties the table (the table stays; `drop table` removes it).
- If several rows match the subquery, use `in (select …)` instead of `=`.
- Not in the lectures: `on delete cascade` on a FK deletes the children automatically.

## Triggers: keep a history table (SCD type 7)

The lecture pattern: a **type 1 table** (current values, updated normally) and a **type 2 history table**. A trigger on the type 1 table closes the old history row and inserts a new one on every relevant change. Two steps: the function, then the trigger.

```
-- the history table (type 2)
create table bi_four.department_hist (
    department_hist_sk      serial primary key,
    department_code_durable integer references bi_four.department (department_code),
    department_name         varchar(255),
    department_location     varchar(255),
    effective_date          timestamp,
    ineffective_date        timestamp,
    current_indicator       boolean
);

-- 1. the trigger function
create or replace function log_department_changes()
    returns trigger
    language plpgsql
    as
$$
begin
    if new.department_name <> old.department_name then
        -- close the current history row
        update bi_four.department_hist
        set ineffective_date = now(),
            current_indicator = '0'
        where department_hist_sk =
              (select max(department_hist_sk)
               from bi_four.department_hist dh
               where dh.department_code_durable = old.department_code);
        -- insert the new version
        insert into bi_four.department_hist (department_code_durable, department_name,
            department_location, effective_date, ineffective_date, current_indicator)
        values (old.department_code, new.department_name,
                old.department_location, now(), '9999-12-31', '1');
    end if;
    return new;
end;
$$;

-- 2. the trigger
create or replace trigger department_name_changes
    before update
    on bi_four.department
    for each row
    execute function log_department_changes();

-- test: a normal update now also writes the history
update bi_four.department set department_name = 'Data Science'
where department_code = 1;
select * from bi_four.department_hist order by department_hist_sk;
```

| Part | Meaning |
|---|---|
| `old` / `new` | The row before / after the update (only inside the function) |
| `<>` | Different from. Watch out: if the old value is NULL, `<>` isn't true; use `is distinct from` |
| `return new` | The row that the update then writes to the table |
| `before update … for each row` | Row-level: runs once per updated row, before the write. Statement-level runs once per statement |
| `execute function` / `execute procedure` | Same thing (the course uses both) |
| `max(…_sk)` | The newest history row of this durable key = the current one |

- The history table needs a first row per entity before the first update (insert the current values with `current_indicator = '1'`).
- To watch several columns: `if new.a <> old.a or new.b <> old.b then`, and insert `new.` for every column.
- Dates instead of timestamps: `current_date` instead of `now()`.
- Remove: `drop trigger department_name_changes on bi_four.department;` then `drop function log_department_changes();`.

## Indexes

```
create index idx_department_name on bi_four.department (department_name);
create index idx_line_chapter on bi_five.training (line, chapter); -- 2 columns
drop index bi_four.idx_department_name;                            -- schema.index

explain analyze select * from bi_five.turkers order by phone;      -- plan + time
```

- An index speeds up `where` / `order by` / joins on that column, but costs storage and makes inserts and updates slower.
- PostgreSQL creates one automatically for every primary key and unique constraint. Default type: B-tree.
- Index the columns you often filter or sort on, mainly in large tables, not every column.
- In `explain analyze`: *Seq Scan* = reads the whole table; *Index Scan* = uses an index. Compare *Execution Time*. One run says little: timings vary.
- DBeaver: schema → *Indexes* (F5 to refresh) → double-click shows the columns and the SQL.
