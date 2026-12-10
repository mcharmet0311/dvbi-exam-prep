# 7 · Cleanup

Everything from these exercises is in the schema `ex_sql`: the tables, the view, the trigger function, the trigger and the indexes. One statement removes all of it:

```
drop schema if exists ex_sql cascade;
```

Check that it's gone (should return no rows):

```
select schema_name from information_schema.schemata where schema_name = 'ex_sql';
```

Refresh the database in DBeaver (F5). Nothing else was created: no containers, volumes or files on the droplet.
