# Docker I

_Source: Docker I.html — 39 slides_

## 1. Docker I

## 2. Goal of Docker I lecture

- To understand and be able to use the basic functionality of the Docker technology
- To install Docker on a Linux machine
- To download images and run containers from images
- Understand the use of IP addresses and ports
- Setting up a Docker Bridge network
- Running Python, Dash and PostgreSQL container

## 3. What is Docker

- Docker is an open source project for building, shipping, and running programs
- It is a command line program, a background process, and a set of remote services which simplifies installing, running, publishing, and removing software
- Using an operating system technology called *containers*

## 4. Installing Docker

## 5. Install Docker

- https://docs.docker.com/engine/install/ubuntu/
- Run this command in the terminal of the Positron window that is connected to your droplet:
  - `curl -fsSL https://get.docker.com | sh`What the command does: `curl -fsSL https://get.docker.com` downloads Docker’s install script. `-fsSL`: stop on errors (`-f`), show no progress bar (`-s`) but still show errors (`-S`), and follow redirects (`-L`) `|` (the pipe) sends the script to `sh`, which runs it The script adds Docker’s package repository to the package manager (“apt”), so Linux knows where to get the Docker packages and can trust them. Then it installs the Docker engine: `docker-ce`, `docker-ce-cli`, `containerd.io` and the “buildx” and “compose” plugins (hover over the command to see what it does)
  - The script does not ask any questions, but prints a lot of text (including a “WARNING”) that you can ignore. Wait until the prompt is back, and then verify the installation (see below)
- Docker recommends the script for testing and development machines, such as our droplets, not for production servers
- Verify Docker installation
  - `docker run hello-world`
  - If you see the text “Hello from Docker!”, Docker is installed

## 6. Install Container Tools in Positron

- The Container Tools extension shows your containers, images, networks and volumes in Positron
- Install it in the Positron window that is connected to your droplet, because the extension must run where Docker runs:
  1. Click the Extensions icon in the bar on the far left
  2. Search for “Container Tools” and choose the extension from “ms-azuretools” (see below)
  3. Click “Install” (the button may say “Install in SSH: dvbi”)
  4. A container icon appears in the bar on the far left (see the next slide)

![The Container Tools extension from ms-azuretools in the Positron extensions list](Docker I_img/s06_1.png)

## 7. See your containers in Positron

- Click the container icon ![The container icon of the Docker extension](Docker I_img/s07_2.png) in the bar on the far left to open the containers pane
- Under “Containers” you find the “hello-world” container, which was created when you ran `docker run hello-world`
  - The container is not running: the red square and “Exited (0)” show that it has stopped
- Under “Images” you find the “hello-world” image, which Docker downloaded to create the container

- Delete the stopped container in the terminal: `docker rm [name of container]`
  - The name is shown next to “hello-world” in the pane (here “nice_solomon”; your container has another name)
  - The container is then removed from the containers pane (if it is still shown, click the refresh button at “Containers”)

![The containers pane in Positron: under Containers, the hello-world container (nice_solomon) has exited; under Images, the hello-world image](Docker I_img/s07_3.png)

## 8. Run containers

## 9. Docker ”Hello, World”

- What happened when you ran:
`docker run hello-world`?
- The “hello-world” image starts a new container and runs a command that gives the text-output you saw in the terminal. After the text is outputted, the small program exits, and the container is marked as stopped.
  - “hello-world” is the image nameStrictly, it is a *repository* on Docker Hub: a collection of versions (tags) of the image. Without a tag, Docker uses `hello-world:latest`
  - Image: A collection of files and metadata
  - Docker hub: public registry provided by Docker inc.

![Flowchart of docker run: Docker looks for the image on this computer; if it is not installed, Docker searches Docker Hub, downloads the image, installs the image layers, creates a new container and starts the program](Docker I_img/s09_4.png)

## 10. Docker ”Hello, World” again

- Run the hello-world again:
  - `docker run hello-world`
- As the image hello-world is already installed locally, a new container can immediately be built

![Flowchart of docker run when the image is already installed: Docker looks for the image on this computer, finds it, creates a new container and starts the program](Docker I_img/s10_5.png)

