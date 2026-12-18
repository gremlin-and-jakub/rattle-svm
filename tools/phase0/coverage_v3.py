"""Count primary opcodes in the pinned Firedancer v3 jump source on stdin.

This is source inventory only. No verifier, VM or proof checker is run.
See README.md for the exact git show command and the meaning of exit 3.
"""
import hashlib
import json
import re
import sys
from collections import Counter

PIN = "1cebc9c1da1c3f52749baf2c370846766d490089"
PATH = "src/flamenco/vm/instr_test/v3/jump.instr"
SHA256 = "37535de2d1abb408fa345e6094e563e260a8342901d0a8e570f6941d623770d6"
COVERED = frozenset("07 0f 17 1f b7 bf 05 15 1d 55 5d 79 7b 95".split())


def count_rows(source):
    """Count each test's primary opcode once, before any harness-added exit."""
    opcodes, labels = Counter(), Counter()
    for line_number, raw in enumerate(source.splitlines(), 1):
        line = raw.partition("#")[0].strip()
        if not line:
            continue
        fields, colon, result = line.partition(":")
        ops = [word for word in fields.split() if word.startswith("op=")]
        if (not fields.startswith("$ ") or not colon or len(ops) != 1
                or not re.fullmatch("op=[0-9a-fA-F]{2}", ops[0])
                or result.strip() not in {"ok", "err", "vfy"}):
            raise ValueError(f"unexpected case at line {line_number}")
        opcodes[ops[0][3:].lower()] += 1
        labels[result.strip()] += 1
    if not opcodes:
        raise ValueError("empty source")
    direct = sum(opcodes[op] for op in COVERED)
    return {
        "rows": sum(opcodes.values()),
        "labels": dict(labels),
        "distinct": len(opcodes),
        "by_opcode_hex": dict(opcodes),
        "direct": direct,
        "including_alternate_exit": direct + opcodes["9d"],
        "status": "REVIEW_MATCHES" if direct else "NO_DIRECT_COVERAGE",
    }


def inspect(data):
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("expected exact pinned jump.instr bytes, check pin and line endings")
    return dict(count_rows(data.decode("utf-8")), scope="static_source_only",
                pin=PIN, path=PATH, sha256=SHA256, covered=sorted(COVERED))


def main():
    try:
        result = inspect(sys.stdin.buffer.read(1_000_001))
    except (ValueError, OSError) as error:
        print(json.dumps({"status": "input_error", "reason": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0 if result["direct"] else 3


if __name__ == "__main__":
    sys.exit(main())
