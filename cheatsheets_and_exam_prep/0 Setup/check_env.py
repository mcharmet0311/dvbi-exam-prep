"""Exam environment checker: Windows PC and macOS laptop.

Checks everything the exam needs, from this computer to the droplet and the course services,
and points to the fix in "Environment guide.docx" for each problem (the "-> guide N §M" references).

Run from the project root:
    uv run "cheatsheets_and_exam_prep/0 Setup/check_env.py"
If uv itself is broken, plain Python works too (stdlib only):
    Windows:  python  "cheatsheets_and_exam_prep\\0 Setup\\check_env.py"
    macOS:    python3 "cheatsheets_and_exam_prep/0 Setup/check_env.py"

Options:
    --host dvbi        SSH alias of the droplet in ~/.ssh/config (default: dvbi)
    --ip 1.2.3.4       droplet IP, if the SSH config can't be read
    --local            only the checks on this computer (no network, no SSH)
    --no-droplet       skip the checks that log in to the droplet

The script only reads: it changes nothing on this computer or on the droplet.
"""
from __future__ import annotations

import argparse
import os
import platform
import re
import shutil
import socket
import stat
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

COURSE_API = "http://165.22.92.178:8080/"
COURSE_PG = ("159.223.30.236", 6432)  # externally hosted course Postgres (dvdrental)
KEY_NAME = "id_ed25519_dvbi"           # name used in the course's Droplet and SSH setup guide
IS_WIN = platform.system() == "Windows"
IS_MAC = platform.system() == "Darwin"

# ---------------------------------------------------------------- output ----
if IS_WIN:
    os.system("")  # switches on ANSI colours in the Windows console
COL = {"PASS": "\033[32m", "WARN": "\033[33m", "FAIL": "\033[31m", "INFO": "\033[36m"}
RESET, BOLD = "\033[0m", "\033[1m"
results: list[tuple[str, str]] = []


def report(status: str, check: str, detail: str = "", guide: str = "") -> None:
    results.append((status, check))
    ref = f"  ->  guide {guide.replace('.', ' §')}" if guide and status in ("FAIL", "WARN") else ""
    print(f"  {COL[status]}{status:4}{RESET}  {check}{(': ' + detail) if detail else ''}{ref}")


def section(title: str) -> None:
    print(f"\n{BOLD}{title}{RESET}")


# ----------------------------------------------------------- helpers -------
def run(cmd: list[str], timeout: int = 20, stdin: str | None = None) -> tuple[int, str]:
    try:
        # bytes, not text: in text mode Windows would send \r\n, which bash on the droplet rejects
        p = subprocess.run(cmd, capture_output=True, timeout=timeout,
                           input=stdin.replace("\r\n", "\n").encode() if stdin is not None else None)
        out = (p.stdout + p.stderr).decode("utf-8", errors="replace").replace("\r\n", "\n")
        return p.returncode, out.strip()
    except FileNotFoundError:
        return 127, "not found"
    except subprocess.TimeoutExpired:
        return 124, f"timed out after {timeout}s"


def tcp_open(host: str, port: int, timeout: float = 5) -> tuple[bool, str]:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True, "open"
    except socket.timeout:
        return False, "timed out (blocked, or the machine is off)"
    except ConnectionRefusedError:
        return False, "refused (machine is up, but nothing listens on that port)"
    except OSError as e:
        return False, str(e)


def parse_ssh_config(alias: str) -> dict[str, str] | None:
    cfg = Path.home() / ".ssh" / "config"
    if not cfg.exists():
        return None
    block, found = {}, False
    for raw in cfg.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = re.split(r"[\s=]+", line, maxsplit=1)
        key, val = parts[0].lower(), (parts[1].strip() if len(parts) > 1 else "")
        if key == "host":
            if found:
                break
            found = alias in val.split()
        elif found:
            block[key] = val
    return block if found else {}


