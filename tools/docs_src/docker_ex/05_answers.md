# 5 · Answers

## Exercise 1

1. An image is a read-only template (files + metadata); a container is a running or stopped instance of it, with its own writable layer. Yes: many containers from one image.
2. A container stops when its main command ends. `alpine`'s default command is `sh`, which ends at once without input. `-it` keeps the input open, so `sh` waits; `-d` puts it in the background.
3. 8081 = droplet (host), 80 = container.
4. The container's own file system (lost at `docker rm`), a volume and a bind mount (both survive).
5. A path (`/…` or `./…`) before the colon = bind mount; a plain name = volume.
6. Default `bridge`: no, only by IP. Own network: yes, by container name.
7. `localhost` in a container is the container itself; Postgres runs in another container. Use host `postgres`.
8. It documents that the image uses port 8050. It does **not** publish the port: that's `-p`.
9. An image without name and tag (`<none>`/`<untagged>`). `docker image prune`.
10. The network already exists: Compose uses it and never creates or removes it. Without it, Compose creates a new network named after the folder (e.g. `dvbi_dvbi_network`), and the containers aren't on the one you meant.
11. No: `env_file` is read when the container is **created**. Run `docker compose up -d` (it re-creates the container).
12. `stop` ends the processes but keeps the container (files kept, `start` again). `rm` deletes the container and its own files.

## Exercise 2

1. Exited (0): only visible in `docker ps -a`.
3. `docker pause ex-life` → Up (Paused); `unpause` → Up; `stop` → Exited (137 or 0); `start` → Up; `restart` → Up.
4. Yes: restart keeps the container's files. Only `rm` deletes them.
5. `docker rm -f ex-life`. Then `docker start ex-life` → "No such container".
7. `docker help rm` or `docker rm --help`.

## Exercise 3

```
docker run -d --name ex-web -p 8081:80 nginx:alpine
curl -I http://localhost:8081            # HTTP/1.1 200 OK
```

3. All addresses of the droplet (`0.0.0.0`), port 8081, are forwarded to port 80 in the container.
4. Error: `Bind for 0.0.0.0:8081 failed: port is already allocated`. The failed container still **exists** (state Created), so first `docker rm ex-web2`, then `docker run -d --name ex-web2 -p 8082:80 nginx:alpine`.
5. No: nginx listens on 80 in the container; nothing listens on 8083 there. The container port must be the program's port.
6. `docker logs ex-web` (or `docker logs -f ex-web` to follow).

## Exercise 4

```
docker volume create ex-vol
mkdir -p /root/ex/bind && echo from-droplet > /root/ex/bind/hello.txt
docker run -dit --name ex-store -v ex-vol:/vol -v /root/ex/bind:/bind alpine sh
docker exec ex-store sh -c 'echo a > /inside.txt; echo b > /vol/volume.txt; echo c > /bind/bind.txt; cat /bind/hello.txt'
ls /var/lib/docker/volumes/ex-vol/_data /root/ex/bind
docker rm -f ex-store
docker run -dit --name ex-store -v ex-vol:/vol -v /root/ex/bind:/bind alpine sh
docker exec ex-store ls /inside.txt /vol /bind     # /inside.txt: No such file
```

4. `volume.txt` in `/var/lib/docker/volumes/ex-vol/_data`; `bind.txt` in `/root/ex/bind`.
5. `volume.txt` and `bind.txt` survive; `/inside.txt` is gone.
6. Yes, at once: it's the same folder.
7. `-v /root/ex/bind:/root/ex/bind`

## Exercise 5

```
docker network create --driver bridge --subnet 10.0.55.0/24 --ip-range 10.0.55.128/25 ex-net
docker run -d --name ex-web --network ex-net -p 8081:80 nginx:alpine
docker run -dit --name ex-client alpine sh
docker exec ex-client wget -qO- http://ex-web       # wget: bad address 'ex-web'
docker network connect ex-net ex-client
docker exec ex-client wget -qO- http://ex-web       # the nginx HTML
docker exec ex-client wget -qO- http://ex-web:8081  # fails: Connection refused
docker network inspect ex-net
```

3. `ex-client` is on the default bridge: no name resolution there, and it isn't on `ex-net` anyway.
5. No. Inside the network you use the **container** port (80). 8081 exists only on the droplet.
6. 10.0.55.128 and up: `--ip-range` gives new containers only the upper half.

| From | To | Host:port |
|---|---|---|
| Your browser on the PC | ex-web | `104.248.112.183:8081` |
| The droplet's terminal | ex-web | `localhost:8081` |
| ex-client (on ex-net) | ex-web | `ex-web:80` |
| The python container | postgres | `postgres:5432` |
| A uv script on the droplet | postgres | `localhost:5432` |
| DBeaver on the PC | postgres | `104.248.112.183:5432` |

