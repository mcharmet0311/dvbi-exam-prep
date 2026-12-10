# 6 · Cleanup

Returns the droplet to how it was before the exercises. Copy `ex_requests.py` (and anything else you want to keep) to your own computer first: in Positron's Explorer, right-click the file → *Download…*

1. Cron: if you did exercise 11, make sure your own jobs are back (the backup is deleted in step 3).

```bash
crontab -l                    # must not show the "Exercise 11" job
crontab /root/ex/crontab_backup.txt     # only if it still does
```

2. Postgres: if you did exercise 12, drop the exercise schema (in DBeaver, or in the droplet terminal):

```bash
docker exec postgres psql -U postgres -c "drop schema if exists ex_api cascade;"
```

3. Files: close the folder in Positron first (*File → Close Folder*), then:

```bash
cd /root
rm -rf /root/ex
```

4. Check:

```bash
ls -d /root/ex                # No such file or directory
crontab -l                    # your jobs as before
docker exec postgres psql -U postgres -At -c \
  "select count(*) from information_schema.schemata where schema_name = 'ex_api'"  # 0
```

Nothing else was changed: no global Git settings (Bob's name was set only inside `ex-bob`), no containers, images or volumes, and `/root/dvbi` was only read. uv's download cache in `/root/.cache/uv` is shared with `/root/dvbi`; leave it.
