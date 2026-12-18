#!/usr/bin/env python3
"""Follow explicit declaration references in generated AnTT source, not kernel dependencies."""
import argparse
from collections import deque
from pathlib import Path
import re

HEAD = re.compile(
    r"^(?:(?:abbrev|opaque|private|pub|axiom|record|data|def|instance|theorem)\s+)+([^\s{:(]+)",
    re.M,
)
IMPORT = re.compile(r"^from\s+(\S+)\s+use\s+(.+)$", re.M)
TOKEN = re.compile(r"[-\w'⁰ᵖ′]+")
DEFAULT_START = "ml.LeanSvmJit.SbpfSem.eval_alu64"
DEFAULT_END = "ml.Base.Choice.eps"


def graph(root: Path, namespace: str = "ml"):
    refs, locations = {}, {}
    for path in sorted(root.rglob("*.antt")):
        mod = ".".join((namespace, *path.relative_to(root).with_suffix("").parts))
        # Retain newlines for source line numbers.
        text = re.sub(r"--[^\n]*", "", path.read_text(encoding="utf-8"))
        declarations = list(HEAD.finditer(text))
        names = {
            name.strip(): f"{module}.{name.strip()}"
            for module, items in IMPORT.findall(text)
            for name in items.split(",")
        }
        names.update({m[1]: f"{mod}.{m[1]}" for m in declarations})
        for i, match in enumerate(declarations):
            decl = f"{mod}.{match[1]}"
            following = declarations[i + 1].start() if i + 1 < len(declarations) else len(text)
            refs[decl] = {names[t] for t in TOKEN.findall(text[match.end():following]) if t in names} - {decl}
            locations[decl] = (path.relative_to(root), text.count("\n", 0, match.start()) + 1)
    return refs, locations


def shortest(refs, start, end):
    queue = deque([start])
    parent = {start: None}
    while queue:
        node = queue.popleft()
        if node == end:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for nxt in sorted(refs.get(node, ())):
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="generated source root, e.g. spec/translated/src")
    parser.add_argument("--start", default=DEFAULT_START)
    parser.add_argument("--end", default=DEFAULT_END)
    parser.add_argument("--namespace", default="ml")
    args = parser.parse_args()
    refs, locations = graph(args.root, args.namespace)
    if args.start not in locations or args.end not in locations:
        parser.error("source root, start, or end does not identify the named declarations")
    print("Source references only. No AnTT elaboration or proof check.")
    routes = 0
    for dependency in sorted(refs[args.start]):
        path = shortest(refs, dependency, args.end)
        if path is not None:
            routes += 1
            for decl in [args.start, *path]:
                file, line = locations[decl]
                print(f"  {decl} ({file}:{line})")
            print()
    if not routes:
        print("No explicit route found. This does not establish that a declaration is axiom-free.")


if __name__ == "__main__":
    main()
