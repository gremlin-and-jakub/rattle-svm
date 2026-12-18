#!/usr/bin/env bash
# Reports the active Rattle version, what vendor/rattle is checked out at, and
# whether upstream has moved.
#
#   tools/check-rattle-upstream.sh            also asks upstream for its head
#   tools/check-rattle-upstream.sh --offline  skips the network
#
# Exit status: 1 if vendor/rattle exists at a commit other than the active pin,
# because results from it do not count. Upstream moving is reported, not an error.
# VENDOR_DIR overrides the vendor directory.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
vendor="${VENDOR_DIR:-$root/vendor}"
offline=0
[ "${1:-}" = "--offline" ] && offline=1

url="$(awk '$1 == "rattle" {print $2}' "$root/PINS")"
active="$(awk '$1 == "rattle" {print $3}' "$root/PINS")"
if [ -z "$url" ] || [ -z "$active" ]; then
  echo "PINS has no rattle entry" >&2
  exit 2
fi

status=0
echo "active Rattle commit   $active"

if [ -d "$vendor/rattle/.git" ]; then
  have="$(git -C "$vendor/rattle" rev-parse HEAD)"
  if [ "$have" = "$active" ]; then
    echo "vendor/rattle          at the active commit"
  else
    echo "vendor/rattle          $have"
    echo "MISMATCH: vendor/rattle is not at the active commit. Nothing built from it counts."
    status=1
  fi
  if [ -n "$(git -C "$vendor/rattle" status --porcelain 2>/dev/null | head -n1)" ]; then
    echo "vendor/rattle          has local changes; every one must be a recorded patch in patches/rattle/"
  fi
else
  echo "vendor/rattle          absent"
fi

if [ "$offline" -eq 0 ]; then
  head="$(git ls-remote "$url" HEAD 2>/dev/null | cut -f1 || true)"
  if [ -z "$head" ]; then
    echo "upstream               could not be reached"
  elif [ "$head" = "$active" ]; then
    echo "upstream               at the active commit"
  else
    echo "upstream               has moved to $head"
    echo "Do not switch now. See 'Changing the active version' in AGENTS.md."
  fi
fi

exit "$status"
