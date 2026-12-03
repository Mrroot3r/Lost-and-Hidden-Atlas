#!/bin/bash
# tools/retry.sh: a download that fails is tried again before the whole check is failed.
#   bash tools/retry_test.sh
# Why (December 3, 2026): a research pull request sat unmerged because GitHub's machine timed out fetching a test tool
# from the npm registry. The place lists had passed; a second try would have fetched it.
H="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT; ok=0; bad=0
say(){ if [ "$2" = "$3" ]; then ok=$((ok+1)); else bad=$((bad+1)); echo "FAIL: $1 (wanted $3, got $2)"; fi; }
export RETRY_WAIT=0

# works the first time: run once
echo 0 > "$T/n"; bash "$H/retry.sh" bash -c 'echo $(( $(cat "$0") + 1 )) > "$0"' "$T/n" >/dev/null 2>&1; say "a command that works: exit" $? 0; say "a command that works is run once" "$(cat "$T/n")" 1

# fails twice, then works: three runs, exit 0
echo 0 > "$T/n"; bash "$H/retry.sh" bash -c 'n=$(( $(cat "$0") + 1 )); echo $n > "$0"; [ $n -ge 3 ]' "$T/n" >"$T/out" 2>&1; say "fails twice then works: exit" $? 0; say "fails twice then works: three runs" "$(cat "$T/n")" 3
say "it says it is trying again" "$(grep -c 'trying again' "$T/out")" 2

# never works: three runs, then its own exit code
echo 0 > "$T/n"; bash "$H/retry.sh" bash -c 'echo $(( $(cat "$0") + 1 )) > "$0"; exit 7' "$T/n" >"$T/out" 2>&1; say "never works: its own exit code" $? 7; say "never works: three runs and no more" "$(cat "$T/n")" 3
say "it says it gave up" "$(grep -c 'gave up' "$T/out")" 1

# arguments with spaces reach the command whole
bash "$H/retry.sh" bash -c '[ "$1" = "two words" ]' x "two words" >/dev/null 2>&1; say "an argument with a space arrives whole" $? 0

# no command: a usage error, not a loop
bash "$H/retry.sh" >/dev/null 2>&1; say "no command given: exit 2" $? 2

echo "retry_test.sh: $ok checks passed, $bad failed"; [ $bad = 0 ]
