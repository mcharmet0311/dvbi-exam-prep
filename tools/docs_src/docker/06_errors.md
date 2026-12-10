# 7 · Error messages

| Message (short) | Cause | Fix |
|---|---|---|
| `Conflict. The container name "/python" is already in use` | A container (maybe stopped) has that name | `docker rm -f python`, then run again |
| `Bind for 0.0.0.0:8050 failed: port is already allocated` | Another container publishes that droplet port | Other host port (`8051:8050`) or remove the other container |
| Browser shows nginx `403 Forbidden` | The bind-mounted folder is empty: the host path didn't exist, so Docker created an empty folder (often a relative `./html` in a compose file that sits in another folder) | Put `compose.yaml` next to the folder (relative paths start at the compose file's folder) or use the full path; `docker inspect <name>` → Mounts shows the real source |
| `bash: !: event not found` | In bash, `!` inside "double quotes" means "repeat an earlier command" (history expansion) | Use 'single quotes': `echo '<h1>Hi!</h1>' > index.html` |
| `env file /root/ex/.env not found` | `env_file: ./.env` is read relative to the compose file's folder, not your current folder | Move `compose.yaml` next to `.env`, or give the right path |
| `unable to delete python:1.1.0 (must be forced) - container … is using its referenced image` | A container (also a stopped one) uses the image | `docker rm` that container first, then `docker rmi` |
| `pull access denied for dash, repository does not exist` | Image name/tag doesn't exist locally or on Docker Hub (typo, wrong tag, not built yet) | `docker image ls`; build it or fix the name:tag |
| `Unable to find image 'x:latest' locally` | Normal: Docker downloads it next. Only a problem if followed by an error | Check name and tag |
| `python: can't open file '//x.py': [Errno 2] No such file or directory` | `docker exec` starts in `/`; path is wrong | `python /app/x.py` or `docker exec -w /app …` |
| `ModuleNotFoundError: No module named 'pandas'` | Package not in the image (or wrong image) | Add it to `RUN uv pip install --system …`, rebuild, re-create the container |
| `KeyError: 'POSTGRES_USER'` (or another key) | Container created without the `.env` variables | Add `env_file:` and run `docker compose up -d` |
| `connection to server at "127.0.0.1", port 5432 failed: Connection refused` (in a container) | `localhost` in a container is the container itself | Use host `postgres` (container name) |
| `failed to resolve host 'postgres': Temporary failure in name resolution` (on the droplet) | The droplet doesn't know container names | Use `localhost` and the published port |
| Browser: "can't connect" / "connection reset" | Wrong container port in `-p`, app listens on 127.0.0.1, container not running, or firewall | `docker ps` (PORTS), `docker logs`, `HOST=0.0.0.0`, check `-p HOST:CONTAINER` |
| Container shows `Exited (0)` right after start | Its command ended (e.g. `bash` without `-it`) | `-dit … bash` / `stdin_open: true` + `tty: true` |
| `Exited (1)` / `Exited (2)` | The program crashed / wrong command | `docker logs NAME` |
| `no configuration file provided: not found` | Not in the folder with `compose.yaml` | `cd` to it, or `-f path/compose.yaml` |
| `service "dash" refers to undefined volume dash` | Bind mount written without `./` | `./dash:/app` |
| `service "x" refers to undefined network y` / `network y declared as external, but could not be found` | Network missing in the top-level `networks:` / not created | Add it under `networks:` with `external: true` / `docker network create y` |
| `mapping key "HOST" already defined` | The same key twice | Remove the duplicate |
| `additional properties 'shared_volumes' not allowed` | Unknown key (typo) in compose.yaml | Use the right key (`volumes:`) |
| `yaml: line N: found character that cannot start any token` | A tab in YAML | Replace tabs with spaces |
| `unknown instruction: GIT` (build) | A line after a `\` that didn't continue (space after `\`, or `\` missing) | Make `\` the last character of the line |
| `failed to read dockerfile: open Dockerfile: no such file or directory` | No file named `Dockerfile` in the folder | `cd` to it, or `-f filename` |
| `E: Unable to locate package x` (build) | Typo, or `apt-get update` missing | `apt-get update && apt-get install -y x` |
| `permission denied while trying to connect to the Docker daemon socket` | Not root / not in the `docker` group | Run as root (`sudo`) |
| `Cannot connect to the Docker daemon … Is the docker daemon running?` | Docker isn't running | `systemctl start docker` |
| `no space left on device` | Disk full | Chapter 8 |

General method: `docker ps -a` (state) → `docker logs NAME` (why) → `docker inspect NAME` (settings).
