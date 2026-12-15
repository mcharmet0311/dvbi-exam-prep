# 6 · Cleanup

On the droplet, in this order (each line only removes what these exercises made):

```
docker rm -f ex-web ex-tickets
docker rmi ex-tickets:1.0.0 nginx:alpine
docker network rm ex-net
docker volume rm ex-vol
docker exec -it postgres psql -U <your user> -c "drop schema if exists ex_trial cascade;"
rm -rf /root/ex
```

- Run the `drop schema` in DBeaver instead if that's easier: `drop schema if exists ex_trial cascade;`
- Never `docker volume prune`: it would also delete `postgres_data`.
- Check: `docker ps -a`, `docker images`, `docker network ls` and `docker volume ls` show only what was there before (dash, python, postgres; bridge, host, none, dvbi_network; app_data, data, postgres_data).

Locally, `ex_dash/trial/` can stay as a reference, like the mock solutions.