# ------------------------------------------------------------- checks ------
def check_local(alias: str) -> dict[str, str]:
    section("1. This computer")
    print(f"  {COL['INFO']}INFO{RESET}  {platform.system()} {platform.release()}, Python {platform.python_version()}")

    # uv and the project packages
    code, out = run(["uv", "--version"])
    report("PASS" if code == 0 else "FAIL", "uv installed", out if code == 0 else "uv not on PATH", "1.5")
    missing = []
    for mod in ("pandas", "plotly", "dash", "dash_bootstrap_components", "requests"):
        try:
            __import__(mod)
        except ImportError:
            missing.append(mod)
    if missing:
        report("WARN", "project packages", f"missing {', '.join(missing)} (run via 'uv run', or 'uv sync')", "1.5")
    else:
        report("PASS", "project packages", "pandas, plotly, dash, dbc, requests")

    # SSH client
    code, out = run(["ssh", "-V"])
    report("PASS" if code == 0 else "FAIL", "OpenSSH client", out.splitlines()[0] if code == 0 else "ssh not found", "2.5")

    # key pair
    ssh_dir = Path.home() / ".ssh"
    key = ssh_dir / KEY_NAME
    cfg = parse_ssh_config(alias)
    if cfg and cfg.get("identityfile"):
        key = Path(os.path.expanduser(cfg["identityfile"].strip('"')))
    if key.exists() and key.with_name(key.name + ".pub").exists():
        report("PASS", "SSH key pair", str(key))
        if not IS_WIN:
            mode = stat.S_IMODE(key.stat().st_mode)
            if mode & 0o077:
                report("FAIL", "private key permissions", f"{oct(mode)} is too open (needs 600)", "2.5")
    else:
        report("FAIL", "SSH key pair", f"{key} (or its .pub) is missing", "2.1")

    # SSH config
    info: dict[str, str] = {}
    if cfg is None:
        hint = " (found config.txt: Windows added an extension)" if (ssh_dir / "config.txt").exists() else ""
        report("FAIL", "SSH config", f"{ssh_dir / 'config'} does not exist{hint}", "2.3")
    elif not cfg:
        text = (ssh_dir / "config").read_text(encoding="utf-8", errors="ignore")
        if re.search(rf"^\s*Host\s+{re.escape(alias)}\b.*HostName", text, re.I | re.M):
            report("FAIL", "SSH config", "everything is on ONE line: each setting needs its own line", "2.3")
        else:
            report("FAIL", "SSH config", f"no 'Host {alias}' block in {ssh_dir / 'config'}", "2.3")
    else:
        info = cfg
        ok = "hostname" in cfg and cfg.get("user") == "root"
        report("PASS" if ok else "WARN", f"SSH config 'Host {alias}'",
               f"HostName {cfg.get('hostname', '?')}, User {cfg.get('user', '?')}", "2.3")

    # desktop apps (best effort: they may be installed somewhere else)
    def find_app(names: list[str]) -> str | None:
        for n in names:
            p = Path(os.path.expandvars(os.path.expanduser(n)))
            if p.exists():
                return str(p)
        return None

    if IS_WIN:
        positron = find_app([r"%LOCALAPPDATA%\Programs\Positron\Positron.exe", r"%ProgramFiles%\Positron\Positron.exe"])
        dbeaver = find_app([r"%ProgramFiles%\DBeaver\dbeaver.exe", r"%LOCALAPPDATA%\DBeaver\dbeaver.exe",
                            r"%LOCALAPPDATA%\Programs\DBeaver\dbeaver.exe"]) or shutil.which("dbeaver")
    else:
        positron = find_app(["/Applications/Positron.app", "~/Applications/Positron.app"])
        dbeaver = find_app(["/Applications/DBeaver.app", "~/Applications/DBeaver.app"])
    report("PASS" if positron else "WARN", "Positron installed", positron or "not found in the usual places", "1.1")
    report("PASS" if dbeaver else "WARN", "DBeaver installed", dbeaver or "not found in the usual places", "1.1")
    return info


def check_network(ip: str | None) -> None:
    section("2. Network from this computer")
    if ip:
        ok, msg = tcp_open(ip, 22)
        report("PASS" if ok else "FAIL", f"droplet SSH port {ip}:22", msg, "2.5")
        ok, msg = tcp_open(ip, 5432)
        report("PASS" if ok else "WARN", f"droplet Postgres {ip}:5432 (DBeaver)", msg, "3.4")
        ok, msg = tcp_open(ip, 8050)
        report("PASS" if ok else "WARN", f"droplet Dash app {ip}:8050", msg, "4.3")
    else:
        report("FAIL", "droplet IP", "unknown: fix the SSH config first, or pass --ip", "2.3")
    try:
        with urllib.request.urlopen(COURSE_API, timeout=8) as r:
            report("PASS", "course API", f"answered HTTP {r.status}")
    except urllib.error.HTTPError as e:  # any HTTP answer means the server is up
        report("PASS", "course API", f"answered HTTP {e.code} (server is up)")
    except Exception as e:
        report("WARN", "course API", f"no answer: {e}", "6.3")
    ok, msg = tcp_open(*COURSE_PG)
    report("PASS" if ok else "WARN", f"course Postgres {COURSE_PG[0]}:{COURSE_PG[1]}", msg, "3.4")
    ok, msg = tcp_open("github.com", 443)
    report("PASS" if ok else "WARN", "github.com", msg, "5.4")


