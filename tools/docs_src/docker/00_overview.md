# 1 · Where to look + core terms

## Which chapter for which task

| Exam task looks like… | Chapter |
|---|---|
| "Create a network called …" | 4 Networks and ports |
| "Run a container named … from image … so that it opens at droplet_ip:PORT" | 2 Containers + 4 Networks and ports |
| "Keep data / see a folder of the droplet in the container" | 3 Volumes and bind mounts |
| "Correct this Dockerfile / build an image called … with the tag …" | 5 Images and Dockerfiles |
| "Explain why this build step runs again" | 5 Images and Dockerfiles (cache) |
| "Write a compose.yaml that …" / "Start it with Docker Compose" | 6 Docker Compose |
| "Run the script in the container with … as the working directory" | 2 Containers (`exec -w`) + 6 (`working_dir`) |
| An error message | 7 Error messages |
| Disk full, low memory, removing things | 8 Cleanup and resources |

## Core terms (one line each)

| Term | Meaning |
|---|---|
| Image | A read-only bundle of files + metadata (layers). A template: many containers can be made from one image |
| Container | A running (or stopped) instance of an image, with its own file system, network interface and processes. Not a VM: it shares the host's kernel |
| Docker daemon (engine) | Background program that runs the containers. The `docker` CLI talks to it |
| Registry / Docker Hub | Where images are downloaded from (`docker pull`). `name` without a tag means `name:latest` |
| Tag | Version label after the colon: `python:1.0.0`, `nginx:1.27-alpine` |
| Layer | Each Dockerfile instruction makes a layer. Unchanged layers are reused (build cache) |
| Volume | Storage managed by Docker in `/var/lib/docker/volumes/<name>/_data`. Survives `docker rm` |
| Bind mount | A folder on the droplet that you choose, shown inside the container (`-v /root/x:/x`) |
| Network | Lets containers talk. On a network you create, containers reach each other **by name** |
| Port mapping | `-p HOST:CONTAINER`: traffic to the droplet's HOST port goes to the container's port |
| Dockerfile | Text file with build instructions (`FROM`, `RUN`, `COPY`, …) |
| Compose | `compose.yaml` describes all containers; `docker compose up -d` starts them all |
| `.env` | File with secrets, `NAME=value` per line (no spaces around `=`; `#` = comment). Read by `env_file:`; kept out of Git |
| Dangling image | An image without a name and tag (`<none>`/`<untagged>`) |
| Unused image | An image that no container (not even a stopped one) is created from |

## The traps that cost the most points

- A container **stops when its main command ends**. To keep a shell container alive: `docker run -dit … bash` or in Compose `stdin_open: true` + `tty: true` + `command: bash`.
- `-p 8081:80` is **droplet port : container port**. The container port is what the program listens on (nginx 80, Dash 8050, Postgres 5432).
- **`localhost` inside a container is the container itself.** From another container use the container name (on a shared, self-made network). From the droplet use `localhost:<published port>`.
- A path before the colon (`/root/x:/x`) is a **bind mount**, a name (`data:/data`) is a **volume**.
- The Dockerfile must be named exactly `Dockerfile`, or you must pass `-f <file>` to the build.
- A change in `.env` or `compose.yaml` only reaches the container after `docker compose up -d` (recreate). `docker restart` is **not** enough.
- Postgres reads `POSTGRES_USER`/`POSTGRES_PASSWORD` **only when it creates a new database** (empty volume). Changing the password in `.env` later doesn't change it in `postgres_data` (the log says "Skipping initialization").

## Linux on the droplet (lecture 1)

| Command | Does |
|---|---|
| `pwd` · `cd /root/x` · `cd ..` | Where am I · go to a folder · one level up |
| `ls -l` · `ls -a` | List with details · also hidden files (`.env`, `.git`) |
| `mkdir -p /root/x/logs` | Make a folder (and its parents) |
| `cp FILE /root/x/` · `mv FILE /root/x/` | Copy · move (or rename: `mv a.py b.py`) |
| `rm FILE` · `rm -r FOLDER` · `rmdir EMPTY` | Delete a file · a folder with contents · an empty folder |
| `cat FILE` · `nano FILE` | Show a file · edit it in the terminal (Ctrl+O save, Ctrl+X quit) |
| `docker rm -f a b c` | Remove several containers at once |
- Never run `docker volume prune` or `docker compose down -v` on the course project: that deletes the database.
