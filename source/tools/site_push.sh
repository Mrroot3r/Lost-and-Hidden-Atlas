#!/usr/bin/env bash
# The site build's last step: push its commit of built files to main (.github/workflows/site.yml; GUIDE.md section 3).
#   bash source/tools/site_push.sh      run in the checkout, with the commit made
# It prints one line the workflow reads, "pushed=yes" or "pushed=no", and ends red (exit 1) only when the push failed
# for some other reason than main having moved.
#
# When main moved while the site was building, the commit is put on top of the newer main and pushed again. A pull
# request carries sources only and this commit carries built files only, so the two do not touch the same files: nothing
# is lost by it, and the run that the newer merge started builds again and brings the site up to date with that merge.
# Until December 22, 2026 such a run published nothing. That day research merged every few minutes for hours, a build
# takes a quarter of an hour, every build found main moved, and the site and the app stood still though eight builds
# ran green. If the newer main changed a file this commit also writes, that is not this script's to settle: it
# publishes nothing, as before, and the next run does (test: tools/site_push_test.py).
set -u
ERR="${RUNNER_TEMP:-/tmp}/site_push.err"
moved() { grep -q "fetch first\|non-fast-forward" "$ERR"; }
refused() { cat "$ERR"; echo "::error::The built site could not be pushed to main (the reason is above). The site was NOT updated. A session can publish the old way with FULL=1 tools/publish.sh."; exit 1; }
if git push origin HEAD:main 2> "$ERR"; then echo "pushed=yes"; exit 0; fi
moved || refused
for i in 1 2 3; do
  if ! git fetch -q origin main 2> "$ERR"; then cat "$ERR"; break; fi
  if ! git rebase -q FETCH_HEAD > "$ERR" 2>&1; then
    cat "$ERR"; git rebase --abort > /dev/null 2>&1 || true
    echo "::notice::main moved while this was building, and the newer main changed a file the build also wrote."; break
  fi
  if git push origin HEAD:main 2> "$ERR"; then
    echo "::notice::main moved while this was building. The built site was put on top of the newer main and published; the run that merge started brings the site up to date with it."
    echo "pushed=yes"; exit 0
  fi
  moved || refused
  sleep $((i * 2))      # main moved again in those few seconds: once more
done
echo "::notice::main moved while this was building. Nothing was published by this run; the run that the newer merge started will publish everything."
echo "pushed=no"; exit 0
