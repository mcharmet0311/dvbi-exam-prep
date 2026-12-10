# 7 · Cleanup when you're done

Only exercise 15 created anything: the schema `ex_dm` in your own Postgres. In DBeaver, in an SQL editor on the same connection:

```
drop schema if exists ex_dm cascade;
```

`cascade` also drops the tables inside the schema. Then refresh the connection in the Database Navigator (F5): `ex_dm` is gone, your other schemas are untouched.

Check:

```
select schema_name from information_schema.schemata order by 1;
```

`ex_dm` must not be in the list. No containers, networks or volumes were created, so there is nothing to clean up in Docker.
