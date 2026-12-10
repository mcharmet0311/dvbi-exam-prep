# 1 · Containers, ports, storage, networks

## Exercise 1 · Theory warm-up (no computer)

Answer in one or two sentences each.

1. What is the difference between an image and a container? Can one image give several containers?
2. Why does `docker run alpine` stop at once, while `docker run -dit alpine sh` keeps running?
3. In `-p 8081:80`, which number belongs to the droplet and which to the container?
4. Name the three places a file can be saved in a container setup, and say which ones survive `docker rm`.
5. In `-v A:/x`, how do you see whether it's a volume or a bind mount?
6. Two containers are on the default `bridge` network. Can one reach the other by its name? And on a network you created yourself?
7. A Python script in a container connects to `localhost:5432` and gets "Connection refused", although the postgres container runs. Why?
8. What does `EXPOSE 8050` in a Dockerfile do, and what doesn't it do?
9. What is a dangling image, and how do you remove all of them?
10. What does `external: true` under a network in `compose.yaml` mean, and what happens without it?
11. You changed a password in `.env`. Is `docker restart python` enough? What do you run instead?
12. What is the difference between `docker stop` and `docker rm`?

## Exercise 2 · Container lifecycle

Goal: see every container state.

1. Run `docker run --name ex-hello hello-world`. Read the output. What state is the container in now (`docker ps` vs `docker ps -a`)?
2. Start a container that keeps running: `docker run -dit --name ex-life alpine sh`.
3. Take it through the states, and check `docker ps -a` after every step: `pause` → `unpause` → `stop` → `start` → `restart`.
4. Write a file inside it: `docker exec ex-life sh -c 'echo hello > /note.txt'`. Do `docker restart ex-life`: is the file still there (`docker exec ex-life cat /note.txt`)?
5. Remove the running container in **one** command. Then try `docker start ex-life`: what happens?
6. Open a shell in a new container: `docker run -dit --name ex-life alpine sh`, then `docker exec -it ex-life sh`. Run `id`, `hostname`, `ls /`, then `exit`.
7. Find help for `docker rm` in the terminal.

Check: `hello-world` is Exited (0); after the restart the file is still there; after `rm` the container is gone.

Tidy: `docker rm -f ex-hello ex-life`

## Exercise 3 · Ports

Goal: publish a web server and understand host port vs container port. nginx listens on port **80** in the container.

1. Run nginx in the background, named `ex-web`, from `nginx:alpine`, so that the page opens at `droplet_ip:8081`.
2. Test it from the droplet with `curl -I http://localhost:8081` and from your browser at `http://104.248.112.183:8081`.
3. Read the PORTS column of `docker ps`. What does `0.0.0.0:8081->80/tcp` mean?
4. Start a second container `ex-web2` from the same image, **also** on 8081. Read the error. Fix it so that `ex-web2` opens on 8082.
5. Start `ex-web3` with `-p 8083:8083`. Does the browser get the page at `:8083`? Why not?
6. Look at nginx's log of your browser visits: which command?

Check: 8081 and 8082 show "Welcome to nginx!"; 8083 doesn't answer.

Tidy: `docker rm -f ex-web ex-web2 ex-web3`

## Exercise 4 · Volumes and bind mounts

Goal: prove which files survive.

1. Create the volume `ex-vol` and the folder `/root/ex/bind` (with a file: `echo from-droplet > /root/ex/bind/hello.txt`).
2. Run `ex-store` from `alpine`, kept alive with a shell, with `ex-vol` mounted at `/vol` and `/root/ex/bind` mounted at `/bind`.
3. In the container, write three files: `/inside.txt`, `/vol/volume.txt` and `/bind/bind.txt`. Also read `/bind/hello.txt`.
4. On the droplet: where do you find `volume.txt` (`docker volume inspect ex-vol`)? And `bind.txt`?
5. Remove the container and create it again with the same command. Which of the three files are still there?
6. Change `/root/ex/bind/hello.txt` on the droplet (in Positron's explorer or with `echo`). Does the container see the change at once?
7. Exam phrasing: "the container must see the folder `/root/ex/bind` at the same path inside the container". Write the `-v` for that.

Check: `/inside.txt` is gone after the re-create; the other two survive; the droplet change shows at once.

Tidy: `docker rm -f ex-store && docker volume rm ex-vol`

## Exercise 5 · Networks: who reaches whom

Goal: name resolution on a network you created, vs the default bridge.

1. Create a network `ex-net` with the subnet `10.0.55.0/24` and the IP range `10.0.55.128/25`.
2. Run `ex-web` (nginx:alpine) on `ex-net` with `-p 8081:80`, and `ex-client` (alpine, kept alive with a shell) **without** a network.
3. From `ex-client`, try `wget -qO- http://ex-web`. What happens, and why?
4. Connect `ex-client` to `ex-net` **without re-creating it**, and try again.
5. Now try `wget -qO- http://ex-web:8081` from `ex-client`. Does it work? Which port is right inside the network?
6. `docker network inspect ex-net`: which IPs did the two containers get? Why do they start at .128?
7. Fill in the table (host and port):

| From | To | Host:port |
|---|---|---|
| Your browser on the PC | ex-web | ? |
| The droplet's terminal | ex-web | ? |
| ex-client (on ex-net) | ex-web | ? |
| The python container (course) | the postgres container | ? |
| A uv script on the droplet | the postgres container | ? |
| DBeaver on the PC | the postgres container | ? |

Tidy: `docker rm -f ex-web ex-client` (keep `ex-net`: exercises 9 and 12 use it)
