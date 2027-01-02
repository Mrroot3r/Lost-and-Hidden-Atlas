#!/bin/bash
# The full test run: every test the Atlas has, one after another, against a build of the site.
#   bash tools/full_test.sh [repository] [working folder]
# By default the usual two folders of a session (/home/claude/lost-and-hidden-atlas and /home/claude/atlas). GitHub runs it
# too (.github/workflows/full.yml): on a pull request that changes the app or a tool, once a day on main, and by hand.
# It needs the working folder built (tools/all.sh), Playwright with Chromium, and a JDK for the three desk checks of the
# phone's Java. Each section prints the last lines of its test. A section fails when its test exits with an error or those
# lines say so; the failed sections are listed at the end and the run exits 1.
# A new test gets one line here (MAINTAINING.md). Run a single test by hand as the line shows.
REPO="${1:-/home/claude/lost-and-hidden-atlas}"; W="${2:-${ATLAS:-/home/claude/atlas}}"; SITE=$W/dist/web; T=$W/tools
URL=http://localhost:8766/index.html
export ATLAS="$W"      # the build tools look here for the working folder (make_test.py runs make.py)
[ -f "$SITE/index.html" ] || { echo "no build at $SITE: run tools/all.sh first"; exit 1; }
pkill -f "cors_server.py" 2>/dev/null; sleep 0.5
(cd "$REPO/android-app" && node scripts/make-www.js "$SITE" | tail -1)
STAGE="${TMPDIR:-/tmp}/atlas-stage"; rm -rf "$STAGE"; mkdir -p "$STAGE"; cp -a "$SITE/." "$STAGE/"; ln -s "$REPO/android-app" "$STAGE/android-app"
python3 "$T/cors_server.py" "$SITE" 8766 & S1=$!
python3 "$T/cors_server.py" "$REPO/android-app/www" 8772 & S3=$!
sleep 1.5
FAILS=""; N=0
# sec <name> <lines to show> <command...>
sec(){ local name="$1" n="$2"; shift 2; N=$((N+1)); echo "=== $name"; local out; out=$(mktemp)
  ( timeout "${SEC_TIMEOUT:-900}" "$@" ) > "$out" 2>&1; local rc=$?
  grep -v "Picked up" "$out" | tail -"$n" > "$out.t"; cat "$out.t"
  if [ $rc -ne 0 ] || grep -qE '^FAIL|FAILED|Node\.js v|TypeError|^ERROR|Traceback|not found' "$out.t"; then
    FAILS="$FAILS $name"; echo "    ^^^ FAILED: $name (exit $rc)"; [ $rc -ne 0 ] && grep -v "Picked up" "$out" | grep -E '^FAIL|FAILED|Error|Traceback' | head -20; fi
  rm -f "$out" "$out.t"; }
py(){ local f="$1"; shift; sec "$f" "${LINES:-3}" python3 "$T/$f" "$@"; }                    # a Python test
js(){ sec "$1" "${2:-4}" bash -c "cd '$REPO' && node '$T/$1' $URL"; }                       # a page test, on the web build
cd "${TMPDIR:-/tmp}"
sec "check.py (sources)" 4 python3 "$T/check.py" "$REPO" --sources
py lidar_test.py; py pincheck_test.py; py tidy_test.py; py lessons_test.py; py leadq_test.py; py inboxrule_test.py; py sigrule_test.py; py inbox_sig_test.py; py form_test.py; py health_test.py; py photo_find_test.py; py ownphoto_test.py; py photo_inbox_test.py; py loc_find_test.py; py make_test.py
sec retry_test.sh 2 bash "$T/retry_test.sh"
py workflow_test.py "$REPO"; py site_push_test.py; py claim_test.py; py smoke_py_test.py
py nom_test.py; py geo_test.py; py states_test.py; py ortho_test.py; py landunit_test.py; py osmnear_test.py; py gnis_test.py; py sheettext_test.py; py netsteps_test.py; py oldview_test.py; py gaps_test.py
py brick_test.py; py new_batch_test.py; py skips_test.py; py fact_test.py; py star_test.py; py waiting_test.py; py publish_test.py "$REPO"; py setup_test.py "$REPO"; py pinnote_test.py; py check_ws_test.py; py kind_test.py; py age_test.py; py off_test.py; py placepick_test.py; py spotlines_test.py; py videos_test.py
py plainwords_test.py; py safe_data_test.py; py dupes_test.py; py lego_test.py; py arch_test.py; py stone_test.py; py builtrule_test.py; py steady_test.py
py standing_test.py; sec year_test.js 3 node "$T/year_test.js"; sec sw_test.js 4 bash -c "cd '$REPO' && node '$T/sw_test.js' '$SITE'"; py parts_test.py; js parts_test.js; py sitesfile_test.py; js sitesfile_test.js
py export_test.py; py export_publish_test.py      # the places as files, and the "data" release they go on (GUIDE.md section 3)
py topo_shelf_test.py; py shelf_test.py "$REPO"; py topo_build_test.py; sec shelfpage_test.js 4 bash -c "cd '$REPO' && node '$T/shelfpage_test.js' $URL http://localhost:8772/"      # the old maps' shelves (GUIDE.md section 3)
js pins_test.js; js starpins_test.js 3; js flight_test.js 3; js track_test.js; js debug_test.js; js logtab_test.js; js guide_test.js; js light_test.js; js sign_test.js; js try_test.js; js random_test.js; js search_test.js; js sort_test.js; js offplaces_test.js 3; js sendphoto_test.js; js sentstatus_test.js; js gallery_test.js; js receiver_test.js 3
py docsize_test.py "$REPO"; sec smoke.js "${SMOKE_LINES:-12}" node "$T/smoke.js" $URL "${SMOKE_ID:-joliet-iron-works}"
sec app_smoke.js 6 bash -c "cd '$REPO' && node '$T/app_smoke.js' http://localhost:8772/"
sec appupdate_test.js 3 bash -c "cd '$REPO' && node '$T/appupdate_test.js' http://localhost:8772/ $URL"
sec app_pockets.js 16 bash -c "cd '$REPO' && node '$T/app_pockets.js' '$STAGE'"
sec app_parts.js 6 bash -c "cd '$REPO' && node '$T/app_parts.js' '$STAGE'"
js near_test.js; sec kit_test.js 3 bash -c "cd '${TMPDIR:-/tmp}' && node '$T/kit_test.js' $URL"; js settings_test.js 3; js visit_test.js 3; js spots_test.js 3; js trip_test.js 3; js tiles_test.js 3; js places_test.js 3
js overlay_test.js 3; js lines_test.js 3; js theme_test.js 3; js nothing_test.js 3; js photo_test.js 3; js page_test.js 3; js hike_test.js 3; js dots_test.js 3; js land_test.js 3; js stars_test.js 3; js listmark_test.js 3
sec near_check.sh 3 bash "$REPO/source/tools/near_check.sh"
sec fix_check.sh 3 bash "$T/fix_check.sh" "$REPO"
sec exif_check.sh 3 bash "$T/exif_check.sh" "$REPO"
js bug_test.js 3
kill $S1 $S3 2>/dev/null
echo "=== the end"
if [ -n "$FAILS" ]; then echo "FULL RUN: $N sections, FAILED:$FAILS"; exit 1; fi
echo "FULL RUN: $N sections, all passed"
