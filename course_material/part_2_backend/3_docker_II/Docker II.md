# Docker II

_Source: Docker II.html — 21 slides_

## 1. Docker II

## 2. Technology stack

![Technology stack for data and visualisation in BI: a DigitalOcean cloud service hosts a droplet (virtual machine) with a Linux operating system, where Docker manages three containers: PostgreSQL (a database), Python (a programming language) and Plotly Dash (a visualization tool). From your laptop you interact with the stack through local files and git (version control), Positron (connected to the droplet and to your local files), a web browser and DBeaver (database management tool).](Docker II_img/s02_1.png)

## 3. Goal of the lecture

- Learn how to create your own image by modifying an existing image
- Build an image from a Dockerfile
- Learn to set up and start all our containers from one file with Docker Compose

## 4. Images

- We package and distribute containers with images
- An image is a bundle of files needed to run programs inside a container
- We can create many containers from a single image
- Images are typically distributed through Docker Hub
- With *Docker Compose*, one file describes which images our containers are created from and how they are set up, so all the containers can be started with one command

## 5. Inspecting images

- `docker image ls`
  - Gives a list with details of the locally available images

![Output of docker image ls on the droplet: the images astral/uv:python3.14-trixie-slim, hello-world:latest and postgres:latest, with image ID, disk usage and content size. All three are marked U, which the legend above the list explains as In Use](Docker II_img/s05_2.png)

- `docker rmi [name_of_image/repository]:[TAG]`
  - Removes an image – remember to specify the TAG of the image
  - An image in use (U) cannot be removed: first remove its containers, also the stopped ones

## 6. Building images from dockerfiles

## 7. What is a dockerfile

- A *Dockerfile* is a text file that contains a set of instructions for building a Docker image.
- During the build process, Docker reads the Dockerfile from top to bottom, executing each instruction in sequence.
- If any line in the Dockerfile changes, all subsequent layers must be recreated. This means that even a small change like inserting a new comment at the beginning of the Dockerfile would trigger a complete rebuild from that point forward.

![Three image layers stacked on top of each other (Layer 0, 1 and 2), each with its own version of file A. The files visible to a container come from the layers below them.](Docker II_img/s07_3.png)

## 8. Dockerfile example

```dockerfile
# Start from the image of the python container
FROM astral/uv:python3.14-trixie-slim

# Install Linux programs
RUN apt-get update && apt-get install -y \
    git \
    cron

# Install Python packages
RUN uv pip install --system \
    pandas \
    "psycopg[binary]" \
    sqlalchemy \
    statsmodels
```

Comments Lines that start with `#` are comments: Docker skips them when it builds the image Use comments to explain the Dockerfile to others (and to yourself later)

What the line does: `FROM` gives the base image that we build our image upon. A Dockerfile starts with `FROM` `astral/uv:python3.14-trixie-slim` is the image of the python container from Docker I: Python 3.14 and uv on a slim Debian Linux Docker downloads the base image from Docker Hub if it is not on the droplet

What the line does: `RUN` runs a command in the image while Docker builds it: what the command installs becomes part of the image `apt-get update` downloads the newest lists of Linux packages (it does not upgrade the installed packages) `&&` runs the next command only if the one before it succeeded `apt-get install -y` installs the packages that follow it and answers “yes” to all questions, as nobody can answer them during the build

