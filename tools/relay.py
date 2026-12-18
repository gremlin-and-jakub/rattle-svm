"""Read public GitHub metadata into a private Ubuntu inbox. No Git or agent calls."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import urllib.request
from http.client import HTTPException

PROJECT = "veryvanya/rattle-svm"
REPOS = (PROJECT, "aeyakovenko/svm-antt", "aeyakovenko/percolator-rattle")
THREAD = PROJECT + "/issues/2"
ROOT = Path.home() / ".local/state/rattle-svm"
MAX_AGE = 30 * 60


def get(path):
    request = urllib.request.Request(
        "https://api.github.com/repos/" + path,
        headers={"User-Agent": "rattle-svm-handoff", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(request, timeout=12) as response:
        data = response.read(262145)
    if len(data) > 262144:
        raise ValueError("oversize GitHub response")
    return json.loads(data)


def read_source(key, fetch):
    if key == THREAD:
        data = fetch(key)
        stamp = data["updated_at"]
        count = data["comments"]
        if (data.get("number") != 2 or "pull_request" in data
                or data["state"] not in ("open", "closed")
                or type(count) is not int or count < 0
                or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", stamp)):
            raise ValueError("unexpected handoff metadata")
        return {"updated_at": stamp, "comments": count, "state": data["state"]}
    ref = fetch(key + "/git/ref/heads/main")
    obj = ref["object"]
    if (ref["ref"] != "refs/heads/main" or obj["type"] != "commit"
            or not re.fullmatch("[0-9a-f]{40}", obj["sha"])):
        raise ValueError("unexpected branch ref")
    return obj["sha"]


def save(path, payload):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(f.name, path)


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def poll(root, fetch=get):
    # Keep good observations on partial outages. Never acknowledge from cron.
    current = load(root / "poll.json").get("seen", {})
    errors = []
    for key in (*REPOS, THREAD):
        try:
            current[key] = read_source(key, fetch)
        except (OSError, HTTPException, ValueError, KeyError, TypeError, RecursionError):
            errors.append(key)
    save(root / "poll.json", {"seen": current, "errors": errors, "at": int(time.time())})


def status(root):
    state = load(root / "poll.json")
    seen = state.get("seen", {})
    ack = load(root / "ack.json")
    age = int(time.time()) - state.get("at", 0)
    issues = state.get("errors", [])
    fresh = 0 <= age <= MAX_AGE and not issues and len(seen) == len(REPOS) + 1
    token = hashlib.sha256(json.dumps(seen, sort_keys=True).encode()).hexdigest()
    return {"fresh": fresh, "failed": issues, "last_poll_unix": state.get("at"),
            "handoff": "https://github.com/" + THREAD,
            "pending": {k: {"from": ack.get(k), "to": v} for k, v in seen.items()
                        if ack.get(k) != v},
            "snapshot": token if fresh else None, "observed": seen}


def acknowledge(root, token):
    report = status(root)
    if not token or token != report["snapshot"]:
        raise ValueError("stale, failed or changed poll; inspect --status again")
    # A concurrent newer poll still differs from this exact snapshot.
    save(root / "ack.json", report["observed"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--poll", action="store_true", help="fetch and save metadata only")
    group.add_argument("--status", action="store_true", help="show pending changes locally")
    group.add_argument("--ack", metavar="SNAPSHOT", help="mark a reviewed snapshot seen locally")
    args = parser.parse_args()
    os.umask(0o077)
    try:
        if args.poll:
            poll(ROOT)
        elif args.ack is not None:
            acknowledge(ROOT, args.ack)
        report = status(ROOT)
        if args.status:
            print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["fresh"] else 2
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print("Handoff unavailable:", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