REMOTE = r"""
export PATH="$HOME/.local/bin:$PATH"
echo "HOST=$(hostname)"
echo "DOCKER=$(docker info --format '{{.ServerVersion}}' 2>/dev/null || echo NO)"
echo "COMPOSE=$(docker compose version --short 2>/dev/null || echo NO)"
docker ps -a --format 'CONTAINER={{.Names}}|{{.State}}|{{.Status}}' 2>/dev/null
echo "NETWORKS=$(docker network ls --format '{{.Name}}' 2>/dev/null | tr '\n' ' ')"
echo "DISK=$(df -P / | awk 'NR==2{print $5}')"
echo "MEM=$(free -m | awk '/Mem:/{print $7"/"$2}')"
echo "UV=$(uv --version 2>/dev/null || echo NO)"
echo "GITNAME=$(git config --global user.name >/dev/null && echo SET || echo NO)"
echo "GITHUB=$(ssh -T -o BatchMode=yes -o ConnectTimeout=8 git@github.com </dev/null 2>&1 | tail -1)"
echo "API=$(curl -s -o /dev/null -m 8 -w '%{http_code}' http://165.22.92.178:8080/ 2>/dev/null)"
echo "DVBI=$(test -f /root/dvbi/compose.yaml && echo YES || echo NO)"
echo "PGENV=$(test -f /root/dvbi/postgres/.env && echo YES || echo NO)"
"""


def check_droplet(alias: str) -> None:
    section(f"3. Droplet (via 'ssh {alias}')")
    code, out = run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", alias, "bash -s"],
                    timeout=60, stdin=REMOTE.replace("\r\n", "\n"))
    if code != 0 and "HOST=" not in out:
        low = out.lower()
        if "permission denied" in low:
            why, ref = "Permission denied (publickey): the droplet doesn't know this computer's key", "2.5"
        elif "host key verification failed" in low or "identification has changed" in low:
            why, ref = "host key problem (first connection, or the droplet was rebuilt)", "2.5"
        elif "could not resolve" in low:
            why, ref = f"'{alias}' is unknown: the SSH config is missing or has a typo", "2.3"
        elif "timed out" in low:
            why, ref = "timed out: the droplet is off, the IP has changed, or the network blocks port 22", "2.5"
        else:
            why, ref = out.splitlines()[-1] if out else f"exit code {code}", "2.5"
        report("FAIL", "SSH login without a password", why, ref)
        print(f"  {COL['INFO']}INFO{RESET}  skipping the droplet checks: they need a working SSH login")
        return

    vals: dict[str, str] = {}
    containers = []
    for line in out.splitlines():
        k, _, v = line.partition("=")
        if k == "CONTAINER":
            containers.append(v.split("|"))
        elif k:
            vals[k] = v.strip()
    report("PASS", "SSH login without a password", f"host {vals.get('HOST', '?')}")

    d = vals.get("DOCKER", "NO")
    report("PASS" if d != "NO" else "FAIL", "Docker daemon running", f"Docker {d}" if d != "NO" else "docker info failed", "4.4")
    c = vals.get("COMPOSE", "NO")
    report("PASS" if c != "NO" else "FAIL", "Docker Compose", c, "4.4")
    report("PASS" if vals.get("DVBI") == "YES" else "WARN", "course project /root/dvbi/compose.yaml",
           "found" if vals.get("DVBI") == "YES" else "not found (another folder?)", "4.2")
    report("PASS" if vals.get("PGENV") == "YES" else "WARN", "postgres/.env present",
           "found" if vals.get("PGENV") == "YES" else "not found in /root/dvbi/postgres", "3.2")

    if containers:
        for name, state, status in containers:
            if name in ("postgres", "python", "dash"):
                report("PASS" if state == "running" else "WARN", f"container {name}", status, "4.2")
        others = [n for n, *_ in containers if n not in ("postgres", "python", "dash")]
        if others:
            print(f"  {COL['INFO']}INFO{RESET}  other containers: {', '.join(others)}")
        if not any(n in ("postgres", "python", "dash") for n, *_ in containers):
            report("WARN", "course containers", "none named postgres/python/dash", "4.2")
    else:
        report("WARN", "containers", "there are no containers at all", "4.2")
    print(f"  {COL['INFO']}INFO{RESET}  networks: {vals.get('NETWORKS', '?')}")

    disk = int(re.sub(r"\D", "", vals.get("DISK", "0")) or 0)
    report("PASS" if disk < 85 else ("WARN" if disk < 95 else "FAIL"), "disk usage on /", f"{disk}% used", "4.5")
    mem = vals.get("MEM", "?/?")
    try:
        avail, total = (int(x) for x in mem.split("/"))
        report("PASS" if avail > 300 else "WARN", "memory available", f"{avail} of {total} MB", "4.5")
    except ValueError:
        pass

    uv = vals.get("UV", "NO")
    report("PASS" if uv != "NO" else "WARN", "uv on the droplet", uv if uv != "NO" else "not found", "6.2")
    report("PASS" if vals.get("GITNAME") == "SET" else "WARN", "git user.name set on the droplet",
           "set" if vals.get("GITNAME") == "SET" else "missing", "5.4")
    gh = vals.get("GITHUB", "")
    if "successfully authenticated" in gh:
        user = re.search(r"Hi ([^!]+)!", gh)
        report("PASS", "droplet -> GitHub SSH key", f"authenticated as {user.group(1) if user else '?'}")
    else:
        report("FAIL", "droplet -> GitHub SSH key", gh or "no answer", "5.4")
    api = vals.get("API", "000")
    report("PASS" if api not in ("", "000") else "WARN", "droplet -> course API", f"HTTP {api}" if api not in ("", "000") else "no answer", "6.3")


