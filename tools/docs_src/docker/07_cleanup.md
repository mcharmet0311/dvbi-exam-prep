# 8 · Cleanup and resources

The droplet has about **2 GB RAM** and 48 GB disk. The course containers (python, dash, postgres) use about 120 MB together; the rest goes to Linux and Positron's server.

## Check

```
free -m                      # "available" column = what is left
docker stats --no-stream     # memory per container
df -h /                      # disk
docker system df             # disk used by images, containers, volumes, build cache
```

## Safe cleanup (the course project survives)

```
docker rm -f NAME                     # one container
docker stop NAME                      # free its RAM, keep it
docker rmi NAME:TAG                   # one image (no container may use it)
docker image prune -f                 # dangling images
docker builder prune -f               # build cache
docker container prune -f             # all STOPPED containers (running ones are kept)
docker network rm NAME                # one network
docker volume rm NAME                 # one volume (deletes its data!)
```

## Never on the course droplet

- `docker volume prune` / `docker system prune --volumes`: deletes unused volumes. If the course containers are down at that moment, `postgres_data` counts as unused → the database is gone.
- `docker compose down -v` in `/root/dvbi`.
- `docker rm -f $(docker ps -aq)`: removes **all** containers, also postgres, python and dash (fixable with `docker compose up -d` in `/root/dvbi`, but avoid it).

## If memory is low

- Stop what you don't need: `docker stop dash` (start again with `docker start dash`, or `docker compose up -d` in `/root/dvbi`).
- Close extra Positron terminals/windows connected to the droplet.
- Don't build big images while other heavy containers run.

## After the exam environment is changed

- Bring the course stack back: `cd /root/dvbi && docker compose up -d`, then `docker compose ps`.
- Run the checker on your computer: `uv run "cheatsheets_and_exam_prep/0 Setup/check_env.py"`.
