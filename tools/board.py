"""Read the Phase 0 work queue. No Git operations, proof checks or score writes."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARD = {"id", "title", "goal", "needs", "work", "evidence"}
SUB = {"id", "context", "state", "commit", "summary", "checks", "artifacts",
       "limitations", "cost"}
REVIEW = {"id", "submission", "decision", "reason"}
STOP = "Stop. Write or review the Phase 0 report and wait for the owner."


def check(ok, message):
    if not ok:
        raise ValueError(message)


def text(value):
    return type(value) is str and bool(value.strip())


def unique(pairs):
    obj = dict(pairs)
    check(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def read(path):
    raw = path.read_bytes()
    check(len(raw) <= 200_000, f"{path.name} too large")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique)


def fingerprint(obj):
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(raw.encode("ascii")).hexdigest()


def exact(obj, keys, name):
    check(type(obj) is dict and obj.keys() == keys, f"invalid fields in {name}")


def cards(board):
    exact(board, {"schema", "phase", "ticket", "owner_gate", "contracts"}, "board")
    check(board["schema"] == "rattle-svm.board.v1" and type(board["phase"]) is int
          and board["phase"] == 0 and board["ticket"] == "phase0-feasibility"
          and text(board["owner_gate"]), "unexpected board version or scope")
    rows = board["contracts"]
    check(type(rows) is list and rows, "empty board")
    known = set()
    for card in rows:
        exact(card, CARD, "contract")
        check(all(text(card[k]) for k in CARD - {"needs"}), "blank contract field")
        key, needs = card["id"], card["needs"]
        check(re.fullmatch("P0-[0-9]{2}", key) and key not in known, "invalid contract ID")
        check(type(needs) is list and all(text(i) and i in known for i in needs)
              and len(needs) == len(set(needs)), f"{key} needs prior unique contracts")
        known.add(key)
    check(rows[-1]["id"] == "P0-09", "missing final owner gate")
    return rows


def records(folder, known, keys):
    result = {}
    if folder.exists():
        check(folder.is_dir(), f"invalid {folder.name} directory")
        for path in sorted(folder.iterdir()):
            if path.name == "README.md":
                continue
            check(path.name in {k + ".json" for k in known},
                  f"unexpected file in {folder.name}: {path.name}")
            item = read(path)
            exact(item, keys, path.name)
            check(item["id"] == path.stem, f"record ID mismatch in {path.name}")
            result[path.stem] = item
    return result


def validate_record(sub, review):
    if sub is not None:
        check(all(text(sub[k]) for k in SUB - {"checks", "artifacts"}), "blank submission")
        check(sub["state"] in ("submitted", "blocked", "stop"), "invalid worker state")
        check(re.fullmatch("[0-9a-f]{40}", sub["commit"]), "expected full tested Git SHA")
        check(re.fullmatch("[0-9a-f]{64}", sub["context"]), "invalid context")
        for key in ("checks", "artifacts"):
            items = sub[key]
            check(type(items) is list and items and all(map(text, items)), f"missing {key}")
    if review is not None:
        check(sub is not None, "review without submission")
        check(text(review["reason"]) and text(review["submission"])
              and re.fullmatch("[0-9a-f]{64}", review["submission"]), "incomplete review")
        check(review["decision"] in ("accepted", "changes", "hold"), "unknown decision")


def evaluate(root=ROOT):
    base = root / "board"
    board = read(base / "contracts.json")
    ordered = cards(board)
    known = {c["id"] for c in ordered}
    subs = records(base / "submissions", known, SUB)
    reviews = records(base / "reviews", known, REVIEW)
    pins = (root / "PINS").read_text(encoding="utf-8")
    check(pins.strip(), "empty PINS")
    rows, stop = {}, (root / "notes/phase0-report.md").exists()
    for card in ordered:
        key = card["id"]
        sub, rev = subs.get(key), reviews.get(key)
        validate_record(sub, rev)
        parents = [rows[k] for k in card["needs"]]
        ready = all(p["state"] in {"submitted", "accepted"} for p in parents)
        ctx = fingerprint([board["schema"], board["owner_gate"], pins, card,
                           [p["submission"] for p in parents]])
        ident = fingerprint(sub) if sub else None
        decision = rev["decision"] if rev and rev["submission"] == ident else None
        if (sub and sub["state"] == "stop") or (rev and rev["decision"] == "hold"):
            stop = True
        if rev and rev["decision"] == "hold":
            state = "hold"
            decision = "hold"
        elif not ready:
            state = "waiting"
        elif sub is None:
            state = "ready"
        elif sub["context"] != ctx:
            state = "stale"
        elif sub["state"] != "submitted":
            state = sub["state"]
        elif decision == "accepted" and all(p["state"] == "accepted" for p in parents):
            state = "accepted"
        else:
            state = decision if decision in ("hold", "changes") else "submitted"
        rows[key] = dict(card, state=state, context=ctx, submission=ident,
                         review=decision, feedback=rev["reason"] if decision else None)
    if "P0-09" in subs:
        stop = True
    choices = [k for k, r in rows.items() if r["state"] in ("ready", "changes", "stale")]
    queue = [k for k, r in rows.items() if r["state"] == "submitted" and not r["review"]]
    return {"phase": 0, "ticket": board["ticket"], "owner_gate": board["owner_gate"],
            "stop": stop, "next": None if stop or not choices else choices[0],
            "review_queue": queue, "contracts": list(rows.values())}


def template(row):
    return dict(id=row["id"], context=row["context"], state="submitted", commit="",
                summary="", checks=[], artifacts=[], limitations="", cost="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--json", action="store_true")
    mode.add_argument("--template", metavar="ID")
    args = parser.parse_args()
    try:
        report = evaluate()
        if args.template:
            row = next((c for c in report["contracts"] if c["id"] == args.template), None)
            check(row and not report["stop"] and row["state"] in
                  {"ready", "changes", "stale", "blocked"}, "contract unavailable")
            print(json.dumps(template(row), indent=2))
        elif args.json:
            print(json.dumps(report, indent=2))
        else:
            print("Phase 0 planning only |", report["ticket"])
            for row in report["contracts"]:
                print(f'{row["id"]}  {row["state"]:10}  {row["title"]}')
            print("Review queue:", ", ".join(report["review_queue"]) or "empty")
            print(STOP if report["stop"] else "Next: " + (report["next"] or "review blockers"))
        return 3 if report["stop"] else 0
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Board unavailable: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
