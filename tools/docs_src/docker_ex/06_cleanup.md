# 6 · Cleanup when you're done

Removes **everything** from these exercises and from the mock exam, and nothing else. The course stack in `/root/dvbi` (python, dash, postgres, their volumes and `dvbi_network`) is not touched. Paste the whole block into the droplet's terminal.

```
cd /root
# 1. Stop the compose stacks of the exercises and the mock (quietly skips missing ones)
for d in /root/ex/stack /root/ex/broken /root/mock_exam; do [ -f $d/compose.yaml ] && (cd $d && docker compose down); done
# 2. Containers: every ex-… container + the mock's
docker ps -aq --filter "name=^ex-" | xargs -r docker rm -f
docker rm -f tinyserver mock_python 2>/dev/null
# 3. Networks
docker network rm ex-net mock_examnet 2>/dev/null
# 4. Volumes: only the ex-… ones
docker volume ls -q --filter "name=^ex-" | xargs -r docker volume rm
# 5. Images: built or downloaded for the exercises (NOT postgres, python:1.0.0, dash:…)
docker image ls -q --filter "reference=ex-*" | xargs -r docker rmi
docker rmi python_mock:1.0.0 nginx:alpine nginx:1.27-alpine alpine hello-world astral/uv:python3.14-trixie-slim 2>/dev/null
# 6. Leftovers: dangling images and the build cache
docker image prune -f
docker builder prune -f
# 7. Files
rm -rf /root/ex /root/mock_exam
```

## Check afterwards

```
docker ps -a --format "{{.Names}}: {{.Status}}"
docker images
docker network ls
docker volume ls
free -m
df -h /
cd /root/dvbi && docker compose ps
```

You should see:

- containers: only `dash`, `python`, `postgres`, all Up;
- images: only `dash:1.1.0`, `postgres:latest`, `python:1.0.0` (as before the exercises);
- networks: `bridge`, `host`, `none`, `dvbi_network`;
- volumes: `app_data`, `data`, `postgres_data`.

If a course container isn't Up: `cd /root/dvbi && docker compose up -d`.

## What the cleanup deliberately does NOT do

- No `docker volume prune` or `docker system prune --volumes`: they could delete `postgres_data`.
- No `docker rm -f $(docker ps -aq)`: that removes the course containers too.
- `2>/dev/null` only hides "No such container/image" messages for things you never created.