`git`: version control. In Docker I, `git --version` showed that git was not installed in the python container `\` continues the command on the next line, so each package gets a line of its own. We might as well have written `apt-get install -y git cron`

`cron` runs commands on a schedule, e.g. a Python script that updates the database every night To install more Linux packages, add a `\` after `cron` and write the next package on a new line

What the line does: `uv pip install` installs Python packages with uv, the package manager that comes with the base image (it works like Python’s own `pip install`, only faster) `--system` installs the packages in the Python of the image, so `python` can use them in every container made from the image uv installs the newest version of each package. To fix a version, write e.g. `pandas==3.0.6`

`pandas`: data frames (tables) in Python, to read, clean, combine and summarise data

`psycopg`: connects Python to a PostgreSQL database, such as the one in the postgres container `[binary]` includes the PostgreSQL library that psycopg needs, so we do not have to install it with `apt-get`. The quotes keep the brackets part of the name

`sqlalchemy`: lets pandas read tables from the database and write data frames to it (`pd.read_sql` and `df.to_sql`), with psycopg as the connection

`statsmodels`: statistics, e.g. a linear regression written as a formula: `smf.ols("sales ~ price", data=df).fit()` `.summary()` of the fitted model gives a table with the coefficients, standard errors and p-values

- Our own image for the python container: the image from Docker I, plus
  - the Linux programs git and cron
  - Python packages for data frames, PostgreSQL databases and statistics

(hover over a line of the Dockerfile to see what it does)

## 9. Organizing our files

- Each container with files of our own gets a folder in the project folder `/root/dvbi`
  - `python/`: the Dockerfile from the previous slide
  - `dash/`: the Dockerfile of the dash image and the Dash app, `app.py`
- Data goes in the shared volumes: `data` for the python container, `postgres_data` with the database, and `app_data` for data files of the Dash app that do not come with a package (the gapminder data comes with plotly)
- Later in this lecture, we will place the `compose.yaml` one level above the container folders
- Docker, Dockerfiles and Docker Compose do not require this file structure: it is a convention that keeps things conveniently separated

/root/dvbi project folder

- compose.yaml starts all the containers (later)
- python/
  - Dockerfile builds our python image
- dash/
  - Dockerfile builds our dash image
  - app.py the Dash app

/var/lib/docker/volumes shared volumes: our data

- data data of the python container
- app_data data files for the Dash app
- postgres_data the PostgreSQL database

## 10. Building the image

1. Create the folder `dvbi` in your home folder `/root`, and the folder `python` inside `dvbi`
2. Create a file named `Dockerfile` in the folder `python` (in Positron: right-click `python` and choose “New File…”), and paste the code from the Dockerfile example (slide 8) into it
  - The name must be exactly `Dockerfile`, with a capital D and no file extension: Docker looks for that name
3. Go to the folder with the Dockerfile: `cd /root/dvbi/python`
4. Build the image: `docker image build --tag python:1.0.0 .`What the command does: `docker image build` builds an image from a Dockerfile `--tag python:1.0.0` names the image as `[name]:[tag]`: the name python and the tag 1.0.0, which works as a version number `.` (space, dot) is the folder you are in. Docker sends its files to the build and uses the file named `Dockerfile` in it A Dockerfile with another name is given with `-f`, e.g. `-f dockerfile_python`
  - The first build takes a few minutes, as Docker downloads Linux and Python packages. It prints each step of the Dockerfile as it goes
  - `docker image ls`: the new image `python:1.0.0` is in the list

## 11. Run a container with the new image

1. `docker ps`: the python container from Docker I is still running, created from the image `astral/uv:python3.14-trixie-slim`
2. Remove the old python container: `docker rm -f python`What the command does: `docker rm` removes a container. Two containers cannot have the same name, so the old python container must go before we create the new one `-f` (force) stops the container first, as a running container cannot be removed. Without `-f`: `docker stop python` and then `docker rm python` The files in the volume data are kept: removing a container does not remove its volumes
3. Create the new python container from our image:
`docker run -dit --name python --network dvbi_network -v data:/data python:1.0.0 bash`What the command does: As in Docker I: `-dit` runs the container in the background with bash waiting for input, `--name python` names it, and `-v data:/data` mounts the volume data at “/data” `--network dvbi_network` connects the container to our network when it is created `python:1.0.0` is our own image from the previous slide, instead of `astral/uv:python3.14-trixie-slim` `bash` is the command the container runs, as in Docker I
4. Check the new container:
  - `docker ps`: the python container now runs from the image `python:1.0.0`
  - `docker exec python git --version``docker exec python` runs a command in the container python, here `git --version`, and shows the output in your terminal: prints the version of git, which our Dockerfile installed (in Docker I, git was not found)

## 12. Your current containers

python

- python:1.0.0 image: built from our Dockerfile
- data volume, mounted at /data

dash

- astral/uv:
python3.14-trixie-slim image: as in Docker I
- app_data volume, mounted at /app

postgres

- postgres image: as in Docker I
- postgres_data volume, mounted at /var/lib/postgresql

dvbi_network docker bridge network the containers reach each other by name, e.g. postgres

## 13. Removing “dangling” images

- An *unused* image is an image that no container is created from, with or without a name and tag
- A *dangling* image is an image without a name and tag. It is usually also unused: it only takes up disk space
- `docker image prune` removes the images that are both dangling and unused; `docker image prune -a` removes all unused images
- We will now make a dangling image, find it, and remove it:

1. Build the python image again, but without a name and tag:
`cd /root/dvbi/python` and then `docker image build .`What the command does: The build from slide 10, but without `--tag`: Docker gives the new image no name and tag, so it is dangling The Dockerfile has not changed, so Docker reuses every step from the first build (“CACHED”), and the build takes a few seconds
2. `docker image ls -a`What the command does: `-a` (all) also lists the dangling images, which `docker image ls` hides `docker image ls --filter dangling=true` lists only the dangling images The `<untagged>` image may be marked U (In Use): it has the same content as `python:1.0.0`, which the python container uses. No container is created from the untagged image itself, so it is unused, and `docker image prune` removes it. The content that `python:1.0.0` needs stays: the dangling image is listed as `<untagged>`
3. `docker image prune`What the command does: Removes all dangling images that are unused, after you answer `y`. It prints the IDs of the images it deleted and the disk space it freed Here only a few kB: the dangling image shares its layers with `python:1.0.0`, although DISK USAGE shows the size of all its layers and answer `y`
4. `docker image ls -a`: the `<untagged>` image is gone

## 14. DOCKER II - Assignment 1

Give the dash container an image of its own, with Dash and pandas installed, and keep the Dash app in the project folder:

1. Move `app.py` from the shared volume app_data to a new folder `dash` in `/root/dvbi`:
```bash
mkdir /root/dvbi/dash
mv /var/lib/docker/volumes/app_data/_data/app.py /root/dvbi/dash/
```
  - `mv` moves a file: first the file, then the folder it goes to (`cp` would copy it and keep the one in the volume)
  - From now on, app_data is for data files that the app reads and that do not come with a package
2. Create a file named `Dockerfile` in `/root/dvbi/dash`:
```dockerfile
# Start from the same image as the dash container in Docker I
FROM astral/uv:python3.14-trixie-slim

