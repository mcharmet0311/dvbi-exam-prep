# Guest lecture and exercises

_Source: Guest lecture and exercises.html — 17 slides_

## 1. Guest lecture and exercises

## 2. Today

- Guest Lecture: Hareesh Ramachandran (Senior Full-Stack Engineer at Nordic Analytics)
- Exercises: Docker images, Docker Compose, networks, `.env` files, Git, a star schema and a join

## 3. Guest lecture

## 4. Exercises

- In the exercises, we have the setup of the lectures, as at the end of Data integration II:
  - the python, postgres and dash containers are already running on your droplet
  - they were started with `docker compose up -d` in the project folder `/root/dvbi`

1. Docker terms
2. The python Dockerfile
3. Building the image again

- Go through the course evaluation

1. A test copy of the Dash app
2. Mistakes in `compose.yaml`

1. Hosts and ports
2. A new key in `.env`
3. Error messages
4. What goes into Git?
5. A refused push
6. From a table to a star schema
7. Inner join and case when

## 5. Exercise 1: Docker terms

[interactive widget (name=terms, Exercise: drag each Docker term onto what it is): Guest lecture and exercises_widgets/widget1.html]

## 6. Exercise 2: The python Dockerfile

[interactive widget (name=dockerfile, Exercise: fill in the blanks of the python Dockerfile and of the commands that build the image): Guest lecture and exercises_widgets/widget1.html]

## 7. Exercise 3: Building the image again

[interactive widget (name=cache, Exercise: after two changes, choose which build steps are cached and which run again): Guest lecture and exercises_widgets/widget1.html]

## 8. Course Evaluation

## 9. Exercise 4: A test copy of the Dash app

[interactive widget (name=compose, Exercise: fill in the blanks of a second Dash service in compose.yaml): Guest lecture and exercises_widgets/widget1.html]

## 10. Exercise 5: Mistakes in compose.yaml

[interactive widget (name=mistakes, Exercise: click the four wrong lines in compose.yaml): Guest lecture and exercises_widgets/widget1.html]

## 11. Exercise 6: Hosts and ports

[interactive widget (name=hosts, Exercise: choose the host and the port of each connection): Guest lecture and exercises_widgets/widget1.html]

## 12. Exercise 7: A new key in .env

[interactive widget (name=env, Exercise: tick the commands after which the python container gets a new key from .env): Guest lecture and exercises_widgets/widget1.html]

## 13. Exercise 8: Error messages

[interactive widget (name=errors, Exercise: drag the cause onto each of six error messages): Guest lecture and exercises_widgets/widget1.html]

## 14. Exercise 9: What goes into Git?

[interactive widget (name=gitignore, Exercise: drag each file of the project into Commit to Git or Ignore): Guest lecture and exercises_widgets/widget1.html]

## 15. Exercise 10: A refused push

[interactive widget (name=conflict, Exercise: drag the steps after a refused push into the right order): Guest lecture and exercises_widgets/widget1.html]

## 16. Exercise 11: From a table to a star schema

[interactive widget (name=star, Exercise: fill in a star schema for four insurance claims: drag the keys of the dimensions into the fact table, and choose the missing values of the dimensions): Guest lecture and exercises_widgets/widget1.html]

## 17. Exercise 12: Inner join and case when

[interactive widget (name=casewhen, Exercise: fill in the blanks of a query with an inner join and case when, from the two tables and the result): Guest lecture and exercises_widgets/widget1.html]

## Interactive widgets (JS-rendered; text not extractable statically)

