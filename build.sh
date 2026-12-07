#!/bin/sh
# Builds "DD Problem-Solving Handbook.pdf" (two passes so the index is filled in).
# Tectonic is looked up in this order: $TECTONIC, a path in the file .tectonic-path, then `tectonic` on PATH.
cd "$(dirname "$0")" || exit 1
if [ -n "$TECTONIC" ]; then T="$TECTONIC"
elif [ -f .tectonic-path ]; then T="$(cat .tectonic-path)"
else T="tectonic"; fi
PY="$(command -v python3 || command -v python)"

"$T" -X compile --keep-intermediates --keep-logs main.tex 2>&1 | grep -iE "error|warning: .*undefined|^!|l\.[0-9]+" | head -30
"$PY" mkind.py main.idx main.ind || exit 1
"$T" -X compile --keep-intermediates --keep-logs main.tex 2>&1 | grep -iE "error|^!" | head -20
[ -f main.pdf ] || { echo "build failed: see main.log"; exit 1; }
cp main.pdf "DD Problem-Solving Handbook.pdf" && echo "built: DD Problem-Solving Handbook.pdf"
