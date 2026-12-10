# Guide 1 · Programs and the project folder

Do this once per computer.

## §1 Install the programs

| | Windows | Mac |
|---|---|---|
| Positron | positron.posit.co → Download → Windows | same page → macOS .dmg → drag to Applications |
| DBeaver | dbeaver.io/download → Windows installer | same page → macOS .dmg |

## §2 Install uv

In a Positron terminal (Terminal → New Terminal):

| Windows | Mac |
|---|---|
| `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |

Then restart Positron and check with `uv --version`.

## §3 The project folder

The laptop needs a copy of the project folder (course material, cheatsheets): copy it with a USB stick, OneDrive or a private Git repository.
In Positron: File → Open Folder → the project folder. Then, in the terminal:

```
uv sync
```

Mac: if uv complains about the Python version, run `uv python pin 3.13` and then `uv sync` again.

## §4 Check

```
uv run "cheatsheets_and_exam_prep/0 Setup/check_env.py" --local
```

`--local` checks only this computer. Then continue with guide 2.

## §5 Problems

| The check says | Fix |
|---|---|
| uv installed: FAIL | Restart Positron (the PATH is only read at start); otherwise reinstall (§2) |
| project packages: WARN | Run with `uv run …`, not plain `python`; otherwise `uv sync` |
| Positron / DBeaver: WARN | Not found in the usual place. If it opens fine, ignore it |
