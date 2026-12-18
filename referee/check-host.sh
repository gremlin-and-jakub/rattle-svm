#!/usr/bin/env bash
# Checks this machine against the requirements in Rattle's build docs (read 2026-12-18)
# and the tools Phase 0 needs. Prints one line per check.
# Exit status: 0 if every hard requirement passes, 1 otherwise.
set -u

fail=0
warn=0
pass() { printf 'PASS  %s\n' "$1"; }
bad()  { printf 'FAIL  %s\n' "$1"; fail=$((fail + 1)); }
soft() { printf 'WARN  %s\n' "$1"; warn=$((warn + 1)); }

# ver_ge A B: true when version A is at least B.
ver_ge() { [ "$(printf '%s\n%s\n' "$2" "$1" | sort -V | head -n1)" = "$2" ]; }

# first_version TEXT: the first dotted number in TEXT.
first_version() { printf '%s\n' "$1" | grep -oE '[0-9]+(\.[0-9]+)+' | head -n1; }

need_tool() { # need_tool NAME WHY
  if command -v "$1" >/dev/null 2>&1; then pass "$1 found"; else bad "$1 not found ($2)"; fi
}

need_version() { # need_version LABEL FOUND MINIMUM
  if [ -z "$2" ]; then bad "$1: could not read a version"
  elif ver_ge "$2" "$3"; then pass "$1 $2 (needs $3 or later)"
  else bad "$1 $2 is older than $3"
  fi
}

# --- platform ---------------------------------------------------------------
os="$(uname -s)"
arch="$(uname -m)"
if [ "$os" = "Linux" ]; then pass "operating system is Linux"; else bad "operating system is $os; Rattle builds on Linux only"; fi
if [ "$arch" = "x86_64" ]; then pass "architecture is x86_64"; else bad "architecture is $arch; Rattle needs x86_64"; fi

kernel="$(first_version "$(uname -r)")"
if [ "$os" = "Linux" ]; then need_version "kernel" "$kernel" "6.7"; fi

if [ -r /proc/cpuinfo ]; then
  if grep -qw avx2 /proc/cpuinfo; then pass "CPU has AVX2"; else bad "CPU lacks AVX2"; fi
  cores="$(grep -c '^processor' /proc/cpuinfo)"
  if [ "$cores" -ge 12 ]; then pass "$cores CPU threads"
  else soft "$cores CPU threads; the bootstrap is quoted at 4 to 6 hours on 12 cores and will take longer here"
  fi
else
  bad "cannot read /proc/cpuinfo"
fi

# --- memory and disk --------------------------------------------------------
if [ -r /proc/meminfo ]; then
  mem_gib=$(( $(awk '/^MemTotal:/ {print $2}' /proc/meminfo) / 1048576 ))
  # A machine sold as 32 GiB reports slightly less, so accept 30.
  if [ "$mem_gib" -ge 30 ]; then pass "${mem_gib} GiB of RAM"
  else bad "${mem_gib} GiB of RAM; building Rattle from source needs 32 GiB"
  fi
else
  bad "cannot read /proc/meminfo"
fi

here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
free_gb=$(( $(df -Pk "$here" | awk 'NR==2 {print $4}') / 1048576 ))
if [ "$free_gb" -ge 100 ]; then pass "${free_gb} GB free disk"
elif [ "$free_gb" -ge 10 ]; then soft "${free_gb} GB free disk; enough to build, but running Rattle's tests needs 100 GB"
else bad "${free_gb} GB free disk; at least 10 GB is needed to build and 100 GB to test"
fi

# --- tools ------------------------------------------------------------------
need_version "bash" "$(first_version "${BASH_VERSION:-}")" "4.4"
need_version "GNU coreutils" "$(first_version "$(sort --version 2>/dev/null | head -n1)")" "8.31"
need_tool git "fetching the pinned upstreams"
need_tool gcc "Rattle's bootstrap"
need_tool bazel "Rattle's build; install Bazelisk as 'bazel'"
need_tool rustup "bootstrapping AnTT"

if command -v cargo >/dev/null 2>&1; then
  need_version "cargo" "$(first_version "$(cargo --version 2>/dev/null)")" "1.82"
else
  bad "cargo not found (AnTT and the Lean translation tooling)"
fi

if command -v python3 >/dev/null 2>&1; then
  need_version "python3" "$(first_version "$(python3 --version 2>&1)")" "3.10"
else
  bad "python3 not found (the Lean translation tooling)"
fi

if command -v elan >/dev/null 2>&1 || command -v lake >/dev/null 2>&1; then
  pass "Lean toolchain manager found"
else
  bad "neither elan nor lake found (the x86 model and lean-svm-jit are Lean projects)"
fi

# --- summary ----------------------------------------------------------------
printf '\n%d failed, %d warnings\n' "$fail" "$warn"
if [ "$fail" -gt 0 ]; then exit 1; fi
exit 0
