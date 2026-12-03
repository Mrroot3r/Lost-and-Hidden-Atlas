#!/bin/bash
# Run a command; if it fails, wait and run it again, three times at most. For the downloads in GitHub's checks (pip, npm,
# the test browser): a registry that times out once usually answers a minute later, and failing the whole check on it left
# a finished research pull request unmerged until somebody noticed (December 3, 2026).
#   bash source/tools/retry.sh <command> [arguments ...]
# Exits with the command's own exit code when the last try fails. RETRY_WAIT (seconds, default 20) is the first wait;
# the second is three times as long. Only for commands that are safe to run twice.
[ $# -gt 0 ] || { echo "usage: retry.sh <command> [arguments ...]" >&2; exit 2; }
W="${RETRY_WAIT:-20}"; n=1
while true; do
  "$@"; c=$?
  [ $c -eq 0 ] && exit 0
  if [ $n -ge 3 ]; then echo "retry.sh: gave up after $n tries (exit $c): $*" >&2; exit $c; fi
  echo "retry.sh: try $n failed (exit $c), trying again in $((W*(n*2-1))) s: $*" >&2
  sleep $((W*(n*2-1))); n=$((n+1))
done
