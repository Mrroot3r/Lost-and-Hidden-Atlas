#!/bin/bash
# Desk check of the fix log line the Android recorder writes: bash tools/fix_check.sh [repository]
# Compiles android-app/.../FixLine.java (plain Java, nothing from Android) with tools/FixLineCheck.java and runs it.
# Needs a JDK (javac). Run it after any change to FixLine.java; the page's half is tools/debug_test.js.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="${1:-$(cd "$HERE/../.." && pwd)}"
SRC="$REPO/android-app/android/app/src/main/java/com/losthiddenatlas/app/FixLine.java"
[ -f "$SRC" ] || { echo "FixLine.java not found under $REPO"; exit 1; }
OUT="$(mktemp -d)"
JAVA_TOOL_OPTIONS= javac -encoding UTF-8 -d "$OUT" "$SRC" "$HERE/FixLineCheck.java"
JAVA_TOOL_OPTIONS= java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -cp "$OUT" com.losthiddenatlas.app.FixLineCheck
rm -rf "$OUT"
