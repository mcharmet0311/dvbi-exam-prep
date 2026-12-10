# Scheduling jobs

_Source: Scheduling jobs.html — 22 slides_

## 1. Scheduling jobs

## 2. Monitor resources and housekeeping

- Before we begin on scheduling, we take a step back and do some “housekeeping”
- It is important to keep an eye on available resources (e.g. disk usage and RAM)
  - As you are using a small virtual machine on DigitalOcean (2 GB of memory, and Positron uses about half of it), managing your memory usage is especially important to avoid “crashing” your droplet
- It is also good practice to regularly do “housekeeping” by removing old images and containers you do not plan to use
- Do the housekeeping on the next two slides

## 3. Housekeeping

1. Go to your droplet’s page on DigitalOcean and check the memory usage, disk usage and CPU utilization under “Insights”
  - Pay special attention to the memory usage
  - In the terminal, `free -h` shows the memory and `df -h /`With `/`, `df` shows only the droplet’s disk, in one line Without `/`, it lists many lines, e.g. one per running container the disk. The column “available” in `free -h` shows how much memory is left for new programs
2. Investigate which containers you currently have (each running container consumes some memory)
  - Use `docker ps` to check the containers that are running, and `docker ps -a` to also see the stopped ones
  - Or look in the containers pane in Positron (Docker I): click the container icon ![The container icon of the Container Tools extension](Scheduling jobs_img/s03_1.png) in the bar on the far left. It shows both the running and the stopped containers
  - Use `docker stats` to see how much memory each of your containers is using. It keeps updating the numbers until you press Ctrl+C

## 4. Housekeeping

1. Remove the stopped containers that you do not plan to use, e.g. the hello-world containers from Docker I
  - `docker rm [name of container]` removes a stopped container. `docker ps -a` shows the names
  - Keep your python, dash and postgres containers
2. Remove images that you do not intend to use
  - Note: keep the images of your three containers (`python:1.0.0`, `dash:1.0.0` and `postgres`) and `astral/uv:python3.14-trixie-slim`, which your own images are built from
  - For example, to remove the hello-world image you can run `docker rmi hello-world`
  - `docker image prune` removes the dangling images (Docker II)

## 5. Why scheduling?

Resource management

Avoid intensive updates during peak usage times

E.g. estimate machine-learning models early in the morning

Facilitate up-to-date reports and visualizations

E.g. ensure that BI consumers have continuously updated information

Can be an auditing requirement

E.g. mandatory monthly reports from a pharmaceutical company

Automated backups

E.g. database backup

Avoids manual updating

Frees time and is less error‑prone

E.g. avoid manually fetching the latest data, estimating machine-learning models, and writing results to reports every morning

## 6. Using cron

- We will use *cron* to run our Python scripts at different times
- cron is a program that runs in the background on Linux. It comes with Ubuntu, so it already runs on our droplet
  - Check it in the terminal: `systemctl is-active cron``systemctl` manages the services: programs that Ubuntu runs in the background, such as cron and Docker `is-active cron` asks whether cron is running prints `active`
- cron keeps its list of jobs in the *crontab*, and every minute it starts the jobs whose time has come

## 7. The crontab

- The *crontab* (cron table) is your list of jobs for cron. Each line is one job: when it runs, and the command to run
- We write the jobs in the file `crontab.txt`. You create it in the project folder, `/root/dvbi` (right), in Positron like any other file
- Install the file as your crontab: `crontab /root/dvbi/crontab.txt``crontab` copies the lines of the file into your crontab, in place of the jobs that were there When you change `crontab.txt`, install it again. From the next minute on, cron runs the jobs on their schedules

/root/dvbi project folder

- 13-apis/
- 14-scheduling/ this lecture
- crontab.txt your jobs: create the file here
- .gitignore
- pyproject.toml

Why a file?

- The DigitalOcean tutorial (this lecture’s reading) uses `crontab -e`, which opens the crontab in an editor in the terminal
- We write the jobs in `crontab.txt` instead. Then we edit them in Positron, and they go into Git with the scripts they run

## 8. Changing and removing cron jobs

- The crontab holds all the information about the active jobs

| To | Do |
|---|---|
| Add, change or remove a job | Edit crontab.txt , then install it again: crontab /root/dvbi/crontab.txt . This replaces all active jobs with the jobs in the file |
| Pause a job | Put # in front of its line, and install the file again |
| See the active jobs | crontab -l |
| Remove all active jobs | crontab -r . It asks no questions. The file crontab.txt stays, so you can install the jobs again |

