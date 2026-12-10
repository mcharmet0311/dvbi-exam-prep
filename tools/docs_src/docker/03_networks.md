# 4 · Networks and ports

## Commands

```
docker network create mock_examnet                    # bridge driver is the default
docker network create --driver bridge --attachable --scope local --subnet 10.0.42.0/24 --ip-range 10.0.42.128/25 dvbi_network
docker network ls                                      # bridge, host, none + your own
docker network connect mock_examnet tinyserver         # attach an existing container
docker network disconnect mock_examnet tinyserver
docker network inspect mock_examnet                    # containers + their IPs
docker network rm mock_examnet                         # only when no container is attached
docker run -d --name x --network mock_examnet IMAGE    # attach at creation
```

| Option | Meaning |
|---|---|
| `--driver bridge` | Network for containers on the same machine (default) |
| `--attachable` | Containers can be attached and detached at any time |
| `--scope local` | Only on this host |
| `--subnet 10.0.42.0/24` | Addresses 10.0.42.0–255 belong to the network (first 24 bits = network) |
| `--ip-range 10.0.42.128/25` | New containers get 10.0.42.128–255; the lower half stays free for fixed IPs |

## The built-in networks

| Network | What it does |
|---|---|
| `bridge` (default) | New containers join it if you give no network. Containers reach each other **only by IP**, not by name |
| your own (bridge type) | Containers reach each other **by container name** (built-in DNS) |
| `host` | The container uses the droplet's network directly (no `-p` needed) |
| `none` | No network outside the container |

## Ports: who reaches what

`-p 8081:80` → the droplet's port **8081** forwards to port **80 in the container**.

| From | To | Address |
|---|---|---|
| Your laptop / browser | nginx container published `-p 8081:80` | `droplet_ip:8081` |
| The droplet's terminal | the same container | `localhost:8081` (or `curl -I localhost:8081`) |
| Another container on the same self-made network | the same container | `tinyserver:80` (container name + **container** port) |
| Inside the container itself | itself | `localhost:80` |
| Python on the droplet (uv project) | postgres container | `localhost:5432` (published port) |
| Python in the python container | postgres container | host `postgres`, port `5432` |
| DBeaver on the laptop | postgres container | `droplet_ip:5432` |

- **`localhost` in a container = that container.** The droplet doesn't know container names (only containers on the network do).
- A web app must listen on `0.0.0.0` in the container (Dash: `-e HOST=0.0.0.0`). If it listens on `127.0.0.1`/`localhost`, nothing outside the container can reach it, even with `-p`.
- One droplet port can be used by only one container: "port is already allocated" → choose another host port (`8082:80`). The container port can stay the same.
- Wrong container port (e.g. `8081:8081` for nginx) → the browser gets "connection reset/refused".

## Check from the terminal

```
curl -I http://localhost:8081            # HTTP/1.1 200 OK = it works
docker ps                                 # PORTS column: 0.0.0.0:8081->80/tcp
docker exec OTHER wget -qO- http://tinyserver:80   # from another container (alpine has wget)
```