## Exercise 6

```
FROM astral/uv:python3.14-trixie-slim

RUN apt-get update && apt-get install -y curl

COPY requirements.txt /tmp/requirements.txt
RUN uv pip install --system -r /tmp/requirements.txt

COPY hello.py /app/hello.py
WORKDIR /app
CMD ["python", "hello.py"]
```

```
cd /root/ex/img
docker image build --tag ex-py:1.0.0 .
docker run --rm ex-py:1.0.0
docker run --rm -e EX_COLOR=blue ex-py:1.0.0
docker run --rm ex-py:1.0.0 python -c "import pandas; print(pandas.__version__)"
docker run -dit --name ex-pybox ex-py:1.0.0 bash
docker exec ex-pybox python hello.py
docker rmi ex-py:1.0.0       # conflict: … container … is using its referenced image
```

6. `/app`: `docker exec` uses the container's working directory, and `WORKDIR /app` set it in the image. Without `WORKDIR` it would be `/` and you'd need `-w /app` or `/app/hello.py`.

## Exercise 7

| Change | Runs again |
|---|---|
| A. Nothing | Nothing: all `CACHED` |
| B. Comment on top | Nothing: comments aren't steps (tested in the course's guest lecture) |
| C. `hello.py` | `COPY hello.py` (and the quick `WORKDIR`/`CMD` metadata); apt-get and uv `CACHED` |
| D. `requirements.txt` | `COPY requirements.txt`, `RUN uv pip install`, `COPY hello.py` |
| E. apt-get line | The apt-get step and **everything after it** |
| F. No `--tag` | All `CACHED`; a `<none>`/`<untagged>` image appears in `docker image ls -a` |

Rebuilding with the same tag also leaves the **previous** image without a tag (dangling) when something changed.

1. `docker image prune` (answer `y`) or `docker image prune -f`.
2. The code changes often. If it's copied first, every code change re-runs the slow install step too.
3. `docker image build --no-cache --tag ex-py:1.0.0 .`

## Exercise 8

The errors:

1. `apt-get install` without `-y`: the build stops at the "Do you want to continue?" question (Abort).
2. `uv pip install` without `--system`: uv finds no virtual environment and stops.
3. `reqests` is a typo for `requests`: the package isn't found.
4. `COPY report.py`: the script is in `src/`, so `COPY src/report.py /app/report.py`.
5. The file isn't named `Dockerfile`: the build needs `-f dockerfile_broken`.

(`curl` isn't needed by the script, but it isn't an error.)

```
FROM astral/uv:python3.14-trixie-slim

RUN apt-get update && apt-get install -y \
    curl

RUN uv pip install --system \
    pandas \
    requests

COPY src/report.py /app/report.py
WORKDIR /app
CMD ["python", "report.py"]
```

```
cd /root/ex/fix
docker image build -f dockerfile_broken --tag ex-report:1.0.0 .
docker run --rm -v /root/ex/fix/out:/data ex-report:1.0.0
cat /root/ex/fix/out/report.csv
```

## Exercise 9

```
services:
  web:
    image: nginx:alpine
    container_name: ex-site
    ports:
      - "8085:80"
    volumes:
      - ./html:/usr/share/nginx/html
    networks:
      - ex-net

  py:
    image: ex-py:1.0.0
    container_name: ex-worker
    stdin_open: true
    tty: true
    command: bash
    working_dir: /root/ex/stack
    env_file: ./.env
    volumes:
      - /root/ex/stack:/root/ex/stack
    networks:
      - ex-net

networks:
  ex-net:
    external: true
```

```
docker compose config          # checks the file (exit 0 = valid)
docker compose up -d
docker compose ps
docker exec ex-worker curl -s http://ex-site
docker exec ex-worker curl -s http://web
docker exec ex-worker python /app/hello.py     # COLOR = green
docker compose logs web
docker compose down
docker network ls              # ex-net is still there
```

2. `docker compose ps` shows the SERVICE (web, py) next to the container name; `docker ps` only shows container names.
3. A bind mount: nginx reads the droplet's folder directly.
4. Both: on a network, Compose also registers the **service name** as an alias.
5. `hello.py` is in `/app` in the image, not in the working directory `/root/ex/stack`, so give the full path. `COLOR = green`.
7. `ex-net` is external: Compose never removes it.

## Exercise 10