**widget1:** The exercises of lecture 17 ("Guest lecture and exercises.qmd"), after the guest lecture: 45 minutes on the Docker and data integration lectures, then a star schema and a query on it. Each slide shows this page in an iframe, and the iframe's name says which exercise to show: terms drag Docker terms onto what they are (nine terms, eight descriptions: one is left over) dockerfile fill in the blanks of python/Dockerfile and of the commands that build python:1.1.0 cache after two different changes, which build steps are CACHED and which run again (dropdowns) compose fill in the blanks of a new service dash_test: the same image as dash, port 8051 on the droplet. A box under the file recalls volume versus bind mount (Docker II), and that the test app has no volume (the user's request, 2026-12-01) mistakes click the four wrong lines in the course's compose.yaml (added on 2026-11-30, the user's request) compose and mistakes show the project folder as the decks do (the folder-tree cards of the theme, the user's request, 2026-12-01): mistakes shows the part that compose.yaml points to hosts the host and the port for five connections: on the droplet, and from the laptop (dropdowns) env a new key in .env: tick the commands after which etl.py in the python container gets it errors drag the cause onto each of six real error messages (one cause is left over) gitignore drag the files of /root/dvbi into "Commit to Git" or "Ignore" conflict a refused push: drag five steps into an order that gets both commits onto GitHub (one is not needed). A box recalls the five Git commands of the steps, one sentence each in the words of the Git lecture, with the button in Positron that the students used for it; in alphabetical order, so that it does not give the order away (the user's request, 2026-12-01) star a table of four insurance claims and a given star schema for it: drag the keys of the dimensions into the fact table, and choose the missing values of the dimensions (added on 2026-11-30, the user's request: practice for Question 2 of the ordinary exam, with other data than NordShop's orders; the exercise does not name the type of the fact table, it only says that the star schema is one way to structure the table). The keys of dim_claim_type may be given to the claim types in any order: the check only asks that each type has one row and that the fact table points to the right one. casewhen the star schema's fact_claim and dim_date, a query with seven blanks (an inner join and case when), and its result: fill in the blanks from the tables and the result (added on 2026-11-30, the user's request: practice for 2.3 b of the ordinary exam, a status with case when on an inner join with the date dimension). The texts in quotes are checked with their case, as SQL copies them as they are. Opened on its own, the page shows the exercise named after # in the address (exercises.html#cache). Everything is checked in the browser, so the page works without a server or internet, also when the deck is packed into one file (make-single-file.ps1 turns the iframes into data: addresses; the name stays). Every result, error message and claim in the exercises and the feedback was run on 2026-11-30 on the WSL stand-in of a droplet (Ubuntu 24.04, Docker 29.9.3, Compose v5.7.1, git 2.43.0, uv 0.13.7) with the course's /root/dvbi: compose.yaml as at the end of the data integration lectures, python:1.1.0, dash:1.1.0, postgres. - cache: python:1.1.0's Dockerfile built, then (A) uv add plotly + uv export + build: CACHED apt-get, COPY and uv pip run (8.1 s); (B) curl added to the apt-get line: all three steps run (35.3 s). A comment added at the top of the Dockerfile left every step CACHED. - compose: dash_test with "8051:8050" answered 200 on the droplet's port 8051 while dash kept running; only dash_test was created. The wrong answers gave the messages quoted in the hints ("8050:8050": port is already allocated; "8051:8051": Connection reset by peer; dash_test without ./: undefined volume; a second environment key: mapping key already defined; bridge: undefined network; dash:1.0.0 and dash: pull access denied; python:1.1.0: ModuleNotFoundError). ./dash_test/ and /root/dvbi/dash_test work as well. - mistakes: the file of the end of lecture 16, each mistake alone, with lecture 16's dash image (with dash-bootstrap-components) and app.py. env_file ./.env in dash: "Started", then Exited (1), and docker compose logs dash ends with KeyError: 'POSTGRES_USER'. "5432:5433": Python on the droplet (host localhost) gets "server closed the connection unexpectedly", the python container still reads the database. shared_volumes: instead of volumes: (on 2026-12-01 it replaced the mistake external: true not indented under dvbi_network, the user's request; tested that day in WSL with Compose v5.7.0, docker compose up -d --dry-run): "validating /root/dvbi/compose.yaml: additional properties 'shared_volumes' not allowed" (the path there was the test's), and the same file with volumes: validates. HOST: localhost (on 2026-12-01 it replaced the mistake command: python app.py, the user's request; tested that day in WSL with a throwaway Compose service named dash from dash:1.1.0, Dash 4.5.0, which passes HOST to the server): the container stays Up, a request from outside to the published port cannot connect (curl from Windows: Could not connect to server), another container on the network gets Connection refused at dash:8050. 127.0.0.1 behaves the same. The user also suggested HOST: dash, but that works: inside the container dash resolves to the container's own address on the network, where the published port and the other containers connect (200 from outside and from another container; only localhost:8050 inside the dash container is refused). The command line stays, right as in lecture 16: without it the container runs the image's CMD, uv, which prints its help and exits (Exited (2)). - hosts: from the python container dash_test:8050 -> 200, dash_test:8051 and localhost:8050 -> Connection refused; the droplet's localhost:5432 reaches the database, the name postgres does not resolve there ([Errno -3] also through systemd-resolved, as on a droplet). The droplet's own IP address would also reach the published ports from the droplet and from the containers, so the laptop rows ask for the port only. - env: docker restart python, docker compose restart python and a new docker exec kept the old key; docker compose up -d (in /root/dvbi, and also in /root/dvbi/python, as Compose looks in the parent folders) and down + up -d gave the new key; in /root: "no configuration file provided: not found". - errors: the six messages as printed (the long container id in the first is shortened; "…" marks the lines left out). The KeyError is etl.py's own, with docker exec, after the python service was created without ./.env. The Connection refused of host="localhost" in the python container, and the failed name postgres on the droplet, come from etl.py's load code alone (the engine and a query), as the key on the stand-in is a placeholder and etl.py itself stops earlier at the API's answer: the error lines are those of the load. - gitignore: git check-ignore -v with the course's .gitignore (.env, __pycache__/, .venv, *.log). - conflict: a bare repository played GitHub (its path in the push message is replaced by GitHub's address). git add before the edit committed the markers, and Python then stops with a SyntaxError; git commit before git add: "Committing is not possible because you have unmerged files". - star: the star schema with the answer's rows, primary and foreign keys, built in PostgreSQL 12 (a throwaway server): the foreign keys accept the rows, to_char gives Monday to Thursday for 23-26 November 2026, and inner joins with dim_date in its four roles give back the four claims of the first table, with an empty date for each step that has not happened. - casewhen: the query, and every wrong answer that a remark describes, run on the same tables in PostgreSQL 12: joins on approved_date_key, inspected_date_key and reported_date_key give the dates in the remarks, on claim_type_key no rows; d.day_name gives Thursday and Not yet; the errors quoted (column d.paid_date_key does not exist, column f.full_date / f.date_key does not exist, operator does not exist: integer = date); with NULL instead of -1 in paid_date_key, the inner join keeps only claim 501. Built on the exercises of SQL in practice III and IV (widgets/exercises.html there): the same look, blanks, dropdowns, tick boxes and chips (drag with a mouse or a finger, or click a chip and then the place where it goes).