# Install the Python packages of the Dash app
RUN uv pip install --system dash pandas
```
  - No git or cron here: the dash container only runs the app

## 15. DOCKER II - Assignment 1 (continued)

1. Build the image with the name and tag `dash:1.0.0`:
```bash
cd /root/dvbi/dash
docker image build --tag dash:1.0.0 .
```
2. Remove the old dash container, and create a new one from the new image:
```bash
docker rm -f dash
docker run -d --name dash --network dvbi_network \
 -p 8050:8050 -e HOST=0.0.0.0 \
 -v /root/dvbi/dash:/app -v app_data:/app_data \
 dash:1.0.0 python /app/app.py
```
  - `\` at the end of a line continues the command on the next line
  - `-v /root/dvbi/dash:/app` is a *bind mount*What a bind mount is: A folder on the droplet that is mounted in the container: the droplet and the container see the same files, so a change on one side shows on the other at once Unlike a volume, which Docker creates and keeps in `/var/lib/docker/volumes`, a bind mount uses a folder that we choose, here the dash folder in the project folder `-v` tells them apart by what comes before the colon: a path (starting with `/`) is a bind mount, and a name (e.g. `app_data`) is a volume: the folder on the droplet appears as “/app” in the container. If you ever want to run a new version of the Dash app, you can edit `app.py` in the folder `/root/dvbi/dash`, and then restart the container (`docker restart dash`)
3. Open the Dash app in your browser (droplet_IP:8050) and it works as before

## 16. Running containers with Docker Compose

## 17. What is Docker Compose

- So far, each container got its own long `docker run` command: hard to remember and easy to mistype
- *Docker Compose* describes all the containers of a project, and how they are set up, in one file: `compose.yaml`
  - `docker compose up -d` creates and starts them all with one command
- The file is written in *YAML*YAML: Short for “YAML Ain’t Markup Language”, a name that refers to itself. It first stood for “Yet Another Markup Language”, but was changed to stress that YAML holds data and settings, not documents with markup like HTML Many other tools keep their settings in YAML: a text format for settings that both people and programs can read
- Place `compose.yaml` at the top of the project folder and also run the `docker compose` commands at the top of the project folder

Example structure of YAML file:

```yaml
# A comment starts with #
course: DVBI        # key: value
lecture:
  name: Docker II   # indented: part of lecture
  topics:           # a list, one item per line
    - Dockerfiles
    - Docker Compose
