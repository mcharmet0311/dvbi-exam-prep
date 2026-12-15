# 6 · Docker Compose

## Template (the course's compose.yaml, annotated)

```
services:
  python:
    image: python:1.1.0
    container_name: python
    stdin_open: true            # keeps bash waiting for input -> container keeps running
    env_file:
      - ./.env
      - ./postgres/.env
    volumes:
      - data:/data              # volume
      - ./python/app:/app       # bind mount (./ = next to compose.yaml)
    networks:
      - dvbi_network
    command: bash

  dash:
    image: dash:1.0.0
    container_name: dash
    ports:
      - "8050:8050"             # quotes: YAML must read it as text
    environment:
      HOST: 0.0.0.0
    volumes:
      - ./dash:/app
      - app_data:/app_data
    networks:
      - dvbi_network
    command: python /app/app.py

  postgres:
    image: postgres
    container_name: postgres
    ports:
      - "5432:5432"
    env_file: ./postgres/.env
    volumes:
      - postgres_data:/var/lib/postgresql
    networks:
      - dvbi_network

volumes:
  data:
    external: true              # exists already: use it, never create/remove it
  app_data:
    external: true
  postgres_data:
    external: true

networks:
  dvbi_network:
    external: true
```

## Mock-style service: keep running, same-path folder, working directory

```
services:
  mock_python:
    image: python_mock:1.0.0
    container_name: mock_python
    stdin_open: true
    tty: true
    command: bash
    working_dir: /root/mock_exam
    volumes:
      - /root/mock_exam:/root/mock_exam
    networks:
      - mock_examnet

networks:
  mock_examnet:
    external: true
```

Then: `cd /root/mock_exam && docker compose up -d` and `docker exec -w /root/mock_exam mock_python python fun_mock_exam.py`.

## Keys

| Key | `docker run` equivalent | Notes |
|---|---|---|
| `image:` | `IMAGE` | Use an existing image |
| `build: ./python` | `docker build ./python` | Build from that folder's Dockerfile (add `image:` to name it). `docker compose up -d --build` rebuilds |
| `container_name:` | `--name` | Without it: `<folder>-<service>-1` |
| `ports: - "8081:80"` | `-p 8081:80` | Quote it |
| `volumes: - x:/y` | `-v x:/y` | Volume name or `./`/`/` path; `x:/y:ro` = read-only. One mount per container path |
| `environment: KEY: value` | `-e KEY=value` | A key may appear only once |
| `env_file: ./postgres/.env` | `--env-file` | One file or a list |
| `networks: - net` | `--network net` | |
| `command:` | command after the image | Replaces the image's `CMD` |
| `working_dir: /app` | `-w /app` | |
| `stdin_open: true` / `tty: true` | `-i` / `-t` | Keep a `bash` container running |
| `depends_on: - postgres` | | Start order |
| `restart: unless-stopped` | `--restart` | |

Top-level `volumes:` and `networks:` (no indentation) must list every named volume/network a service uses. `external: true` = it already exists. Without it Compose creates new ones named after the folder (`dvbi_data`, `dvbi_dvbi_network`) and your data seems "missing".

## YAML rules

- Indentation with **spaces**, never tabs. Children are indented under their parent.
- Lists: one item per line, starting with `- `.
- `key: value` with a space after the colon. `#` starts a comment.
- No `version:` line needed.

## Commands (run in the folder with compose.yaml)

| Command | Does |
|---|---|
| `docker compose up -d` | Create + start all services. Run again after **any** change to `compose.yaml` or a `.env`: only changed services are re-created |
| `docker compose up -d dash` | Only one service |
| `docker compose ps` | The containers of this file |
| `docker compose logs dash` (`-f`) | Logs of a **service** |
| `docker compose exec python bash` | Like `docker exec -it`, but with the **service** name |
| `docker compose restart dash` | Restart (does **not** re-read `.env`/compose changes) |
| `docker compose stop` / `start` | Stop/start without removing |
| `docker compose down` | Stop + remove the containers (and networks Compose created). External volumes/networks stay |
| `docker compose down -v` | Also removes volumes Compose created: **never on the course project** |
| `docker compose config` | Check the file and print the result: shows YAML mistakes before `up` |
| `docker compose -f other.yaml up -d` | Use another file name |

- Compose looks for `compose.yaml` in the current folder (and parent folders). In the wrong folder: "no configuration file provided: not found".
- Before Compose can create a container named `python`, a `docker run` container with that name must be removed (`docker rm -f python`).
- New key in `.env` → `docker compose up -d` (re-creates). `docker restart`, `docker compose restart` and a new `docker exec` keep the old values.
