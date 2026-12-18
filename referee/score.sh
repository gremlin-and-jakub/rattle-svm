#!/usr/bin/env bash
# Prints the scoreboard and enforces the ratchet.
#
#   referee/score.sh                  print the scoreboard
#   referee/score.sh --ratchet        exit 1 if any metric is worse than referee/ratchet.tsv
#   referee/score.sh --update-ratchet record the current scores as the new floor;
#                                     refuses if that would lower any of it
#   referee/score.sh --lower-ratchet  record the current scores even where they are lower.
#                                     For the owner only.
#
# The scoreboard only reads result files. It never runs the implementation itself.
# Result files must come from the referee's own clean rebuild, never from a worker.
#
# Every result file names the Rattle commit it was produced with. A result from any
# commit other than the active one in PINS is stale and counts as nothing.
#
# Result file format, results/<suite>.result:
#     rattle=<commit>
#     pass=<n>
#     total=<n>
#     skipped=<n>        (optional)
# Proof status, results/proofs.result:
#     rattle=<commit>
#     checked=yes|no     every proof obligation checked
#     clean=yes|no       checked from a clean state, with no imported cache
#
# RESULTS_DIR and RATCHET_FILE override the defaults.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
results="${RESULTS_DIR:-$root/referee/results}"
targets="$root/referee/targets.tsv"
ratchet="${RATCHET_FILE:-$root/referee/ratchet.tsv}"
ledger="$root/ledger/TRUST.md"
mode="${1:-show}"

case "$mode" in
  show|--ratchet|--update-ratchet|--lower-ratchet) ;;
  *) echo "usage: $0 [--ratchet | --update-ratchet | --lower-ratchet]" >&2; exit 2 ;;
esac

active="$(awk '$1 == "rattle" {print $3}' "$root/PINS")"
if [ -z "$active" ]; then echo "PINS has no rattle entry" >&2; exit 2; fi

# field FILE KEY: the value of KEY in FILE, or nothing.
field() { [ -f "$1" ] && sed -n "s/^$2=//p" "$1" | head -n1 || true; }

is_number() { [[ "$1" =~ ^[0-9]+$ ]]; }

# current_version FILE: true when FILE was produced with the active Rattle commit.
current_version() { [ "$(field "$1" rattle)" = "$active" ]; }

# Ledger rows look like "| P3 | ...". R, T and S are inherited; P is this project's.
count_rows() { grep -cE "^\| *[$1][0-9]+ *\|" "$ledger" 2>/dev/null || true; }
ledger_project="$(count_rows P)"
ledger_project="${ledger_project:-0}"
ledger_inherited="$(count_rows RTS)"
ledger_inherited="${ledger_inherited:-0}"

proofs_file="$results/proofs.result"
checked="$(field "$proofs_file" checked)"
clean="$(field "$proofs_file" clean)"
if [ ! -f "$proofs_file" ]; then proofs="not run"
elif ! current_version "$proofs_file"; then proofs="stale (another Rattle commit; does not count)"
elif [ "$checked" = "yes" ] && [ "$clean" = "yes" ]; then proofs="all checked, from clean"
elif [ "$checked" = "yes" ]; then proofs="checked, but NOT from clean (does not count)"
else proofs="FAILING"
fi

# Collect "suite<TAB>pass" for every target; pass is 0 when a suite has no current result.
current="$(mktemp)"
trap 'rm -f "$current"' EXIT

if [ "$mode" = "show" ]; then
  printf 'rattle-svm scoreboard\n\n'
  printf 'active Rattle       %s\n' "$active"
  printf 'proofs              %s\n' "$proofs"
  printf 'ledger, project     %s\n' "$ledger_project"
  printf 'ledger, inherited   %s\n\n' "$ledger_inherited"
  printf '%-5s %-22s %-30s %s\n' "phase" "suite" "pass / total" "reference"
fi

# The first four columns never contain spaces, so this also reads a copy of
# targets.tsv whose tabs were turned into spaces in transit.
while read -r phase suite _subcommand reference _covers; do
  case "$phase" in ''|'#'*) continue ;; esac
  file="$results/$suite.result"
  p="$(field "$file" pass)"
  t="$(field "$file" total)"
  s="$(field "$file" skipped)"
  if [ ! -f "$file" ]; then
    cell="not run"
    printf '%s\t0\n' "$suite" >> "$current"
  elif ! current_version "$file"; then
    cell="stale (another Rattle commit)"
    printf '%s\t0\n' "$suite" >> "$current"
  elif is_number "$p" && is_number "$t"; then
    cell="$p / $t"
    if is_number "$s" && [ "$s" -gt 0 ]; then cell="$cell (+$s skipped)"; fi
    printf '%s\t%s\n' "$suite" "$p" >> "$current"
  else
    cell="unreadable result file"
    printf '%s\t0\n' "$suite" >> "$current"
  fi
  if [ "$mode" = "show" ]; then
    printf '%-5s %-22s %-30s %s\n' "$phase" "$suite" "$cell" "$reference"
  fi
done < "$targets"

printf 'ledger_project\t%s\n' "$ledger_project" >> "$current"

[ "$mode" = "show" ] && exit 0

# Compare the current scores with the recorded floor. Prints one line per metric
# that is worse and leaves their number in $regressions.
regressions=0
compare_with_floor() {
  regressions=0
  if [ -f "$ratchet" ]; then
    while read -r name floor; do
      case "$name" in ''|'#'*) continue ;; esac
      now="$(awk -v n="$name" '$1 == n {print $2}' "$current")"
      now="${now:-0}"
      if [ "$name" = "ledger_project" ]; then
        if [ "$now" -gt "$floor" ]; then
          echo "REGRESSION  ledger_project rose from $floor to $now"
          regressions=$((regressions + 1))
        fi
      elif [ "$now" -lt "$floor" ]; then
        echo "REGRESSION  $name fell from $floor to $now"
        regressions=$((regressions + 1))
      fi
    done < "$ratchet"
  fi
  case "$proofs" in
    FAILING) echo "REGRESSION  proofs are failing"; regressions=$((regressions + 1)) ;;
    stale*)  echo "REGRESSION  proofs have not been checked under the active Rattle commit"; regressions=$((regressions + 1)) ;;
  esac
}

write_ratchet() {
  { echo "# Floor for every metric. Written by: referee/score.sh $mode"
    echo "# Suites may not fall below these pass counts; ledger_project may not rise above its value."
    echo "# Recorded under Rattle commit $active"
    cat "$current"
  } > "$ratchet"
  echo "ratchet updated: $ratchet"
}

case "$mode" in
  --ratchet)
    if [ ! -f "$ratchet" ]; then
      echo "no ratchet file yet; nothing to compare against"
      exit 0
    fi
    compare_with_floor
    if [ "$regressions" -gt 0 ]; then exit 1; fi
    echo "ratchet holds"
    ;;
  --update-ratchet)
    compare_with_floor
    if [ "$regressions" -gt 0 ]; then
      echo "refusing: this would lower the floor. Only the owner lowers it, with --lower-ratchet." >&2
      exit 1
    fi
    write_ratchet
    ;;
  --lower-ratchet)
    compare_with_floor
    if [ "$regressions" -gt 0 ]; then echo "lowering the floor for the metrics above"; fi
    write_ratchet
    ;;
esac
