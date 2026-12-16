# 4 · Git

## Concepts (lecture 4)

- **Git**: a *distributed* version control system. It records changes to files as snapshots (*commits*), so you can go back to any version; every clone holds the whole history; several people can work on one project at the same time.
- **Repository**: the folder plus its hidden `.git` folder, where Git keeps all commits.
- **Working directory → staging area → local repository → remote repository**: you change files, *stage* the changes you want (`git add`), *commit* them to your local history (`git commit`), and *push* them to the shared copy, e.g. on GitHub (`git push`). `git pull` brings others' commits from the remote into your local branch.
- **Branch**: a separate line of commits, to work on a feature without touching `main`. **Merge**: join a branch into another.
- **Pull request** (GitHub, not Git itself): a request to merge one branch into another, where the changes can be compared and discussed first. Not the same as `git pull`, which brings remote changes into your local copy of the *same* branch.
- **Clone**: copy a remote repository, with its whole history, into a new folder on your machine. The copy is a full repository, linked to the original under the name `origin`, so you can pull and push.
- **Merge conflict**: Git can't combine two versions automatically because both changed the **same line(s)** (or one edited a file the other deleted). Changes to different lines or files merge automatically.

## Set up Git once per machine

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"   # or GitHub's noreply address
git config --global init.defaultBranch main
git config --global pull.rebase false              # pull = merge
git config --list                                  # check
ssh -T git@github.com                              # "Hi <user>! You've successfully …"
```

`pull.rebase false`: without it, a pull where both sides have new commits stops with *Need to specify how to reconcile divergent branches*.

## Everyday commands, with the Positron button

| Command | Does | Positron Source Control |
|---|---|---|
| `git clone <url>` | Copy a repository into a new folder in the current folder | ⋯ → Clone |
| `git clone <url> my_name` | … into the folder `my_name` | |
| `git init` | Make the current folder a repository | *Initialize Repository* |
| `git status` | What changed, what is staged, which branch | the Changes list |
| `git add file.py` / `git add .` | Stage one file / all changes | `+` / `+` on *Changes* |
| `git commit -m "message"` | Commit what is staged | message box + ✓ Commit |
| `git log --oneline` | The commits, newest first | ⋯ → (Git log), Timeline |
| `git diff` / `git diff --staged` | Changes not staged / staged | click a file under Changes |
| `git push` | Send your commits to the remote | ⋯ → Push, or Sync Changes |
| `git push -u origin main` | First push of a branch: also set where later pushes/pulls go | *Publish Branch* |
| `git pull` | Fetch + merge the remote's commits | ⋯ → Pull, or Sync Changes |
| `git remote -v` | Which remote(s), e.g. `origin` | ⋯ → Remote |
| `git remote add origin <url>` | Link to a remote | ⋯ → Remote → Add Remote |
| `git restore file.py` | Throw away unstaged changes to a file | ↶ Discard Changes |
| `git restore --staged file.py` | Unstage (keep the changes) | `−` |
| `git rm --cached file` | Stop tracking a file but keep it on disk (after adding it to `.gitignore`) | |

**Stuck in `git log` / `git diff`** (a `:` or `(END)` at the bottom, Ctrl+C does nothing)? That's the pager `less`: press **`q`** to quit. Space = next page, `b` = back, `/word` = search. Avoid it with `git --no-pager log --oneline --graph`, or limit it: `git log --oneline -n 10`.

Clone links: **HTTPS** (`https://github.com/user/repo.git`) works for public repositories without a key; **SSH** (`git@github.com:user/repo.git`) uses your SSH key, needed to push to your own repositories.

## Branches

```bash
git branch                  # list; * marks the current one
git switch -c feature       # create a branch and go to it (= git checkout -b)
git switch main             # go back
git merge feature           # merge feature into the branch you are on
git branch -d feature       # delete it after the merge
git push -u origin feature  # put the branch on GitHub (then: pull request on GitHub)
```

- If `main` got no new commits since the branch started, the merge is a *fast-forward*: `main` just moves up, no merge commit.
- Otherwise Git makes a *merge commit*, or stops with a conflict.

## Merge conflicts

What you see in the file:

```text
<<<<<<< HEAD
report_city = "Aarhus"
=======
report_city = "Odense"
>>>>>>> city-update
```

| Marker | Means |
|---|---|
| `<<<<<<< HEAD` | Start of the conflict. Below it: **your** version, the branch you are on (*Current Change*) |
| `=======` | Separates the two versions |
| `>>>>>>> city-update` (or a commit hash) | End of the conflict. Above it: the **incoming** version, from the branch being merged in or from GitHub on a pull (*Incoming Change*) |

