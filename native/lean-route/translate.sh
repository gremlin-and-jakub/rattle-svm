#!/usr/bin/env bash
# Translates the Lean spec in this folder to AnTT and checks it, following the `grh` path of
# vendor/rattle/antt/mathlib/tools/run.sh with our own module and roots, and no Mathlib.
#   translate.sh WORK
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
top=$here/../../vendor/rattle/antt/mathlib; tr=$top/tools/translate
antt_dir=$(cd "$top/.." && pwd)
work=$(mkdir -p "$1" && cd "$1" && pwd)
names=(Sbpf.interpret Sbpf.arith_returns)
export PATH=$antt_dir/target/release:$HOME/.elan/bin:$HOME/.cargo/bin:$PATH
LEAN_SYSROOT=$(cd "$here" && lean --print-prefix); lean=$LEAN_SYSROOT/bin/lean
export LEAN_SYSROOT LEAN_PATH=$work/lean:$here/.lake/build/lib/lean LEAN_STACK_SIZE_KB=2000000 TR_THREADS=${JOBS:-8}
ulimit -s hard
(cd "$here" && lake build)
echo "== build"
mkdir -p "$work/lean"; dump=$work/lean/dump
(cd "$tr/lean" && "$lean" -c "$work/lean/Dump.c" Dump.lean && "${lean}c" -O2 -o "$dump" "$work/lean/Dump.c" dump.c)
cargo build --release --offline --quiet --manifest-path "$tr/Cargo.toml" --target-dir "$work/target"
rm -rf "$work/base"; cp -rL "$tr/base" "$work/base"
(cd "$work/base" && "$lean" -o "$work/lean/TrOv.olean" TrOv.lean)
echo "== dump"
"$dump" "$work/overrides.dump" -a TrOv
"$dump" "$work/lean.dump" -i SbpfLean $(printf -- '-r %s ' "${names[@]}")
echo "== translate"
rm -rf "$work/out"; mkdir "$work/out"
TR_OV=$work/overrides.dump "$work/target/release/tr" run "$work/lean.dump" "$work/out" "$work/base" "${names[@]}"
echo "== check"
exec python3 "$top/tools/check.py" "$work" "$antt_dir" "${names[@]}"
