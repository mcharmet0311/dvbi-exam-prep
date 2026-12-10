# 3 · Docker Compose

## Exercise 9 · A two-service stack

Goal: write a `compose.yaml` from scratch. Needs `ex-net` (exercise 5) and `ex-py:1.0.0` (exercise 6). If `ex-net` is gone: `docker network create ex-net`.

```
mkdir -p /root/ex/stack/html && cd /root/ex/stack
echo "<h1>My exercise page</h1>" > html/index.html
echo "EX_COLOR=green" > .env
```

Write `/root/ex/stack/compose.yaml` with two services:

- **`web`**: container name `ex-site`, image `nginx:alpine`, droplet port **8085** → container port 80, the folder `html` next to `compose.yaml` mounted at `/usr/share/nginx/html`, on the network `ex-net`.
- **`py`**: container name `ex-worker`, image `ex-py:1.0.0`, must **keep running** (with bash), sees `/root/ex/stack` at the same path inside the container, with that folder as its working directory, gets the variables from `.env`, on the network `ex-net`.
- `ex-net` exists already: Compose must use it, not create a new one.

**Important:** the file must be in `/root/ex/stack`, next to `html` and `.env`. In a compose file, `./html` and `./.env` mean "next to the compose file", not "in my current folder". If the file is in `/root/ex`, Docker creates an empty `/root/ex/html` and nginx answers **403 Forbidden** (no `index.html`), and `env_file: ./.env` isn't found.

Then:

1. Check the file without starting anything (which command?). Then start the stack in the background.
2. `docker compose ps` and `docker ps`: what is the difference in the names they show?
3. Open `droplet_ip:8085` in the browser. Change `html/index.html` on the droplet and reload: no restart needed. Why?
4. From the worker, fetch the page through the network: `docker exec ex-worker curl -s http://ex-site`. Also try `http://web`. Do both work?
5. Run `hello.py` in the worker from the droplet's terminal. Which `COLOR` does it print?
6. Show the logs of the web service with a Compose command.
7. Stop and remove the stack. Is `ex-net` still there? Why?

Check: the page shows your text; `COLOR = green`; after `down`, `ex-net` still exists.

Tidy: `docker compose down` (in `/root/ex/stack`)

## Exercise 10 · When does a container get a new `.env` value?

Start the stack from exercise 9 again (`docker compose up -d` in `/root/ex/stack`).

1. Change `.env` to `EX_COLOR=red`.
2. After each of these steps, run `docker exec ex-worker printenv EX_COLOR` and write down the value:
   - a. `docker restart ex-worker`
   - b. `docker compose restart py`
   - c. `docker compose up -d`
3. Which step gave `red`? Explain why.
4. Go to `/root` and run `docker compose ps`. Read the error. Go back.

Tidy: `docker compose down`

## Exercise 11 · Find the mistakes in compose.yaml

```
mkdir -p /root/ex/broken/html && cd /root/ex/broken
echo '<h1>Fixed!</h1>' > html/index.html
cat > compose.yaml <<'EOF'
services:
  app:
    image: nginx:alpine
    container_name: ex-app
    port:
      - "8086:8086"
    environment:
      HOST: 0.0.0.0
      HOST: localhost
    volumes:
      - html:/usr/share/nginx/html
    networks:
      - ex-net

  shell:
    image: alpine
    container_name: ex-shell
    command: sh
    networks:
      - ex-net

networks:
  ex-net:
  external: true
EOF
```

Goal: the page from `html/` opens at `droplet_ip:8086`, `ex-shell` keeps running, and both use the existing `ex-net`.

1. Find all **six** mistakes by reading the file. Write them down.
2. Use `docker compose config` to find the ones Compose can detect. Which mistakes does it **not** detect?
3. Fix everything, start it, and check: browser on 8086, `docker ps` shows `ex-shell` as Up.

Tidy: `docker compose down` (in `/root/ex/broken`)
