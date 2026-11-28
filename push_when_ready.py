#!/usr/bin/env python3
"""Wait for github.com/foxsys1/foxsys1 to exist, then push the profile repo.

The environment's fine-grained token can write to repos but not create them,
so the repo has to be made in the browser first. This polls for it, pushes
main, then tries to add the snake workflow (that path needs the `workflows`
scope, so it is attempted separately and reported, not assumed).
"""
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO = Path("/workspace/gh-profile")
WORKFLOW = Path("/workspace/gh-profile-extra/snake.yml")
TOKEN = re.search(r"x-access-token:([^@]+)@", Path("/workspace/portfolio/.git/config").read_text()).group(1)
OWNER = NAME = "foxsys1"


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def api(method, path, body=None):
    hdr = {"Authorization": f"token {TOKEN}", "Accept": "application/vnd.github+json", "User-Agent": "hermes"}
    data = json.dumps(body).encode() if body else None
    if data:
        hdr["Content-Type"] = "application/json"
    req = urllib.request.Request("https://api.github.com" + path, data=data, headers=hdr, method=method)
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, (json.load(r) if r.status != 204 else None)
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except Exception:
            return e.code, {}


def git(*args):
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
    log(f"  git {' '.join(args[:2])} exit={r.returncode} {r.stderr.strip()[:200]}")
    return r


def main() -> int:
    deadline = time.time() + 45 * 60
    log(f"waiting for {OWNER}/{NAME} …")
    while time.time() < deadline:
        if api("GET", f"/repos/{OWNER}/{NAME}")[0] == 200:
            log("repo exists")
            break
        time.sleep(20)
    else:
        log("timed out")
        return 1

    remote = f"https://x-access-token:{TOKEN}@github.com/{OWNER}/{NAME}.git"
    subprocess.run(["git", "-C", str(REPO), "remote", "remove", "origin"], capture_output=True)
    git("remote", "add", "origin", remote)
    git("push", "-u", "origin", "main")

    wf = REPO / ".github" / "workflows"
    wf.mkdir(parents=True, exist_ok=True)
    (wf / "snake.yml").write_bytes(WORKFLOW.read_bytes())
    git("add", ".github/workflows/snake.yml")
    git("commit", "-q", "-m", "Add the daily contribution-snake workflow")
    git("push", "origin", "main")

    status, info = api("GET", f"/repos/{OWNER}/{NAME}")
    log(f"repo: default_branch={info.get('default_branch')}")
    status, files = api("GET", f"/repos/{OWNER}/{NAME}/contents/")
    if status == 200:
        log("root: " + ", ".join(sorted(f["name"] for f in files)))
    log(f"workflow dispatch -> {api('POST', f'/repos/{OWNER}/{NAME}/actions/workflows/snake.yml/dispatches', {'ref': 'main'})[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