```

Where `compose.yaml` goes:

/root/dvbi project folder

- compose.yaml
- python/
  - Dockerfile
- dash/
  - Dockerfile
  - app.py

## 18. Secrets in a .env file

- Secrets, such as passwords, are normally kept in a file named `.env`, not in the code
  - In the next lecture, we tell Git to ignore it, so the secrets stay off GitHub
- One variable per line: `NAME=value`, without spaces around `=`. `#` starts a comment
- Only postgres needs secrets (we don’t need to set secrets for the dash and python containers): the image sets up the database user from `POSTGRES_USER` and `POSTGRES_PASSWORD`
  - So postgres, which had no folder, now gets one for its `.env`
- Create the folder `postgres` in `/root/dvbi`, and in it the file `.env` with the lines on the right
  - A name that starts with `.` is hidden: `ls -a /root/dvbi/postgres` shows it

/root/dvbi project folder

- compose.yaml
- python/
  - Dockerfile
- dash/
  - Dockerfile
  - app.py
- postgres/
  - .env the secrets of postgres

.env

```bash
# The database user
POSTGRES_USER=postgres
POSTGRES_PASSWORD=ThisIs4ThePassword
```

## 19. The .env file and our database

- We can now point `compose.yaml` (next slide) to the `.env` file. Hence, we can commit `compose.yaml` to Git without exposing any secrets
- We created the PostgreSQL server in Docker I, and its user and password are stored with the database files in the volume postgres_data. Hence, the user and password in `.env` must match the user and password you used when creating the postgres container in Docker I
  - The postgres image only reads them when it creates a new server: an entirely new postgres server, whose volume holds no database files yet, could start with a new user and password in `.env`

.env

```bash
# The database user
POSTGRES_USER=postgres
POSTGRES_PASSWORD=ThisIs4ThePassword
```

## 20. Our three containers in compose.yaml

Set up as with our `docker run` commands (hover over a line to see what it does)

```yaml
services:
  python:
    image: python:1.0.0
    container_name: python
    stdin_open: true
    volumes:
      - data:/data
    networks:
      - dvbi_network
    command: bash

  dash:
    image: dash:1.0.0
    container_name: dash
    ports:
      - "8050:8050"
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
    external: true
  app_data:
    external: true
  postgres_data:
    external: true

networks:
  dvbi_network:
    external: true
```

What the line does: `services:` starts the containers of the file: each service below it (python, dash and postgres) becomes a container YAML shows what belongs together by indentation: the lines of a service are indented under its name (with spaces, never tabs) Older examples on the internet start with a `version:` line. Compose no longer needs it

The service “python”: the lines indented under it set up the python container

The image the container is created from: our own image, built from the Dockerfile earlier in this lecture

Names the container “python”

Keeps the input of the container open This keeps the python container running: a container stops when its command ends, and `bash` ends at once if its input is closed. With the input open, bash waits for input The dash and postgres containers do not need it: their commands start programs (the Dash app and the database) that keep running on their own

The volumes mounted in the container: a YAML list, with one item per line that starts with `-`

Mounts the volume “data” at the path “/data” in the container

The networks the container is connected to: also a list