## 11. Containers

- Software run with Docker is run inside a container
- We can specify which resources (e.g., memory, RAM, and CPU) the container has access to
- Containes are not virtual machines
  - Virtual machines have virtual hardware and an operating system. They take longer to initialize and can have a resource overhead compared to containers.

## 12. Running software – a baseline

![A command line in user space starts a Hello World program and a text editor; below them are the operating system and the hardware: CPU, memory and IO (network interface, persistent storage, devices)](Docker I_img/s12_6.png)

Use a command line interface (CLI) to initiate programs

Two programs initiated

User space memory

Interface between programs and hardware

## 13. Running software – using Docker

![The command line and the Docker CLI in user space talk to the Docker daemon, which runs a web server, Hello World and a database in three container spaces on top of the operating system and the hardware](Docker I_img/s13_7.png)

Program 1:
Docker daemon (engine) should always be runnning

Program 2:
Docker command line interface (user interaction with Docker)

3 containers: Child processes of the Docker engine

## 14. What problem does Docker solve?

- Installing software and managing dependencies can be overcomplicated and inconsistent
- Helps organize software
- Improve portability → exactly the same software can be used across machines
  - When installed directly on macOS, Windows, or Linux operating systems, programs may not work equally well
  - Docker runs natively on Linux
  - Docker uses a single virtual machine on macOS and Windows
- Protecting the computer by “jailing” software in containers

## 15. Getting organized with Docker

![Four programs (photo-processing program, web server, picture-generating program, web service client program) sharing the libraries libssi, gcc, libjpeg, python and libjson](Docker I_img/s15_8.png)

![The same four programs, each in its own container (A to D) together with only the libraries it needs](Docker I_img/s15_9.png)

Complicated dependencies without Docker

Programs organized in Docker containers

## 16. Shipping containers - images

- We “ship” containers with *images*
- Images are
  - A way to package and distribute containers
  - A bundled snapshot of files needed to run programs inside a container
- We can create many containers from a single image
- To simplify the distribution of images, Docker uses *registries* and *indexes*

## 17. Docker commands - state of containers

- `docker ps`: See containers in running state

- `docker ps -a`: See all containers (both in running and created state)

- `docker remove [name of container]`: Remove a container in created state

![Output of docker ps with only the header row: no containers are running](Docker I_img/s17_10.png)

![Output of docker ps -a listing two exited hello-world containers, romantic_jepsen and confident_banzai](Docker I_img/s17_11.png)

![docker rm romantic_jepsen followed by docker ps -a, which now lists only confident_banzai](Docker I_img/s17_12.png)

No containers running

Two containers in the created state

After removing one container, only one container is in created state

## 18. Docker command line help

- `docker help`
  - List of basic syntax
- `docker help [command]`
  - E.g. `docker help ps`
- Try to:
  - Get command line help for the “docker remove” command
  - Get command line help for the “docker stop” command

## 19. Shared volumes

## 20. Shared volumes

1. **Persistence:** Docker volumes enable data to persist even after a container is deleted. This is beneficial for storing important data or state information for your applications.
2. **Data Sharing:** Volumes can be shared and reused among containers. This can facilitate communication and data exchange between services in separate containers.
3. **Host and Container Synchronization:** With Docker volumes, changes to data are immediately effective, both in the Docker host and inside the container. This makes working with dynamic data more efficient.
4. **Performance:** Volumes provide better performance than other storage options such as bind mounts. They are especially efficient when needing to store large amounts of data or high-speed read/write operations.

## 21. Creating shared volume

- `docker volume create data`
  - Creates a volume on the host machine which can be accessed from the containers
- `docker volume ls`
  - Returns a list of shared volumes
- You can also see the shared volumes in the Docker extension: click the container icon and open “Volumes” (see the screenshot)
  - Right-click a volume and choose “Inspect” to see where it is stored on the host (“Mountpoint”)
