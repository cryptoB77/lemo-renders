#!/bin/bash
# Renders the 7 Tamu cells with the video engine. $1 = the engine's working copy (made by the skill's install.sh), $2 = output folder, $3 = frames (default 0-6)
set -e; HERE=$(cd "$(dirname "$0")" && pwd); rm -rf "$1/shorts/double-take-cast"; cp -R "$HERE" "$1/shorts/double-take-cast"; cd "$1"
npx tsc --noEmit -p . | grep double-take || true
npx remotion render shorts/double-take-cast/Tamu.tsx Tamu "$2" --sequence --image-format=png --frames="${3:-0-6}" --timeout=120000 --gl=angle --concurrency=1 --scale="${SCALE:-1}" --browser-executable=/usr/bin/google-chrome 2>&1 | tail -${LINES_OUT:-6}
