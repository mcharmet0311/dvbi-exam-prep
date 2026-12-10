# 5 · Images and Dockerfiles

## Image commands

| Command | Does |
|---|---|
| `docker image ls` (`docker images`) | Local images. `-a` also shows dangling ones |
| `docker pull nginx:1.27-alpine` | Download only |
| `docker image build --tag NAME:TAG .` | Build from `./Dockerfile` (`docker build -t NAME:TAG .` is the same) |
| `docker image build -f dockerfile_x --tag NAME:TAG .` | Build from a file with another name |
| `docker rmi NAME:TAG` | Remove an image. Fails while a container (also a stopped one) uses it |
| `docker image prune` | Remove dangling + unused images (asks `y`; `-f` skips the question) |
| `docker image prune -a` | Remove **all** unused images (also named ones) |
| `docker image ls --filter dangling=true` | Only the dangling images |
| `docker history NAME:TAG` | The layers and the instruction behind each |

`.` at the end = the **build context**: the folder whose files `COPY` can use. Run the build from the folder with the Dockerfile.

## The course Dockerfiles

```
# python image (Docker II) -> python:1.0.0
FROM astral/uv:python3.14-trixie-slim
RUN apt-get update && apt-get install -y \
    git \
    cron
RUN uv pip install --system \
    pandas \
    "psycopg[binary]" \
    sqlalchemy \
    statsmodels
```

```
# python image (Data integration I) -> python:1.1.0
FROM astral/uv:python3.14-trixie-slim
RUN apt-get update && apt-get install -y \
    git \
    cron
COPY requirements.txt /tmp/requirements.txt
RUN uv pip install --system -r /tmp/requirements.txt
```

`requirements.txt` comes from the uv project: `uv export --no-hashes -o python/requirements.txt`.

```
# dash image (Docker II, Assignment 1) -> dash:1.0.0
FROM astral/uv:python3.14-trixie-slim
RUN uv pip install --system dash pandas
```

## Instructions

| Instruction | Meaning | Example |
|---|---|---|
| `FROM` | Base image. Always first | `FROM astral/uv:python3.14-trixie-slim` |
| `RUN` | Run a command **during the build**; the result is part of the image | `RUN apt-get update && apt-get install -y git` |
| `COPY` | Copy from the build context into the image | `COPY app.py /app/app.py` |
| `WORKDIR` | Working directory for the following instructions and the container | `WORKDIR /app` |
| `ENV` | Environment variable in the image | `ENV HOST=0.0.0.0` |
| `CMD` | Default command when a container starts (replaced by a command after the image name) | `CMD ["python", "app.py"]` |
| `EXPOSE` | Documents the port; it does **not** publish it (that's `-p`) | `EXPOSE 8050` |
| `#` | Comment | |

The course uses `FROM`, `RUN` and `COPY`; the others are standard Docker and can be useful.

## Installing things

- Linux programs: `apt-get update && apt-get install -y PROGRAM` (`-y` is required, nobody can answer questions during a build).
- Python packages in the astral/uv image: `uv pip install --system PACKAGE` (`--system` = into the image's Python). Pin a version with `pandas==3.0.6`.
- `"psycopg[binary]"` needs quotes because of the brackets.
- `\` at the end of a line continues the command. **Nothing may follow the `\`**, not even a space.

## Fixing a broken Dockerfile: checklist

- Does every package that the script imports get installed (compare the `import` lines with `RUN uv pip install`)? Standard library (`os`, `datetime`, `json`, `pathlib`) needs nothing.
- Spelling of instructions (`FROM`, `RUN`, `COPY`) and package names; `apt-get install` has `-y`.
- `COPY` source exists in the build context (the folder of `.`), destination path is sensible.
- The file name: not `Dockerfile` → `-f name`.
- The command the container needs (`python`, `bash`) exists in the image.
- Build, then test: `docker run --rm IMAGE python -c "import pandas"`.

## Build cache

- Docker runs the Dockerfile top to bottom; each instruction is a layer.
- An unchanged step whose earlier steps are also unchanged → `CACHED` (seconds).
- When a line changes, **that step and every step after it** run again.
- For `COPY`, the **content** of the copied file counts: a changed `requirements.txt` re-runs `COPY` and everything below.
- A changed comment alone does not invalidate the cache (comments aren't steps). The lecture says otherwise; the course test (guest lecture) showed every step `CACHED`.
- Put things that change often (your code, requirements) **late** in the Dockerfile, slow and stable steps (`apt-get`) early.
- Rebuilding with the same files but no `--tag` makes a **dangling** image (all steps CACHED).
- Force a full rebuild: `docker image build --no-cache --tag NAME:TAG .`