- `chmod o+rw /var/lib/docker/volumes/data/_data`What the command does: `chmod` changes the permissions of a file or folder `o+rw`: `o` (“others”) is all users who are not the owner of the folder (root) or in its group, `+` adds permissions, and `rw` is read and write `/var/lib/docker/volumes/data/_data` is the folder on the host where Docker stores the files of the volume “data” (its “Mountpoint”) So users other than root, such as the user a program in a container runs as, can also read and write the files in the shared volume (hover over the command to see what it does)
  - Gives other users than the root user read and write permission to the folder of the shared volume on the host
- Assignment: Create two shared volumes called “*postgres_data*” and “*app_data*”. Give read and write permission for other users than the root user in the host folder of each of the shared volumes.

![The Volumes section of the containers pane in Positron, with the volume data](Docker I_img/s21_13.png)

## 22. Creating Python and Dash containers

![Python logo](Docker I_img/s22_14.svg)

![Plotly Dash logo](Docker I_img/s22_15.png)

## 23. Get the Python container running

- `docker run -dit --name python -v data:/data astral/uv:python3.14-trixie-slim bash`
  - `docker run`: *start a container*
  - `-d`: *run in detach mode (the container runs in the background and does not tie up your terminal)*
  - `-it`: *Connects the bash Bash (“Bourne Again SHell”) is a shell: a program that reads the commands you type and runs them. It is also the shell in the terminal on your droplet. Here, it is the bash at the end of the docker run command in the container to a terminal (think of a terminal window), where it waits for input, which in turn prevents the container from stopping A container shuts down when its command has finished, unless something keeps it alive, like a program that keeps running or, in this case, bash waiting for input*
  - `--name python`: *The name of the container*
  - `-v data:/data`: *Mount the volume “data” to the container path “/data”*
  - `astral/uv:python3.14-trixie-slim`: *The name of the image: Python 3.14 and the package manager uv on a slim Debian Linux (“trixie”)*
  - `bash`: *The command the container runs (a shell). Without it, the container runs the default command of the image, uv , which prints its help text and stops*
- Here we used `docker run`, which automatically downloads the required image if it is not stored on the machine. One could also pull an image`docker pull astral/uv:python3.14-trixie-slim`: Download the image without creating a container without spinning up its container
- Check that the “python” container is running with `docker ps` or in the containers pane in Positron

## 24. Inspecting and entering a container

- `docker exec -it python bash`
  - `docker exec`: execute a command in a running container
  - `-it`: the i stands for *interactive*, and t for *terminal*
  - `bash`: the command executed: an interactive shell within the container
- The prompt changes to `root@[container ID]:/#`: you are now in the container
- `python --version`, `uv --version` and `id`: Python and uv come with the image, and you are the user root
- `git --version`: As the git command is not recognized, we see that **git is not installed yet**
- `exit`: leave the container and return to the host
- In Positron: right-click the container in the containers pane and choose “Attach Shell” to do the same as `docker exec -it`

![Terminal: docker exec -it python bash, then python --version gives Python 3.14.7, uv --version gives uv 0.12.19, id gives uid=0(root), and git --version gives bash: git: command not found](Docker I_img/s24_16.png)

git is not installed in the image. We add it when we build our own image in Docker II

## 25. Persistent storage in the shared volume

- Enter the python container (`docker exec -it python bash`), and save one file in the file system of the container and one in the shared volume:
  - `echo "Saved in the container" > /container.txt`What the command does: `echo` prints the text that follows it, here “Saved in the container” `>` sends what a command prints to a file instead of to the screen. The file is created, or overwritten if it already exists Read the whole command as: write the text “Saved in the container” into the file `/container.txt`, which lies in the top folder (`/`) of the container’s own file system
  - `echo "Saved in the shared volume" > /data/volume.txt`The command works the same way as the one above, but now the file is saved in the shared volume, which is mounted at `/data`, instead of in the container’s own file system
  - `exit`
- Remove the python container, and create a new one from the same image:
  - `docker rm -f python`: *-f stops the container before it is removed*
  - `docker run -dit --name python -v data:/data astral/uv:python3.14-trixie-slim bash`
