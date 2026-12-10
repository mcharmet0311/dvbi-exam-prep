# Guide 6 · Course API and uv on the droplet

## §1 Test the course API

```
curl -i http://165.22.92.178:8080/
```

Any HTTP answer (even `404 Not Found`) means the server is up. Endpoints need their own path and the `authorization` header.

## §2 uv on the droplet

```
uv --version
cd /root/<project>
uv sync                      # cloned project with pyproject.toml
uv init                      # new project
uv add requests pandas python-dotenv
uv run script.py
```

In Positron, choose the interpreter: Ctrl/Cmd+Shift+P → "Python: Select Interpreter" → `.venv`.

## §3 Problems

| Error | Fix |
|---|---|
| No answer from the API | The teacher's server is down: take a screenshot, write the code anyway, and go on |
| `401` / `403` | Wrong `authorization` header: copy it character for character from the assignment (it can differ per endpoint) |
| `400` / `422` | Wrong parameter name or body: `params=` is the query string, `json=` is the body |
| `uv: command not found` | `source $HOME/.local/bin/env`, or reinstall: `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| `ModuleNotFoundError` with `uv run` | `uv add <package>` in the project folder |
