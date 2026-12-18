#!/usr/bin/env bash
# Runs a long job with its output in notes/logs/NAME.log and a record of how it ended in
# notes/logs/NAME.exit: the real exit status, start and end time (UTC), elapsed seconds, the
# rattle-svm commit and whether the tree was dirty, and the command. Logs stay local (notes/logs is
# not committed). A job that is killed before it ends leaves no .exit file: read that as unknown.
#
#   tools/run-logged.sh NAME [-C DIR] -- COMMAND...
set -uo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
name=$1; shift
dir=$PWD
if [ "${1:-}" = "-C" ]; then dir=$2; shift 2; fi
[ "${1:-}" = "--" ] && shift
log=$root/notes/logs/$name.log; rec=$root/notes/logs/$name.exit
mkdir -p "$root/notes/logs"; rm -f "$rec"
commit=$(git -C "$root" rev-parse HEAD)
dirty=$([ -n "$(git -C "$root" status --porcelain)" ] && echo yes || echo no)
start=$(date -u +%FT%TZ); s=$(date +%s)
(cd "$dir" && "$@") > "$log" 2>&1 < /dev/null
status=$?
printf 'status=%s\nstart=%s\nend=%s\nseconds=%s\ncommit=%s\ndirty=%s\ncommand=%s\n' \
  "$status" "$start" "$(date -u +%FT%TZ)" "$(( $(date +%s) - s ))" "$commit" "$dirty" "$*" > "$rec"
exit "$status"