Lines outside the markers are not in conflict: both sides agree on them.

Resolve:

1. Open the file. Decide line by line what is right: one side, the other, both, or a mix (read any comment that says what was agreed).
2. Delete the three marker lines and the wrong version. Positron offers *Accept Current / Incoming / Both Changes* above the conflict, but check the result.
3. Save. Check that no `<<<<<<<`, `=======`, `>>>>>>>` is left: `grep -n "<<<<<<<\|=======\|>>>>>>>" file.py` prints nothing.
4. `git add file.py` (Positron: `+`), then `git commit -m "Resolve the conflict in file.py"` (Positron: *Continue* / ✓ Commit).
5. `git push` if there is a remote.

A file that holds conflict markers is no longer valid Python: running it gives `SyntaxError`.

**Never `git commit -a` (or `-am`) during a conflict**: `-a` stages the file as it is, markers included, and the commit goes through without a warning (tested). Plain `git commit` without `git add` refuses with *Committing is not possible because you have unmerged files*.

Explaining a conflict, in words: *"The file contains a merge conflict: two branches changed the same lines, so Git could not merge them automatically. Between `<<<<<<< HEAD` and `=======` is the version of the current branch; between `=======` and `>>>>>>> <branch>` is the incoming version. Git leaves both and the markers in the file until someone chooses."*

**Conflict in a pull request on GitHub** ("Can't automatically merge"): *Resolve conflicts* → edit the file and remove the markers → *Mark as resolved* → *Commit merge* → *Merge pull request* → *Delete branch*.

## A refused push

```text
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to '…'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. … use 'git pull' before pushing again.
```

Someone pushed first. Fix: `git pull` → resolve any conflict → `git add` → `git commit` (the merge commit) → `git push`. Not a new clone. Good habit: pull before you start, and before you push.

## .gitignore

```text
# Secrets, such as passwords and API keys, stay on the droplet
.env
# Files that Python creates when it runs the code
__pycache__/
# Virtual environments
.venv
# Logs of the cron jobs
*.log
```

- A name (`.env`: that name in every folder), a folder (`__pycache__/`), a pattern (`*.log`). `.env` does not match `.env.example`, so the example file is committed.
- Ignored files go grey in Positron's Explorer and leave the Changes list.
- Already committed a secret? Add it to `.gitignore`, `git rm --cached .env`, commit. Older commits still contain it (also on GitHub), so change the password or key.
- Commit: code, `pyproject.toml`, `uv.lock`, `compose.yaml`, Dockerfiles, `crontab.txt`, `.gitignore`, `.env.example`. Ignore: `.env`, `.venv`, `__pycache__`, logs, big data files.

## Git error messages

| Message | Cause | Fix |
|---|---|---|
| `fatal: not a git repository (or any of the parent directories): .git` | You are not in a repository folder | `cd` into it (`ls -a` shows `.git`) |
| `fatal: destination path 'x' already exists and is not an empty directory` | Cloned twice into the same place | Clone elsewhere, or use the existing folder |
| `Author identity unknown … Please tell me who you are` | `user.name`/`user.email` not set | The two `git config --global` lines |
| `nothing to commit, working tree clean` | No changes, or nothing staged | Change/save the file; `git add` |
| `nothing added to commit but untracked files present` | Forgot `git add` | `git add <file>` |
| `! [rejected] … (fetch first)` | The remote has commits you don't have | `git pull`, resolve, commit, push |
| `CONFLICT (content): Merge conflict in x` / `Automatic merge failed` | Same lines changed on both sides | Resolve (above) |
| `error: Committing is not possible because you have unmerged files` | Committed before `git add` of the resolved file | Edit, `git add`, then commit |
| `fatal: Need to specify how to reconcile divergent branches` | `pull.rebase` not set | `git config --global pull.rebase false`, pull again |
| `Permission denied (publickey)` | GitHub doesn't know this machine's SSH key | Add the public key on GitHub; test `ssh -T git@github.com` |
| `fatal: repository '…' not found` | Typo in the URL, or a private repository over HTTPS | Copy the link from GitHub's *Code* button |
| `error: src refspec refs/heads/main does not match any` | Pushing before the first commit | Commit first |
| `warning: You appear to have cloned an empty repository.` | The remote has no commits yet | Fine: commit and push the first files |
