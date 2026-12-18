#!/usr/bin/env bash
# Fetches the repositories listed in PINS into vendor/, each at its pinned commit.
#
#   tools/fetch-upstreams.sh            fetch every entry not marked "optional"
#   tools/fetch-upstreams.sh NAME...    fetch the named entries
#   tools/fetch-upstreams.sh --list     show the pins and what is already present
#
# vendor/ is not committed. An existing checkout at a different commit is reported
# and left alone; this script never deletes anything.
# VENDOR_DIR overrides the destination.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
pins="$root/PINS"
dest="${VENDOR_DIR:-$root/vendor}"

list_only=0
wanted=()
for arg in "$@"; do
  case "$arg" in
    --list) list_only=1 ;;
    -*) echo "unknown option: $arg" >&2; exit 2 ;;
    *) wanted+=("$arg") ;;
  esac
done

is_wanted() { # is_wanted NAME OPTIONAL_FLAG
  if [ "${#wanted[@]}" -eq 0 ]; then [ "$2" != "optional" ]; return; fi
  local w
  for w in "${wanted[@]}"; do [ "$w" = "$1" ] && return 0; done
  return 1
}

state_of() { # state_of DIR COMMIT
  if [ ! -d "$1/.git" ]; then echo "absent"; return; fi
  if [ "$(git -C "$1" rev-parse HEAD 2>/dev/null)" = "$2" ]; then echo "at pin"; else echo "DIFFERENT COMMIT"; fi
}

known=()
status=0
while read -r name url commit flag _rest; do
  case "$name" in ''|'#'*) continue ;; esac
  known+=("$name")
  dir="$dest/$name"

  if [ "$list_only" -eq 1 ]; then
    printf '%-14s %s  %-10s %s\n' "$name" "$commit" "${flag:--}" "$(state_of "$dir" "$commit")"
    continue
  fi
  is_wanted "$name" "${flag:-}" || continue

  case "$(state_of "$dir" "$commit")" in
    "at pin")
      echo "$name: already at $commit" ;;
    "DIFFERENT COMMIT")
      echo "$name: $dir exists at a different commit than PINS. Left untouched; move it aside and rerun." >&2
      status=1 ;;
    absent)
      if [ -e "$dir" ]; then
        echo "$name: $dir exists but is not a git checkout. Left untouched." >&2
        status=1
        continue
      fi
      echo "$name: fetching $commit from $url"
      mkdir -p "$dir"
      git -C "$dir" init -q
      git -C "$dir" remote add origin "$url"
      git -C "$dir" fetch -q --depth 1 origin "$commit"
      git -C "$dir" checkout -q --detach FETCH_HEAD
      got="$(git -C "$dir" rev-parse HEAD)"
      if [ "$got" != "$commit" ]; then
        echo "$name: fetched $got, expected $commit" >&2
        status=1
      else
        echo "$name: ok"
      fi ;;
  esac
done < "$pins"

# A name on the command line that PINS does not list is a mistake worth reporting.
for w in "${wanted[@]+"${wanted[@]}"}"; do
  found=0
  for k in "${known[@]+"${known[@]}"}"; do [ "$k" = "$w" ] && found=1; done
  if [ "$found" -eq 0 ]; then echo "no entry named '$w' in PINS" >&2; status=1; fi
done

exit "$status"
