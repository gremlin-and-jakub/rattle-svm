#!/usr/bin/env bash
# Reports whether notes/STATE.md has kept up with the repository.
#
# Prints when the state file was last committed, how many commits have landed since,
# and what they were. Says STALE when the state file is far enough behind that it
# should be rebuilt before any other work (see "Stale state" in AGENTS.md).
#
# Exit status: 0 when the state file is current or only slightly behind,
# 1 when it is stale or has never been committed, 2 when this is not a git checkout.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
state="notes/STATE.md"
stale_commits=10
stale_seconds=$((2 * 86400))

if ! git -C "$root" rev-parse --git-dir >/dev/null 2>&1; then
  echo "not a git checkout: $root" >&2
  exit 2
fi
if ! git -C "$root" rev-parse HEAD >/dev/null 2>&1; then
  echo "no commits yet"
  exit 1
fi

last="$(git -C "$root" log -1 --format=%H -- "$state")"
if [ -z "$last" ]; then
  echo "STALE: $state has never been committed"
  exit 1
fi

behind="$(git -C "$root" rev-list --count "$last"..HEAD)"
state_time="$(git -C "$root" log -1 --format=%ct "$last")"
head_time="$(git -C "$root" log -1 --format=%ct HEAD)"

echo "state file last committed   $(git -C "$root" log -1 --format='%cs  %h  %s' "$last")"
echo "latest commit               $(git -C "$root" log -1 --format='%cs  %h  %s' HEAD)"
echo "commits since the state     $behind"

if [ -n "$(git -C "$root" status --porcelain -- "$state")" ]; then
  echo "note                        $state has uncommitted changes"
fi

if [ "$behind" -eq 0 ]; then
  echo "verdict                     current"
  exit 0
fi

echo
git -C "$root" log --format='  %cs  %h  %s' "$last"..HEAD | head -n 15

echo
if [ "$behind" -ge "$stale_commits" ] || [ $((head_time - state_time)) -ge "$stale_seconds" ]; then
  echo "verdict                     STALE: rebuild $state from the history above, the journal, the tickets and the scoreboard before other work"
  exit 1
fi
echo "verdict                     slightly behind: read the commits above alongside the state file"
