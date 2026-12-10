# 2 · Containers

## docker run: the template

```
docker run -d --name NAME --network NET -p 8081:80 -v VOLUME:/data -e KEY=value IMAGE[:TAG] [COMMAND]
```

| Flag | Meaning |
|---|---|
| `-d` | Detached: runs in the background, the terminal is free |
| `-i` / `-t` / `-it` | Keep input open / give it a terminal. `-dit … bash` keeps a shell container running |
| `--name x` | Container name (must be unique; otherwise Docker invents one like `nice_solomon`) |
| `-p 8081:80` | Publish: droplet port 8081 → container port 80. Several `-p` are allowed |
| `-v data:/data` | Mount the **volume** `data` at `/data` |
| `-v /root/app:/app` | **Bind mount** the droplet folder `/root/app` at `/app` |
| `-e HOST=0.0.0.0` | Environment variable in the container |
| `--env-file ./postgres/.env` | All variables from a file |
| `--network net` | Connect to a network when it is created |
| `-w /app` | Working directory for the command |
| `--rm` | Delete the container automatically when it stops (good for one-off runs) |
| `--restart unless-stopped` | Start again after a crash or reboot (general Docker, not used in the course) |
| `IMAGE COMMAND` | Everything after the image is the command. Without it: the image's default command |

Course examples:

```
docker run -dit --name python -v data:/data astral/uv:python3.14-trixie-slim bash
docker run -d --name dash -p 8050:8050 -e HOST=0.0.0.0 -v app_data:/app astral/uv:python3.14-trixie-slim uv run --with dash --with pandas /app/app.py
docker run -d --name postgres -p 5432:5432 -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=… -v postgres_data:/var/lib/postgresql postgres
docker run -d --name tinyserver --network mock_examnet -p 8081:80 nginx:1.27-alpine
```

`docker run` downloads the image if it is missing. `docker pull IMAGE` only downloads.

## Inside a running container

| Command | Does |
|---|---|
| `docker exec -it NAME bash` | Open a shell in the container (`sh` on alpine images). `exit` to leave |
| `docker exec NAME python /app/x.py` | Run one command from the droplet, output shown on the droplet |
| `docker exec -w /app NAME python x.py` | Same, with `/app` as working directory (relative paths work) |
| `docker exec NAME cat /data/file.txt` | Read a file in the container |
| `docker logs NAME` / `docker logs -f NAME` | Output of the main command (`-f` follows; Ctrl+C stops following) |
| `docker inspect NAME` | All settings as JSON (mounts, networks, IP, env) |
| `docker stats --no-stream` | Memory and CPU per container |
| `docker cp file.txt NAME:/tmp/` | Copy a file in (or out: `NAME:/path .`) |

`docker exec` starts in `/` unless you give `-w`, so `python x.py` fails with "can't open file '//x.py'".

## States and lifecycle

| Command | From → to |
|---|---|
| `docker run` | (nothing) → Up |
| `docker stop NAME` | Up → Exited |
| `docker start NAME` | Exited → Up |
| `docker restart NAME` | Up → Up (same container, files kept, env **not** re-read) |
| `docker pause` / `unpause NAME` | Up ↔ Up (Paused) |
| `docker rm NAME` | Exited → removed (`rm -f` also stops a running one) |
| Command finished | Up → Exited (0 = OK, other code = error) |

- `docker ps` shows running (and paused) containers; `docker ps -a` also the exited ones.
- Files written **in the container's own file system** survive `stop`/`restart`, but are lost at `docker rm`. Files in a volume or bind mount survive.
- Help: `docker help`, `docker help run`, `docker run --help`.
