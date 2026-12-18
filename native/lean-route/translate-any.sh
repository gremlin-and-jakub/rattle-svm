#!/usr/bin/env bash
# Translates a Lean 4.35.0 project's definitions to AnTT and checks them, following the `grh`
# path of vendor/rattle/antt/mathlib/tools/run.sh with our own module and roots, no Mathlib.
#   translate-any.sh PROJECT_DIR MODULE WORK ROOT...
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
proj=$(cd "$1" && pwd); module=$2; work=$(mkdir -p "$3" && cd "$3" && pwd); shift 3
names=("$@")
top=$here/../../vendor/rattle/antt/mathlib; tr=$top/tools/translate
antt_dir=$(cd "$top/.." && pwd)
export PATH=$antt_dir/target/release:$HOME/.elan/bin:$HOME/.cargo/bin:$PATH
LEAN_SYSROOT=$(cd "$proj" && lean --print-prefix); lean=$LEAN_SYSROOT/bin/lean
export LEAN_SYSROOT LEAN_PATH=$work/lean:$proj/.lake/build/lib/lean LEAN_STACK_SIZE_KB=2000000 TR_THREADS=${JOBS:-8}
ulimit -s hard
(cd "$proj" && lake build)
echo "== build"
mkdir -p "$work/lean"; dump=$work/lean/dump
(cd "$tr/lean" && "$lean" -c "$work/lean/Dump.c" Dump.lean && "${lean}c" -O2 -o "$dump" "$work/lean/Dump.c" dump.c)
cargo build --release --offline --quiet --manifest-path "$tr/Cargo.toml" --target-dir "$work/target"
rm -rf "$work/base"; cp -rL "$tr/base" "$work/base"
(cd "$work/base" && "$lean" -o "$work/lean/TrOv.olean" TrOv.lean)
echo "== dump"
"$dump" "$work/overrides.dump" -a TrOv
"$dump" "$work/lean.dump" -i "$module" $(printf -- '-r %s ' "${names[@]}")
echo "== translate"
rm -rf "$work/out"; mkdir "$work/out"
TR_OV=$work/overrides.dump "$work/target/release/tr" run "$work/lean.dump" "$work/out" "$work/base" "${names[@]}"
echo "== check"
exec python3 "$top/tools/check.py" "$work" "$antt_dir" "${names[@]}"
