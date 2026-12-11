# 5 · Cleanup

Everything happened in `ex_dash/` on your own computer: nothing on the droplet, no packages added. If you committed `ex_dash/`, it is in the repository too: keeping it there as an exam reference is fine, and then no cleanup is needed at all.

## Keep first

Your `app.py` from exercises 5–7 is a tested example of a complete Part A. Keep a copy next to the cheatsheet's template, e.g.:

```powershell
Copy-Item ex_dash\app.py "$HOME\Documents\fithub_app.py"
```

(Mac: `cp ex_dash/app.py ~/Documents/fithub_app.py`)

## Stop and delete

1. Stop every app still running: Ctrl+C in each terminal where `uv run python …` runs (ports 8050 and 8051).
2. Delete the folder, from the project folder:

```powershell
Remove-Item -Recurse -Force ex_dash
```

(Mac: `rm -rf ex_dash`)

3. Check: `git status` shows no `ex_dash`, and the data is still in `cheatsheets_and_exam_prep/Q4 Dash dashboard/exercise_data/` for another round.
