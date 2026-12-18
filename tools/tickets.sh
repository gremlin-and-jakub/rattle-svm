#!/usr/bin/env bash
# Lists the tickets, who holds each, and flags stale claims and malformed tickets.
#
# A claim is stale when it is more than three days old. Whether its branch has had
# commits since is for the reader to check before releasing it.
# TICKETS_DIR overrides the folder. NOW (seconds since the epoch) overrides the clock.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dir="${TICKETS_DIR:-$root/tickets}"
now="${NOW:-$(date +%s)}"
stale_days=3

if [ ! -d "$dir" ]; then
  echo "no tickets folder at $dir" >&2
  exit 2
fi

# value FILE KEY: the text after "KEY: " on the first such line.
value() { sed -n "s/^$2:[[:space:]]*//p" "$1" | head -n1 | sed 's/[[:space:]]*$//'; }

printf '%-28s %-10s %-22s %-11s %-6s %s\n' "ticket" "status" "owner" "claimed" "phase" "flags"
count=0
for file in "$dir"/*.md; do
  [ -e "$file" ] || continue
  name="$(basename "$file" .md)"
  [ "$name" = "README" ] && continue
  count=$((count + 1))
  status="$(value "$file" Status)"
  owner="$(value "$file" Owner)"
  claimed="$(value "$file" Claimed)"
  phase="$(value "$file" Phase)"
  flags=""

  case "$status" in
    open|claimed|done|abandoned) ;;
    "") flags="NO STATUS" ;;
    *)  flags="UNKNOWN STATUS" ;;
  esac

  if [ "$status" = "claimed" ]; then
    if [ -z "$owner" ] || [ "$owner" = "none" ]; then
      flags="${flags:+$flags, }CLAIMED WITH NO OWNER"
    fi
    if then_s="$(date -d "$claimed" +%s 2>/dev/null)"; then
      age=$(( (now - then_s) / 86400 ))
      if [ "$age" -gt "$stale_days" ]; then
        flags="${flags:+$flags, }STALE CLAIM ($age days)"
      fi
    else
      flags="${flags:+$flags, }CLAIMED WITH NO DATE"
    fi
  fi

  printf '%-28s %-10s %-22s %-11s %-6s %s\n' "$name" "${status:--}" "${owner:--}" "${claimed:--}" "${phase:--}" "$flags"
done

if [ "$count" -eq 0 ]; then echo "(no tickets)"; fi