- Print both files from the new container: `docker exec python cat /container.txt /data/volume.txt`What the command does: `docker exec python` runs a command inside the container “python”, but from the terminal on your droplet: you do not enter the container `cat /container.txt /data/volume.txt` is the command that runs in the container: `cat` prints the content of the two files The output is shown in the terminal on your droplet (below)
![Terminal: docker exec python cat /container.txt /data/volume.txt prints cat: /container.txt: No such file or directory, and then Saved in the shared volume](Docker I_img/s25_17.png)
- The file in the container is gone, while the file in the shared volume persists. You also find it on the host in `/var/lib/docker/volumes/data/_data`
- Note: `docker restart python` keeps both files. The files of a container are only deleted when the container is removed

## 26. A Dash app in the shared volume

```python
from dash import Dash, Input, Output, dcc, html
import plotly.express as px

df = px.data.gapminder()
countries = sorted(df["country"].unique())

app = Dash()
app.layout = [
    html.H1("Life expectancy"),
    dcc.Dropdown(countries, "Denmark", id="country"),
    dcc.Graph(id="graph"),
]

@app.callback(Output("graph", "figure"), Input("country", "value"))
def update_graph(country):
    dff = df[df["country"] == country]
    return px.line(dff, x="year", y="lifeExp")

app.run()
```

- We will now make a Dash app available on the internet using a Docker container
- First, we take a simple Dash app (see the code on the left) and save it in the shared volume “app_data”, so it is ready for the container we create on the next slide:
  1. In Positron: File → New File → Text File. Paste the code into this new text file
  2. File → Save As…, and save it as `/var/lib/docker/volumes/app_data/_data/app.py`
- Note: The data (gapminder) for the app comes with plotly

## 27. Get the Dash container running

- `docker run -d --name dash -p 8050:8050 -e HOST=0.0.0.0 -v app_data:/app astral/uv:python3.14-trixie-slim uv run --with dash --with pandas /app/app.py`
  - `-p 8050:8050`: The first 8050 is the host machine port, and the next 8050 is the port for the container (Dash uses port 8050). We map from the host machine port to the container port. Hence, when you connect to port 8050 on the host (e.g., “droplet_IP:8050”) Docker will redirect traffic to the container.
  - `-e HOST=0.0.0.0`: *Makes the Dash app reachable from the droplet (see more in the slides on networks)*
  - `-v app_data:/app`: *Mount the volume “app_data” (with app.py) to the container path “/app”*
  - `astral/uv:python3.14-trixie-slim`: *The same image as the python container, so it is not downloaded again*
  - `uv run --with dash --with pandas /app/app.py`: *The command the container runs: uv installs Dash and pandas and runs the app*
- `docker logs dash`: see the output of the container
  - The first start takes a few seconds, as uv downloads Dash and pandas. The app is running when you see “Dash is running on http://0.0.0.0:8050/”
  - In Positron: right-click the container in the containers pane and choose “View Logs”

## 28. See the Dash app in your browser

- Find the ipv4 address of your droplet, and open the app in your browser using port 8050 (e.g., 165.22.92.178:8050)
- Try it on your phone as well: the port is open to the internet, so everybody who knows the address can see the app
- Every new dash container downloads Dash and pandas again: they are installed in the container, not in the image. In Docker II, we build our own image with them installed

![The Dash app in the browser: the title Life expectancy, a dropdown with Denmark chosen, and a line chart of life expectancy in Denmark from 1952 to 2007](Docker I_img/s28_18.png)

## 29. Inspect the containers

- `docker ps`
  - Check which containers are currently running

![Output of docker ps showing two running containers from the image astral/uv:python3.14-trixie-slim: dash (command uv run --with dash, port 8050) and python (command bash)](Docker I_img/s29_19.png)

Command executed in container

Network ports exposed by container

Names of containers

## 30. Container states

”Up”

”Up (paused)”

”Exited”

Restarting

No container

**start**

**stop**

**restart**

**unpause**

**pause**

**run**

**remove**

`docker ps -a`: Inspect containers in ”Up”, ”Exited” and ”Up (paused)” states

`docker ps`: Inspect containers in only ”Up” and ”Up (paused)” states

