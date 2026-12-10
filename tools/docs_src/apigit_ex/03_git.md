# 3 · Git (exercises 8–9)

Git is already set up on the droplet (your name, `init.defaultBranch main`, `pull.rebase false`: check with `git config --list`). Use the terminal for the commands; try the same thing with Positron's Source Control buttons afterwards.

## Exercise 8: commits and .gitignore (15 min)

`uv init` made `/root/ex/ex-api` a repository in exercise 1, but nothing is committed yet.

- a) Run `git status`. Which files would go to Git now? Which one must **not**, and why?
- b) Fix `.gitignore` so that file is ignored, with a comment line. Check `git status` again.
- c) Stage everything and make the first commit with a message that says what the project does. Check `git log --oneline` and list the committed files with `git ls-files`.
- d) An accident: create `secret.txt` with the line `password=hunter2`, stage and commit it. Now stop tracking it without deleting the file, make sure it can't be committed again, and commit that. Is the password gone from the history? What would you have to do in real life?

## Exercise 9: a remote, a teammate, a refused push, a conflict (25 min)

Instead of GitHub, the remote is a *bare repository* on the droplet: a repository without a working folder, which only receives pushes, exactly like the copy on GitHub. Your teammate Bob works in his own clone.

- a) Create the remote: `git init --bare /root/ex/ex-remote.git`. In `/root/ex/ex-api`, add it as the remote `origin` and push `main` so that later pushes and pulls know where to go. Check with `git remote -v`.
- b) Bob clones the remote into `/root/ex/ex-bob`. In his folder, give him his own name for this repository only: `git config user.name "Bob (teammate)"` and `git config user.email "bob@example.com"` (no `--global`). Which files does Bob get? Is `.env` there, and why not? What would Bob have to do before `fetch_fib.py` works?
- c) Bob changes the loop in `fetch_fib.py` to `for n in [1, 2, 3, 4, 5, 6, 7, 8]:`, commits and pushes.
- d) You (in `ex-api`, without pulling first) change the same line to `for n in range(1, 16):`, commit and push. What does Git say, and why?
- e) Pull. What happens? Show the file around the conflict, and explain every marker. Try to run the script: what happens?
- f) The team agrees: **n from 1 to 12**. Resolve the conflict accordingly, check that no markers are left, commit and push.
- g) Show `git log --oneline --graph --all`. Then let Bob pull: does he have the agreed line now? Show `git log --format='%h %an %s'` in Bob's folder: who made which commit?