## 9. An example crontab

- How a crontab can look: the jobs of a made-up hedge fund
- It is only an example: do not put these jobs in your own `crontab.txt`

crontab.txt of a fictional hedge fund

```bash
# The fund's jobs. All times are UTC (the droplet's clock)

# Back up the database every night at 01:30
30 1 * * * cd /root/fund/backup && /root/.local/bin/uv run backup_db.py >> backup_db.log 2>&1
# Estimate the forecasting models again on Saturdays at 02:00, when the droplet is not busy
0 2 * * 6 cd /root/fund/models && /root/.local/bin/uv run estimate_models.py >> estimate_models.log 2>&1
# The monthly report to the investors, on the 1st of each month at 05:00
0 5 1 * * cd /root/fund/reports && /root/.local/bin/uv run investor_report.py >> investor_report.log 2>&1
# The risk report for the portfolio managers, Monday to Friday at 06:00
0 6 * * 1-5 cd /root/fund/risk && /root/.local/bin/uv run risk_report.py >> risk_report.log 2>&1
# The latest stock prices every 15 minutes from 07:00 to 16:45, Monday to Friday
*/15 7-16 * * 1-5 cd /root/fund/prices && /root/.local/bin/uv run fetch_prices.py >> fetch_prices.log 2>&1
# The day's trades into the database, Monday to Friday at 17:30
30 17 * * 1-5 cd /root/fund/trades && /root/.local/bin/uv run load_trades.py >> load_trades.log 2>&1
# Paused: news every 10 minutes, while the news provider changes its API
# */10 * * * * cd /root/fund/news && /root/.local/bin/uv run fetch_news.py >> fetch_news.log 2>&1
```

How to read it

- Each job has a comment line above it: what the job does, and when
- A job line starts with its schedule, five fields (slides 17-19), and then the command to run (slides 13-14)
- The last job is paused: its line starts with `#` (slide 8)

## 10. Creating your own cron scheduled job

## 11. A Python script to schedule

1. Create the folders `14-scheduling` and `14-scheduling/data`. Right-click `14-scheduling` → Set as Working Directory in Active ConsolePositron runs `import os; os.chdir('/root/dvbi/14-scheduling')` in the console. This sets the working directory for the code you run in the console The relative path `data/count.txt` in the script then means `/root/dvbi/14-scheduling/data/count.txt` The top bar of the console shows the working directory, `~/dvbi/14-scheduling` After a restart of Python, do it again
2. Create the file `14-scheduling/increment_one.py`:
```python
from datetime import datetime
from pathlib import Path

count_file = Path("data/count.txt")

if count_file.exists():
 count = int(count_file.read_text()) + 1
else:
 count = 1

count_file.write_text(str(count))

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"{now}: count is {count}")
```
`datetime` handles dates and times. It comes with Python, so there is nothing to install
`Path` is a class for the paths of files and folders. It also comes with Python
`Path(...)` creates a `Path` object for the file that keeps the count from one run to the next A relative path: Python looks for it in the working directory, `14-scheduling` (step 1)
`.exists()` is `True` when the file is there. The first time the script runs, it is not
`.read_text()` is a method of the `Path` class. It reads the text in the file, e.g. `"2"` `int()` turns it into the number 2, and we add one
No file yet: the first run counts 1
`.write_text()` is a method of the `Path` class. It writes the new count to the file `str()` is a built-in function: it turns the number into text
The date and time now, as text: year-month-day hour:minute:second. The droplet’s clock runs in UTC (slide 18)
Prints e.g. `2026-11-18 20:40:16: count is 1`. When cron runs the script, the line goes to a log file (slide 14)
3. Run all the lines: the console prints the time and `count is 1`

/root/dvbi project folder

- 13-apis/
- 14-scheduling/ this lecture
  - data/ the script keeps `count.txt` here
  - increment_one.py
- crontab.txt the jobs (slide 7)

Keeping the count

- cron starts the script anew at every run: Python starts, runs the script and stops, so the variables of one run are gone at the next. The count must be saved in a file

## 12. Aside - a Python deep dive into hidden objects

In `increment_one.py` (slide 11), this line makes the time text:

```python
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
```

name

class

method

object (hidden)

method