## 31. Networks

## 32. Interface and ports

- A *protocol:* A communication system defined by rules
  - Like a language: Two parties agree on a common form of communication
  - Hypertext Transfer Protocol (HTTP) is the network protocol for the World Wide Web
- An *interface* connects a host (e.g., a specific computer) to a network. It has an address on that network and is the entry point for communicating with the host
  - A host has an interface on every network it is connected to
- The address of the interface is an *IP address* and is defined by the Internet Protocol
- A *port* is a specific recipient or sender on a specific IP address
- Often, programs are linked to a specific port by default
  - Dash defaults to port 8050
  - PostgreSQL defaults to port 5432

## 33. Several networks

1. The network the host (computer) is connected to (e.g., a local network or the internet)
2. The loopback network (`127.0.0.1`, also called `localhost`): The host’s connection to itself
  - Every container has its own loopback, so `localhost` in a container is the container itself
3. The default network Docker creates to connect containers: `bridge`
  - The term *bridge* refers both to a network type (driver) for connecting containers and to a specific default network called `bridge`
  - New containers are connected to it unless we choose another network
4. Networks we create ourselves, e.g., `dvbi_network` (usually also of type *bridge*)

- A container has its own interface and IP address on each Docker network it is connected to
- Containers on the same network can reach each other
  - On the default `bridge` network: Only by IP address
  - On networks we create ourselves: Also by container name, e.g., `postgres`
- A Docker network is a first-class entity: It is not bound to objects like containers

## 34. The droplet and its containers

[interactive widget (Interactive model: the droplet and its containers as buildings on the internet and on Docker's network): Docker I_widgets/widget1.html]

## 35. Inspecting the Docker network

- `docker network ls`
![Output of docker network ls listing the networks bridge, host and none, all with local scope](Docker I_img/s35_20.png)
  - *Bridge:* Provides intercontainer connectivity on the same machine
  - *Host: Containers connected to host interact with the host network*
  - *None: Containers connected to this does not have network connectivity outside themselves*
  - Local scope: The network is constrained to the host running Docker

## 36. Build a new network

- `docker network create --driver bridge --attachable --scope local --subnet 10.0.42.0/24 --ip-range 10.0.42.128/25 dvbi_network`
  - `docker network create`: Command to build a new network
  - `--driver bridge`: Using the bridge driver to create a bridge network
  - `--attachable`: Allows us to attach and detach containers at any time
  - `--scope local`: A network only available on the host
  - `--subnet 10.0.42.0/24`: *Considers all IP-addresses from 10.0.42.0 to 10.0.42.255 as local*
  - `--ip-range 10.0.42.128/25`: *Only allocate IP-addresses to new containers in the range from 10.0.42.128 to 10.0.42.255*
    - *Hence we reserve the first IP-addresses for other purposes like manual assignment of IP adresses*

## 37. Attach a container to the network

- `docker network connect dvbi_network python`
  - `docker network connect`: Command to connect a container to network
  - `dvbi_network`: The network name
  - `python`: The container name
- `docker network connect dvbi_network dash`: connect the dash container as well

## 38. Run postgres sql container and connect to network

- `docker run -p 5432:5432 --name postgres -e POSTGRES_PASSWORD=ThisIs4ThePassword -e POSTGRES_USER=postgres -d -v postgres_data:/var/lib/postgresql postgres`
  - `-v postgres_data:/var/lib/postgresql`: *Mount the volume “postgres_data” to the folder where PostgreSQL (version 18 and newer) stores its data*
- `docker network connect dvbi_network postgres`

## 39. Inspect the network

- `docker network inspect dvbi_network`

![Output of docker network inspect dvbi_network listing the dash container with IPv4 address 10.0.42.130, the postgres container with 10.0.42.131 and the python container with 10.0.42.129](Docker I_img/s39_21.png)

- `/24`: The first 24 of 32 bits (10.0.42) identify the network; the last 8 bits (e.g., 130) identify the container

IP address on bridge network for dash container

IP address on bridge network for postgres container

IP address on bridge network for python container
