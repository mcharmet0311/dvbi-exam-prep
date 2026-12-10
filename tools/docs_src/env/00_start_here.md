# Guide 0 · Start here: checking the environment

Windows PC (study) and Mac laptop (exam). All work happens in **Positron**.

## §1 How it fits together

| From | To | Guide |
|---|---|---|
| Positron, terminal | the droplet via SSH (alias `dvbi`) | 2 |
| DBeaver | your own Postgres on the droplet (5432) and the course database | 3 |
| browser | the Dash app on the droplet (8050) | 4 |
| the droplet | GitHub (the droplet's own key) | 5 |
| the droplet or your computer | the course API `165.22.92.178:8080` | 6 |

## §2 Run the check

In Positron, open the project folder, then Terminal → New Terminal:

```
uv run "cheatsheets_and_exam_prep/0 Setup/check_env.py"
```

If uv is broken: `python "cheatsheets_and_exam_prep/0 Setup/check_env.py"` (Windows) or `python3 …` (Mac). The script only looks; it changes nothing.

- **PASS**: fine. **WARN**: works, but take a look. **FAIL**: broken.
- Each WARN or FAIL says where the fix is, for example `-> guide 2 §5`.
- Fix the FAILs **from the top**: later checks often fail only because an earlier one did.
- At the end, it lists the checks you must do by hand.

## §3 If something breaks during the exam

1. Run the check, and open the guide it points to.
2. Give it **at most 10 minutes**.
3. Still broken? Take a screenshot of the error, write down your commands and code **without running them**, and go on. Correct commands that you couldn't run still earn points.

The Wi-Fi blocks the droplet? Use your **phone hotspot**.

## §4 Exam-day checklist (Mac)

- [ ] The check gives 0 FAIL
- [ ] Positron opens `/root` on the droplet; DBeaver connects to your Postgres
- [ ] The DigitalOcean, GitHub and course-database logins are at hand (not in plain text in your notes)
- [ ] Phone hotspot ready, charger plugged in, notifications off
- [ ] Hand-in document open; screenshots tested: Cmd+Shift+4 (Mac), Win+Shift+S (Windows)