1. The name `datetime` points to the class `datetime`: `from datetime import datetime` gave it this name
2. `.now()` is a method of the class. It creates a temporary `datetime` object for the time now, which is hidden in memory: no name points to it, so we cannot see it directly in the code
3. `.strftime()` is a method of that object. It creates a `str` object: the time as text
4. When `.strftime()` is done, no name points to the `datetime` object, so Python removes it from memoryThis is called garbage collection: Python frees the memory of objects that nothing uses any more
5. `now =` makes the name `now` point to the `str` object

Names

In memory

1

datetime

no name

5

now

Class

`datetime`the blueprint for `datetime` objects

Object of class `datetime`

`2026-11-19 15:07:55.231590`

**4**removed

Object of class `str`

`'2026-11-19 15:07:55'`

2

.now()

3

.strftime(...)

The same in two lines

```python
right_now = datetime.now()
now = right_now.strftime("%Y-%m-%d %H:%M:%S")
```

In the console, `right_now` shows the object: `datetime.datetime(2026, 11, 19, 15, 7, 55, 231590)`

- Now the `datetime` object has a name, `right_now`, so it stays

## 13. Run the script as cron will

In your terminal

In `14-scheduling`, `uv run increment_one.py` works:

- uv’s folder, `/root/.local/bin`, is on the terminal’s `PATH``PATH` lists the folders where the shell looks for programs uv’s install script put uv in `/root/.local/bin`, and every new terminal adds that folder to its `PATH` (lecture 13)
- `increment_one.py` and `data/count.txt` are in the current folder

In a cron job

cron runs the job in a new shellA shell is the program that reads commands and runs them. In your terminal it is bash, and cron uses `/bin/sh` The terminal is the window around a shell: it sends what you type to the shell and shows what comes back cron’s shell has no terminal: nobody sees what the job prints, so it must go to a log of its own:

- Its `PATH` only has Ubuntu’s own folders, such as `/usr/bin`. So the job calls uv by its full path, `/root/.local/bin/uv`
- It starts in `/root`. So the job needs to go to the lecture folder first: `cd /root/dvbi/14-scheduling`Why not the full path to the script instead? uv finds the script, but runs it in `/root`: Python looks for `/root/data/count.txt`, and the job stops with a `FileNotFoundError` After `cd`, relative paths such as `data/count.txt` work as in the console

1. In the terminal, run the script twice, with exactly the commands that cron will run:
```bash
cd /root/dvbi/14-scheduling
/root/.local/bin/uv run increment_one.py
```
Go to the lecture folder: the working directory of the script
`uv run` runs the script with the project’s Python and packages, as in lecture 13 `/root/.local/bin/` is the folder where uv is

Terminal

```
root@dvbi2026:~# cd /root/dvbi/14-scheduling
root@dvbi2026:~/dvbi/14-scheduling# /root/.local/bin/uv run increment_one.py
2026-11-18 20:40:29: count is 2
root@dvbi2026:~/dvbi/14-scheduling# /root/.local/bin/uv run increment_one.py
2026-11-18 20:40:37: count is 3
```

`~` in the prompt is your home folder, `/root`

The same `data/count.txt` as the run in the console (slide 11): it held 1, so this run counts 2

The second run reads 2 from the file and counts 3

## 14. Creating the first cron job

1. Create the file `crontab.txt` in the project folder `/root/dvbi`, with these two lines. Press Enter after the last line`crontab` only installs a file whose last line ends with a line break. Without it, `crontab` says: `new crontab file is missing newline before EOF, can't install.`
```bash
# Our first cron job: runs increment_one.py every minute
* * * * * cd /root/dvbi/14-scheduling && /root/.local/bin/uv run increment_one.py >> increment_one.log 2>&1
```
**1****2****3**
1. When the job runs: `* * * * *` is every minute (slide 17)
2. What it runs: the two commands from slide 13, on one line. `&&` runs the second command only if the first one worked
3. Where the output goes: `>>` appends the output of `increment_one.py` at the end of the file `increment_one.log` in `14-scheduling`, and `2>&1`A program has two outputs: 1 for its normal output and 2 for its error messages. `2>&1` sends output 2 where output 1 goes: into the log adds the error messages too. Without this part, cron throws the output away

