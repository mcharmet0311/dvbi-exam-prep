# 3 · Volumes and bind mounts

## Three places a file can live

| Where | Survives `docker rm`? | Seen on the droplet at |
|---|---|---|
| The container's own file system (e.g. `/container.txt`) | **No** | (hidden inside Docker) |
| Volume `data` mounted at `/data` | Yes | `/var/lib/docker/volumes/data/_data` |
| Bind mount `/root/app` at `/app` | Yes | `/root/app` (your own folder) |

## Volumes

```
docker volume create data
docker volume ls
docker volume inspect data            # "Mountpoint": /var/lib/docker/volumes/data/_data
chmod o+rw /var/lib/docker/volumes/data/_data   # let non-root users in containers write
docker run -dit --name python -v data:/data IMAGE bash
docker volume rm data                 # only when no container uses it
```

- Managed by Docker, good performance, can be shared by several containers.
- `docker run -v newname:/x` creates the volume `newname` automatically if it doesn't exist.
- Postgres keeps its database in a volume: `-v postgres_data:/var/lib/postgresql` (Postgres 18+).

## Bind mounts

```
mkdir -p /root/mock_exam/data
docker run -dit --name box -v /root/mock_exam:/root/mock_exam -w /root/mock_exam IMAGE bash
```

- You choose the folder. A change on the droplet shows in the container at once, and the other way round.
- "See the folder X at the same path in the container" = `-v X:X`.
- In Compose a relative path starts with `./`: `./dash:/app` (the folder `dash` next to `compose.yaml`). Without `./` Compose thinks it's a volume name ("undefined volume").
- **Read-only:** add `:ro` at the end, `-v /root/ex/site:/usr/share/nginx/html:ro` (Compose: `- ./site:/usr/share/nginx/html:ro`). The container can read but not write: writing gives `Read-only file system`. The droplet can still edit the folder. Not in the lectures; tested 15 Dec.
- Edit the script on the droplet, then just run it again (or `docker restart` for a long-running app): no rebuild needed.

## How to tell them apart in `-v A:B`

- `A` starts with `/` or `./` → bind mount.
- `A` is a plain name → volume.
- `B` is always the path **inside** the container.

## Test that it works (lecture pattern)

```
docker exec python sh -c 'echo hi > /container.txt; echo hi > /data/volume.txt'
docker rm -f python
docker run -dit --name python -v data:/data IMAGE bash
docker exec python cat /container.txt /data/volume.txt   # first: No such file; second: hi
```
