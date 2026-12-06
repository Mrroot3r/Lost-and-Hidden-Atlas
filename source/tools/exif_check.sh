#!/bin/bash
# Desk check of the place a photo says it was taken at: bash tools/exif_check.sh [repository]
# Compiles android-app/.../ExifPlace.java (plain Java, nothing from Android) with tools/ExifPlaceCheck.java and runs it.
# Needs a JDK (javac). Run it after any change to ExifPlace.java; the page's half is tools/app_smoke.js.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="${1:-$(cd "$HERE/../.." && pwd)}"
SRC="$REPO/android-app/android/app/src/main/java/com/losthiddenatlas/app/ExifPlace.java"
[ -f "$SRC" ] || { echo "ExifPlace.java not found under $REPO"; exit 1; }
OUT="$(mktemp -d)"
JAVA_TOOL_OPTIONS= javac -encoding UTF-8 -d "$OUT" "$SRC" "$HERE/ExifPlaceCheck.java"
JAVA_TOOL_OPTIONS= java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -cp "$OUT" com.losthiddenatlas.app.ExifPlaceCheck
rm -rf "$OUT"