- A line that starts with `#` is a comment, which cron skips: we use it to describe the job
- A job must be on one line: cron cannot continue a line with `\`

## 15. Installing and inspecting the job

1. Install the file as your crontab: `crontab /root/dvbi/crontab.txt``crontab` with a file name replaces your crontab with the lines of the file cron reads the new crontab when the next minute begins: no restart is needed
2. List your active jobs: `crontab -l`
3. A few minutes later, look at the log: `cat increment_one.log``cat` prints a file in the terminal `tail -f increment_one.log` goes on printing the new lines as they come. Ctrl+C stops it, or open the file in Positron

1. Keep the logs out of Git: add these lines at the end of `.gitignore`
```bash
# Logs of the cron jobs
*.log
```

Terminal

```
root@dvbi2026:~/dvbi/14-scheduling# crontab /root/dvbi/crontab.txt
root@dvbi2026:~/dvbi/14-scheduling# crontab -l
# Our first cron job: runs increment_one.py every minute
* * * * * cd /root/dvbi/14-scheduling && /root/.local/bin/uv run increment_one.py >> increment_one.log 2>&1
root@dvbi2026:~/dvbi/14-scheduling# cat increment_one.log
2026-11-18 20:41:01: count is 4
2026-11-18 20:42:01: count is 5
2026-11-18 20:43:01: count is 6
```

`crontab` prints nothing when the file is installed

Your active jobs: the lines of `crontab.txt`

Your active jobs: the lines of `crontab.txt`

cron’s first run: the count goes on from the runs on slides 11 and 13

Then one run every minute

Then one run every minute

- Complete the steps from slides 11 to 15

## 16. When a job fails

- Look in the log: it holds what the job prints, including its error messages. Typical errors:

| The log shows | Why | Fix |
|---|---|---|
| /bin/sh: 1: uv: not found | uv without its folder | Write /root/.local/bin/uv |
| error: Failed to spawn: increment_one.py | No cd to the lecture folder | Start the command with cd /root/dvbi/14-scheduling && |
| FileNotFoundError: [Errno 2] No such file or directory: 'data/count.txt' | The folder data is missing, or the job does not cd to the lecture folder | Create the folder 14-scheduling/data , or add the cd |
| There is no log file in 14-scheduling | The job has not run yet, or the path after cd is wrong. Without cd , the log is in /root | Check the schedule and the cd with crontab -l |

## 17. Cron schedule

- `*` means any value: `* * * * *` runs the command every minute
- One can set the cron schedule in many complicated ways, but we will only be concerned with the basics. The cron syntax is explained in more detail in many places, e.g. here (the reading for this lecture)

## 18. Cron schedule examples I

| Schedule | Runs |
|---|---|
| 0 * * * * | Every time the minute is 0 |
| 0 * * * 1,2 | Every time the minute is 0 and it is Monday or Tuesday |
| 20 * * * 1,2 | Every time the minute is 20 and it is Monday or Tuesday |
| 20 14 * * * | Every time the minute is 20 and the hour is 14 |
| 59 23 1,30 * * | Every time the minute is 59, the hour is 23, and it is the 1st or the 30th of the month (watch out for February) |

- The droplet’s clock runs in UTC: `date`Prints e.g. `Wed Nov 18 20:40:28 UTC 2026` shows the time. Danish time is UTC + 1 hour in winter and UTC + 2 hours in summer, so in winter `20 14 * * *` runs at 15:20 Danish time

## 19. Cron schedule examples II

- `-` gives a range, both ends included: `9-17` in the hour field is 9, 10, …, 17
- `/` gives a step: `*/15` in the minute field is every 15th minute, counted from 0: 0, 15, 30 and 45

| Schedule | Runs (UTC) |
|---|---|
| */15 * * * * | Every 15 minutes, when the minute is 0, 15, 30 or 45 1 |
| 0 */6 * * * | Every 6 hours, at 00:00, 06:00, 12:00 and 18:00 |
| 0 9-17 * * * | Every hour from 09:00 to 17:00 |
| 30 6 * * 1-5 | At 06:30 on weekdays, Monday (1) to Friday (5) |
| */10 9-16 * * 1-5 | Every 10 minutes from 09:00 to 16:50, Monday to Friday |

1. The step must be within the field’s range (0 to 59 for minutes): `*/100 * * * *` is not interpreted as 100 minutes, but will trigger cron when the minute is 0

## 20. Cron schedules - quiz

[interactive widget (name=schedules, Quiz: drag each cron schedule onto when it runs): Scheduling jobs_widgets/widget1.html]

## 21. When cron is not enough

- cron starts a job at most once a minute, and only knows the droplet’s clock (UTC)
- Dedicated schedulers can do more: e.g. the Python library APScheduler and systemd timers in Ubuntu can run jobs every second, in any time zone
- A loop can also be a simple way to update more often than once a minute: cron starts a script once a day, and it loops. E.g. stock prices every second while the New York Stock Exchange is open, 09:30 to 16:00 New York time
- cron starts the script at 13:30 UTC: 09:30 in New York in summer, and 08:30 in winter, when the script first waits until 09:30
- Check the API’s limits first: once a second for the 6.5 opening hours is 23,400 requests a day

fetch_prices.py

```python
import time
from datetime import datetime
from zoneinfo import ZoneInfo