Connects the container to dvbi_network On the network, the containers reach each other by name, e.g. `postgres`

The command the container runs: `bash`

The service “dash”: the Dash app

Our own dash image from Assignment 1: the image from Docker I plus Dash and pandas

Names the container “dash”

The ports published on the droplet

Port 8050 on the droplet (the first number) leads to port 8050 in the container (the second), where Dash runs Write port mappings in quotes, so YAML reads them as text and not as numbers

Environment variables in the container: one per line, written `NAME: value`

Dash listens on port 8050 on all interfaces of the container (`0.0.0.0`), so connections from outside the container reach the app Without it, Dash only listens on the loopback (`127.0.0.1`), and only the container itself could reach the app

What the container mounts: a folder of the project and a volume

What the line does: A *bind mount*: the folder `dash` next to `compose.yaml` (`/root/dvbi/dash`, with `app.py`) appears as “/app” in the container Unlike a volume, a bind mount is a folder that we choose on the droplet

Mounts the volume “app_data” at “/app_data” in the container For data files that the app reads and that do not come with a package. Empty for now: the gapminder data comes with plotly

The networks, as for python

Connects the container to dvbi_network

The command the container runs: Python runs the app in `/app/app.py` (Dash and pandas are in the image)

The service “postgres”: the PostgreSQL database

The official PostgreSQL image from Docker Hub (the newest version)

Names the container “postgres”

The ports published on the droplet, as for dash

Port 5432, the default port of PostgreSQL: programs outside the droplet (e.g. DBeaver) can connect to the database

Environment variables from the file `.env` in the folder `postgres` (previous slide): the name and password of the database user

The volumes mounted in the container, as for python

Mounts the volume “postgres_data” at “/var/lib/postgresql”: PostgreSQL stores the database in the volume, so the data survives when the container is removed

The networks, as for python

Connects the container to dvbi_network

What the line does: `volumes:` without indentation, at the same level as `services:`, lists the volumes that the services mount. Compose must know every volume that a service uses

The volume “data”, which we created in Docker I with `docker volume create data`

The volume exists already: Compose uses it as it is, and never creates or removes it Without `external: true`, Compose would create a new, empty volume named after the folder, e.g. “dvbi_data”, and the files in our volume would be missing in the container

The volume “app_data” (Docker I), now for data files of the Dash app

The volume exists already, so Compose uses it as it is

The volume “postgres_data” with the database (Docker I)

The volume exists already, so Compose uses it as it is

`networks:` without indentation lists the networks that the services are connected to

The network we created in Docker I with `docker network create ... dvbi_network`

The network exists already: Compose uses it, and never creates or removes it Without it, Compose would create a new network named after the folder, e.g. “dvbi_dvbi_network”

## 21. Run the containers with Docker Compose

1. Save the `compose.yaml` at `/root/dvbi/compose.yaml` (use the copy button in the top right corner of the code chunk on the previous slide to get the YAML)
2. Remove your three containers: `docker rm -f python dash postgres``docker rm -f` stops and removes containers, here three at once
  - Compose creates them again with the same names, and two containers cannot have the same name
  - Removing a container does not remove its volumes: the data and the database are kept
3. Go to the project folder, and start all three containers: `cd /root/dvbi` and then `docker compose up -d`What the command does: Compose reads `compose.yaml` in the folder you are in It downloads missing images, and then creates and starts a container for each service. `-d`: detached, as in `docker run -d` After a change to the file, run the command again: Compose re-creates only the containers whose setup changed
4. Check that everything works as before:
  - `docker compose ps`Like `docker ps`, but only for the containers of the compose file in this folder: python, dash and postgres are running (“Up”)
  - `docker compose logs postgres`Like `docker logs postgres`: Compose takes the name of the service: “Skipping initialization” shows that PostgreSQL uses the database in the volume
  - The Dash app works in your browser (droplet_IP:8050)
5. `docker compose down`Stops and removes the containers of the compose file The volumes and dvbi_network are `external`, so Compose keeps them stops and removes the three containers, and `docker compose up -d` creates them again from the file
