# 4 · Database container, error messages, mock exam

## Exercise 12 · A database container

Goal: run Postgres the way the lecture did, with a secret, a volume and a port. Uses the `postgres` image that's already on the droplet (no download). Port 5432 is taken by the course database, so use **5433** on the droplet.

1. Make `/root/ex/db/.env` with `POSTGRES_USER=postgres` and `POSTGRES_PASSWORD=ExPass123`.
2. Run `ex-db` from `postgres`: in the background, on `ex-net`, droplet port 5433 → container port 5432, variables from the `.env` file, the volume `ex-dbdata` at `/var/lib/postgresql`.
3. Read the logs until you see "database system is ready to accept connections".
4. Create a table and a row inside the container:

```
docker exec ex-db psql -U postgres -c "create table t (id int); insert into t values (1);"
```

5. Connect **from another container** on `ex-net` by name (a one-off container that deletes itself):

```
docker run --rm --network ex-net -e PGPASSWORD=ExPass123 postgres psql -h ex-db -U postgres -c "select * from t;"
```

   Why does `-h localhost` not work here?
6. Remove `ex-db` and create it again with the same command. Is the row still there? Why?
7. Remove it again and create it with the **same volume** but `POSTGRES_PASSWORD=Other456`. Which password works now? (Hint: Docker II, slide 19.)
8. Optional: connect DBeaver to `104.248.112.183:5433` (user postgres, your password).

Tidy: `docker rm -f ex-db && docker volume rm ex-dbdata`

## Exercise 13 · Error message drill

For each message, write the cause and the fix (no computer; then check with the cheatsheet, chapter 7).

1. `docker: Error response from daemon: Conflict. The container name "/ex-web" is already in use by container "3f2a…"`
2. `Bind for 0.0.0.0:8081 failed: port is already allocated`
3. `Error response from daemon: conflict: unable to delete ex-py:1.0.0 (must be forced) - container 9b1c… is using its referenced image`
4. `python: can't open file '//hello.py': [Errno 2] No such file or directory` after `docker exec ex-pybox python hello.py` in a container whose working directory is `/`
5. `ModuleNotFoundError: No module named 'requests'`
6. `KeyError: 'EX_COLOR'` from `os.environ["EX_COLOR"]` in a Compose container
7. `connection to server at "127.0.0.1", port 5432 failed: Connection refused` from a script in the python container
8. `failed to resolve host 'postgres': Temporary failure in name resolution` from a uv script on the droplet
9. `no configuration file provided: not found`
10. `service "web" refers to undefined volume html: invalid compose project`
11. `pull access denied for ex-py, repository does not exist or may require 'docker login'`
12. `docker ps -a` shows `Exited (0) 2 seconds ago` for a container started with `docker run -d --name box alpine sh`

## Exercise 14 · Mock exam Question 1 (timed: 55 min)

Do Question 1 of `course_material/part_2_backend/19_mock_exam/Mock exam.pdf` (1.1–1.4) as at the exam: clock on, only the cheatsheet, write the answers (commands, files, screenshots) in a Word document.

Get the two files onto the droplet. From the **PC** terminal in Positron, in the project folder:

```
ssh dvbi "mkdir -p /root/mock_exam/data"
scp course_material/part_2_backend/19_mock_exam/dockerfile_mock_exam course_material/part_2_backend/19_mock_exam/fun_mock_exam.py dvbi:/root/mock_exam/
```

(Or create them in Positron on the droplet and paste the content.)

Afterwards, run the script twice more: what changes in the output, and where is `runs.csv` on the droplet? Then compare with the answers in chapter 5.

Tidy: in `/root/mock_exam`: `docker compose down`, then `docker rm -f tinyserver` (the final cleanup removes the rest).
