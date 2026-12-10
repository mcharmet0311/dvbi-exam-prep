# Guide 3 · DBeaver

DBeaver runs on your own computer. The connections aren't synced, so set them up on each computer.

## §1 The three connections

New Database Connection (top left) → PostgreSQL → fill in → **Test Connection** (the first time: Download driver) → Finish.

| Connection | Host | Port | Database | User |
|---|---|---|---|---|
| Your own Postgres (container) | 104.248.112.183 | 5432 | postgres | postgres |
| Course personal database | 159.223.30.236 | 6432 | see Brightspace | see Brightspace |
| dvdrental (read-only) | 159.223.30.236 | 6432 | dvdrental | see Brightspace |

Brightspace → BL week 40–50 → 5.0 Connecting Postgres → `dvbi2026_logins.pdf`.
Rename a connection: right-click → Rename.

## §2 The password of your own Postgres

It's in a file on the droplet. In a Positron terminal connected to the droplet:

```
cat /root/dvbi/postgres/.env
```

The password from when the database volume was **first** created applies. Changing `.env` later doesn't change it.

## §3 Test

Right-click the connection → SQL Editor → New SQL script:

```
select * from actor;   -- dvdrental: 200 rows
```

For your own database, expand Databases → postgres → Schemas: `public` must be there.
ER diagram (for screenshots): right-click a schema → View Diagram.

## §4 Problems

| Error | Fix |
|---|---|
| `Connection refused` on 5432 | The postgres container is down: guide 4 §2 |
| `Connection timed out` | The droplet is off, or the Wi-Fi blocks the port: use your hotspot. Backup: `docker exec -it postgres psql -U postgres` on the droplet |
| `password authentication failed` | Read the password again (§2); watch out for spaces when pasting |
| The course database (6432) doesn't answer | It's the teacher's server: take a screenshot and use your own Postgres |
| `relation … does not exist` | Wrong schema or database: write `schema.table`, or `set search_path to schema;` |
