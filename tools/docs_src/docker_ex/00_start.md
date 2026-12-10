# 0 · How to use these exercises

14 exercises, from basic to exam level. Each one has a goal, tasks, a check (what you should see) and a short tidy-up. The answers are in chapter 5, the full cleanup in chapter 6.

## Rules that keep the droplet light and the cleanup simple

- Every container, network, volume and image you create starts with **`ex-`** (exercise 14 uses the mock exam's own names; the cleanup knows them too).
- All files go in **`/root/ex`**. Nothing in `/root/dvbi` is touched; postgres, python and dash keep running.
- Do one exercise at a time and run its tidy-up line before you start the next one.
- Memory check whenever you like: `free -m` (column "available") and `docker stats --no-stream`.
- Work in the Positron window that's connected to `dvbi`, in its terminal (Terminal → New Terminal).
- Try first, use the cheatsheet second, look at the answers last. Write your commands down: at the exam you must hand them in.

## Start

```
mkdir -p /root/ex && cd /root/ex
free -m
docker ps
```

You should see the three course containers (python, dash, postgres) as Up.

## Time

| Exercises | Topic | Time |
|---|---|---|
| 1 | Theory warm-up (no computer) | 15 min |
| 2–5 | Containers, ports, storage, networks | 75 min |
| 6–8 | Images, build cache, fixing a Dockerfile | 75 min |
| 9–11 | Docker Compose, `.env`, compose mistakes | 75 min |
| 12–13 | A database container, error messages | 40 min |
| 14 | Mock exam Question 1, timed | 55 min |
