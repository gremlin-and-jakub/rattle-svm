"""Compare a proposed Phase 0 observation with a frozen, external expectation.

Offline policy example only. This does not authenticate records, run code,
inspect binaries, check proofs, update scores or authorize a release.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SCHEMA = "rattle-svm.shadow.v1"
AXIOMS = {"Prim.Axiom.lem", "Prim.Axiom.ac", "ml.Base.Choice.eps"}
IDENTITY = {"source", "pins", "claim", "suite", "binary"}
REQUIRED = {"outcome", "r0", "cu", "registers", "memory"}
OPTIONAL = {"pc", "frames"}
COMMON = {"schema", "permitted", "cases"} | IDENTITY
OBSERVED = {"executed", "clean", "full_check", "project_assumptions", "used"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def exact(obj, keys, where):
    require(type(obj) is dict and keys == obj.keys(), f"wrong fields in {where}")


def digest(value):
    require(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value),
            "expected a lowercase SHA-256 digest")
    return value


def names(items):
    require(type(items) is list and all(type(x) is str for x in items),
            "missing or invalid dependency list")
    require(len(items) == len(set(items)), "duplicate dependency")
    return set(items)


def index_cases(items):
    require(type(items) is list and items, "no cases")
    result = {}
    for item in items:
        exact(item, {"id", "fields"}, "case")
        key = digest(item["id"])
        require(key not in result, "duplicate case")
        fields = item["fields"]
        require(type(fields) is dict and REQUIRED <= fields.keys() <= REQUIRED | OPTIONAL,
                "missing required or unknown observation")
        result[key] = {k: digest(v) for k, v in fields.items()}
    return result


def compare(policy, observed):
    exact(policy, COMMON, "policy")
    exact(observed, COMMON | OBSERVED, "run")
    require(policy["schema"] == observed["schema"] == SCHEMA, "unknown schema")
    for key in sorted(IDENTITY):
        require(digest(policy[key]) == digest(observed[key]), f"changed {key}")
    require(digest(observed["executed"]) == observed["binary"], "wrong executable")
    require(observed["clean"] is True and observed["full_check"] is True,
            "missing clean full check")
    require(observed["project_assumptions"] == [], "unexpected project assumptions")
    allowed = names(policy["permitted"])
    require(allowed <= AXIOMS and names(observed["permitted"]) == allowed,
            "changed or unknown axiom allowance")
    require(names(observed["used"]) <= allowed, "undeclared dependency")
    expected = index_cases(policy["cases"])
    actual = index_cases(observed["cases"])
    require(expected.keys() == actual.keys(), "different case population")
    differences = []
    for key in sorted(expected):
        require(expected[key].keys() == actual[key].keys(), "changed observation mask")
        for field in sorted(expected[key]):
            if expected[key][field] != actual[key][field]:
                differences.append({"id": key, "field": field})
    return {"status": "mismatch" if differences else "shadow_match",
            "cases": len(expected), "differences": differences}


def unique_object(pairs):
    result = {}
    for name, value in pairs:
        require(name not in result, "duplicate JSON key")
        result[name] = value
    return result


def read(path):
    with path.open("rb") as stream:
        data = stream.read(4_000_001)
    require(len(data) <= 4_000_000, "record too large for this prototype")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_object)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path)
    parser.add_argument("run", type=Path)
    args = parser.parse_args(argv)
    try:
        report = compare(read(args.policy), read(args.run))
    except (ValueError, OSError, RecursionError) as error:
        print(json.dumps({"status": "blocked", "reason": str(error)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 1 if report["differences"] else 0


if __name__ == "__main__":
    sys.exit(main())