new_york = ZoneInfo("America/New_York")

while datetime.now(new_york).strftime("%H:%M") < "09:30":
    time.sleep(1)

while datetime.now(new_york).strftime("%H:%M") < "16:00":
    # Get the prices from the API and save them
    time.sleep(1)
```

`time` measures time in seconds, and can wait. It comes with Python

`ZoneInfo` knows the time zones of the world, including their summer time. It comes with Python

New York’s time zone: UTC − 5 hours in winter, and UTC − 4 hours in summer

The time in New York, as text, e.g. `"08:30"` In winter the script starts at 08:30 New York time, and waits here until 09:30

Waits one second, and then checks the time again

Repeats the indented lines until 16:00 in New York. Holidays are not checked If the script stops early, e.g. on an error, cron only starts it again the next day. Error handling in the loop, with `try` and `except`, can catch the error and keep the loop going

Here the script sends the request to the API, as in lecture 13, and saves the prices

Waits one second before the next round

crontab.txt

```bash
# Stock prices about once a second while the New York Stock Exchange is open, 09:30 to 16:00 New York time
30 13 * * 1-5 cd /root/dvbi/14-scheduling && /root/.local/bin/uv run fetch_prices.py >> fetch_prices.log 2>&1
```

## 22. Exercises

1. Remove all your active cron jobs, and delete the files `increment_one.log` and `data/count.txt` in `14-scheduling`
2. Change the job in `crontab.txt` so that `increment_one.py` runs every minute, but only on today’s day of the week
If today is a Thursday, day 4 of the week (Sunday is 0):
```bash
* * * * 4 cd /root/dvbi/14-scheduling && /root/.local/bin/uv run increment_one.py >> increment_one.log 2>&1
```
Install the file, and check the log after a few minutes
3. Add a second job to `crontab.txt` that runs `increment_one.py` at 04:00 Danish winter time, but only on the 15th of each month
04:00 Danish winter time is 03:00 UTC:
```bash
0 3 15 * * cd /root/dvbi/14-scheduling && /root/.local/bin/uv run increment_one.py >> increment_one.log 2>&1
```
Install the file
4. Remove all active jobs, and check with `crontab -l` that none are left. Open `increment_one.log` and inspect its content. Then install `crontab.txt` again, and check that your jobs are active. Finally, remove all active jobs

## Interactive widgets (JS-rendered; text not extractable statically)

**widget1:** The quiz after the slide "Cron schedule examples II" of "Scheduling jobs.qmd" (lecture 14). The slide shows this page in an iframe, and the iframe's name says which exercise to show: schedules drag each cron schedule onto when it runs (seven schedules, six descriptions: one is left over) Opened on its own, the page shows the exercise named after # in the address (exercises.html#schedules). Everything is checked in the browser, so the page works without a server or internet, also when the deck is packed into one file (make-single-file.ps1 turns the iframe into a data: address; the name stays). The schedules come in near-miss pairs: */20 and 20 in the minute field, 8,16 and 8-16 in the hour field, 1-5 and 1,5 in the day-of-week field; the one left over has 1-5 in the day-of-month field. On 2026-11-19 crontab (cron 3.0pl1, Ubuntu 24.04) accepted all seven, and croniter gave the run times that the descriptions and the feedback state (e.g. 0 8-16 * * *: 9 runs a day, 08:00 to 16:00; 45 7 1-5 * *: also on a Saturday the 5th). Built on the exercises of SQL in practice III and IV (widgets/exercises.html there): the same look, chips, slots and buttons (drag with a mouse or a finger, or click a chip and then the place where it goes).
