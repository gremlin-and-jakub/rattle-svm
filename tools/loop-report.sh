#!/usr/bin/env bash
# Reports whether the loop is speeding up: agent time per proof obligation, overall,
# per Rattle commit, and recent tickets against earlier ones.
#
# Reads notes/costs.tsv. COSTS_FILE overrides the path.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
costs="${COSTS_FILE:-$root/notes/costs.tsv}"

if [ ! -f "$costs" ]; then
  echo "no cost log at $costs" >&2
  exit 2
fi

# Fields 1-8 never contain spaces, so default splitting also reads a copy whose
# tabs were turned into spaces. Field 9 onward is the free-text note.
awk '
  /^[[:space:]]*(#|$)/ { next }
  $5 !~ /^[0-9]+$/ || $7 !~ /^[0-9]+(\.[0-9]+)?$/ {
    printf "skipped a malformed row: %s\n", $0 > "/dev/stderr"; next
  }
  {
    n++
    proved[n] = $5; minutes[n] = $7
    all_proved += $5; all_minutes += $7
    if ($5 == 0) zero_proof++
    if (!($4 in seen)) { seen[$4] = 1; order[++commits] = $4 }
    by_proved[$4] += $5; by_minutes[$4] += $7; by_rows[$4]++
    if ($8 ~ /^[0-9]+(\.[0-9]+)?$/) last_check[$4] = $8
  }
  function rate(m, p) { return p > 0 ? sprintf("%.1f", m / p) : "n/a" }
  END {
    if (n == 0) { print "no tickets recorded yet"; exit }
    print "loop report"
    print ""
    printf "tickets              %d (%d with no proof closures)\n", n, zero_proof
    printf "obligations proved   %d\n", all_proved
    printf "agent minutes        %.0f\n", all_minutes
    printf "minutes per proof    %s\n", rate(all_minutes, all_proved)
    print ""
    printf "%-10s %-8s %-8s %-10s %-12s %s\n", "rattle", "tickets", "proved", "minutes", "min/proof", "clean check (s)"
    for (i = 1; i <= commits; i++) {
      c = order[i]
      printf "%-10s %-8d %-8d %-10.0f %-12s %s\n", c, by_rows[c], by_proved[c], by_minutes[c], \
        rate(by_minutes[c], by_proved[c]), (c in last_check) ? last_check[c] : "n/a"
    }
    print ""
    if (n < 6) { print "trend                not enough tickets yet (needs 6)"; exit }
    half = int(n / 2)
    for (i = 1; i <= half; i++) { early_m += minutes[i]; early_p += proved[i] }
    for (i = half + 1; i <= n; i++) { late_m += minutes[i]; late_p += proved[i] }
    if (early_p == 0 || late_p == 0) { print "trend                cannot compare: one half proved nothing"; exit }
    early = early_m / early_p; late = late_m / late_p
    printf "earlier half         %.1f minutes per proof\n", early
    printf "later half           %.1f minutes per proof\n", late
    if (late < early * 0.9)      print "trend                getting cheaper"
    else if (late > early * 1.1) print "trend                getting dearer: spend the next tickets on what compounds (docs/LOOP.md)"
    else                         print "trend                flat: spend the next tickets on what compounds (docs/LOOP.md)"
  }
' "$costs"