- a. `docker restart ex-worker` → green
- b. `docker compose restart py` → green
- c. `docker compose up -d` → **red**

`env_file` is read when a container is created. Restarts reuse the same container; `up -d` sees the changed setup and re-creates it. In `/root`: `no configuration file provided: not found`.

## Exercise 11

| # | Mistake | Fix | Found by `docker compose config`? |
|---|---|---|---|
| 1 | `HOST:` twice | Remove the duplicate (nginx doesn't use HOST: remove both) | Yes: `mapping key "HOST" already defined` |
| 2 | `port:` | `ports:` | Yes: `additional properties 'port' not allowed` |
| 3 | `external: true` not indented under `ex-net` | Indent it 4 spaces | Yes: `networks.external must be a mapping or null` |
| 4 | `html:` without `./` | `./html:/usr/share/nginx/html` | Yes: `undefined volume` |
| 5 | `"8086:8086"` | `"8086:80"` (nginx listens on 80) | **No**: only the browser shows it |
| 6 | `shell` runs `sh` and exits at once | Add `stdin_open: true` and `tty: true` | **No**: `docker ps -a` shows Exited (0) |

`config` reports one error at a time: fix, run it again.

## Exercise 12

```
mkdir -p /root/ex/db
printf 'POSTGRES_USER=postgres\nPOSTGRES_PASSWORD=ExPass123\n' > /root/ex/db/.env
docker run -d --name ex-db --network ex-net -p 5433:5432 --env-file /root/ex/db/.env -v ex-dbdata:/var/lib/postgresql postgres
docker logs ex-db
```

5. In the one-off container, `localhost` is that container, where no database runs. On `ex-net` the database is called `ex-db`.
6. Yes: the data is in the volume `ex-dbdata`, not in the container.
7. The **old** password (ExPass123). Postgres only reads `POSTGRES_USER`/`POSTGRES_PASSWORD` when it creates a new database; the volume already has one, so the new value is ignored.

## Exercise 13

1. A container named `ex-web` exists (maybe stopped): `docker rm -f ex-web`.
2. Another container publishes droplet port 8081: use another host port, or remove the other container.
3. A container (also a stopped one) uses the image: remove the container first.
4. `docker exec` runs in `/`: `python /app/hello.py` or `docker exec -w /app …`.
5. The package isn't in the image: add it to the Dockerfile, rebuild, re-create the container.
6. The variable isn't in the container: add `env_file:` (or `environment:`) and run `docker compose up -d`.
7. `localhost` in the python container is the container itself: use host `postgres`.
8. The droplet doesn't know container names: use `localhost` (published port 5432).
9. You're not in the folder with `compose.yaml`: `cd` there or use `-f`.
10. A bind mount written without `./`: `./html:/usr/share/nginx/html`.
11. The image `ex-py` doesn't exist (not built, or wrong name/tag): `docker image ls`, then build it or fix the tag.
12. `sh` ended because its input was closed: `docker run -dit --name box alpine sh`.

## Exercise 14 (mock Question 1)

1.1

```
docker network create mock_examnet
```

1.2

```
docker run -d --name tinyserver --network mock_examnet -p 8081:80 nginx:1.27-alpine
```

Screenshot: `http://104.248.112.183:8081` with "Welcome to nginx!" and the address bar.

1.3: the script imports `pandas`, but the Dockerfile installs `requests` (which the script doesn't use). git isn't needed either (harmless). Corrected file:

```
# Start from the image of the python container
FROM astral/uv:python3.14-trixie-slim

# Install Linux programs
RUN apt-get update && apt-get install -y \
    git

# Install Python packages
RUN uv pip install --system \
    pandas
```

```
mkdir -p /root/mock_exam/data
cd /root/mock_exam
docker image build -f dockerfile_mock_exam --tag python_mock:1.0.0 .
```

1.4: `/root/mock_exam/compose.yaml`:

```
services:
  mock_python:
    image: python_mock:1.0.0
    container_name: mock_python
    stdin_open: true
    tty: true
    command: bash
    volumes:
      - /root/mock_exam:/root/mock_exam
    networks:
      - mock_examnet

networks:
  mock_examnet:
    external: true
```

```
cd /root/mock_exam
docker compose up -d
docker exec -w /root/mock_exam mock_python python fun_mock_exam.py
```

Output like `2026-12-07 14:03:11: run 1, first run at 2026-12-07 14:03:11`. Each new run adds a row: `run 2`, `run 3`, with the same first time. `runs.csv` is in `/root/mock_exam/data` on the droplet (the bind mount). Without `-w` the relative path `data/runs.csv` fails, and without the `data` folder pandas can't save the file.