MANUAL = [
    ("Positron: Ctrl/Cmd+Shift+P > 'Remote-SSH: Connect to Host' > dvbi opens /root", "2.4"),
    ("Positron (remote window): a terminal opens on root@<droplet>", "2.4"),
    ("DBeaver: your own Postgres (droplet IP, port 5432, user postgres) > Test Connection", "3.1"),
    ("DBeaver: dvdrental (159.223.30.236:6432, your course login) > SELECT * FROM actor;", "3.3"),
    ("Browser: http://<droplet-ip>:8050 shows the course Dash app", "4.3"),
    ("Screenshots: Windows Win+Shift+S  |  macOS Cmd+Shift+4 (Cmd+Shift+5 for options)", "0.4"),
    ("Logins at hand: DigitalOcean, GitHub, course DB credentials (NOT stored in plain text in your notes)", "0.4"),
]


def main() -> int:
    ap = argparse.ArgumentParser(description="Check the exam environment.")
    ap.add_argument("--host", default="dvbi")
    ap.add_argument("--ip")
    ap.add_argument("--local", action="store_true")
    ap.add_argument("--no-droplet", action="store_true")
    a = ap.parse_args()

    print(f"{BOLD}Exam environment check{RESET}  (fixes: cheatsheets_and_exam_prep/0 Setup/Environment guide.docx)")
    info = check_local(a.host)
    ip = a.ip or info.get("hostname")
    if not a.local:
        check_network(ip)
        if not a.no_droplet:
            check_droplet(a.host)

    section("4. Check by hand (the script can't see these)")
    for text, ref in MANUAL:
        print(f"  [ ]   {text}  (guide {ref.replace('.', ' §')})")

    fails = sum(s == "FAIL" for s, _ in results)
    warns = sum(s == "WARN" for s, _ in results)
    passes = sum(s == "PASS" for s, _ in results)
    colour = COL["FAIL"] if fails else (COL["WARN"] if warns else COL["PASS"])
    print(f"\n{colour}{BOLD}{passes} passed, {warns} warnings, {fails} failed{RESET}")
    if fails:
        print("Fix the FAILs from the top: later checks often fail only because of an earlier one.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
