# Guide 4 · Docker on the droplet

Commands **on the droplet** (a Positron terminal connected via guide 2 §4). The course project is in `/root/dvbi` (`compose.yaml`) with the containers `postgres`, `python` and `dash`, on the network `dvbi_network`.

## §1 Quick health check

```
docker ps -a                 # all containers and their state
docker network ls            # networks
docker compose version       # is Compose there?
```

## §2 Start the course containers

```
cd /root/dvbi
docker compose up -d
docker compose ps
```

A container that stops right away? `docker logs <name>`: the last lines give the cause.

## §3 The Dash app in the browser

Open `http://104.248.112.183:8050`. In `docker ps`, the dash container must show `0.0.0.0:8050->8050/tcp`.

## §4 Problems

| Error | Fix |
|---|---|
| `Cannot connect to the Docker daemon` | `systemctl start docker`, then `systemctl status docker` |
| `port is already allocated` | `docker ps` shows which container has the port: choose another host port (`-p 8082:80`) or stop that container |
| `network … not found` / `declared as external` | `docker network create <name>`, or remove `external: true` in compose |
| `pull access denied` / `manifest unknown` | Wrong image name or tag: compare with `docker images` |
| `ModuleNotFoundError` in a container | The package is missing from the image: add it to the Dockerfile and rebuild with `docker build -t name:tag .` |
| The container exits at once (compose) | Give it something to run: `command: sleep infinity` |
| Dash doesn't show up | Is the port published? Does the app listen on `0.0.0.0` (not `localhost`)? |

## §5 Disk full or memory

```
df -h /                      # disk
docker system df             # what Docker takes up
free -m                      # memory (the droplet has 2 GB)
```

Clean up: `docker image prune`, `docker container prune`, `docker builder prune`.
**Never** `docker volume prune`: that deletes the database.
Low on memory: stop containers you don't need with `docker stop <name>`.
