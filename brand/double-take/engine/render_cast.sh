#!/bin/bash
# Renders the cast with the video engine: $1 = engine working copy, $2 = output folder, $3 = composition (Cells, Lineup, Heads), $4 = frames, SCALE = size factor
set -e; HERE=$(cd "$(dirname "$0")" && pwd); W="$1/shorts/dt-cast-$3"; rm -rf "$W"; cp -R "$HERE" "$W"; cd "$1"
npx remotion render "shorts/dt-cast-$3/Cast.tsx" "$3" "$2/$3" --sequence --image-format=png --frames="$4" --scale="${SCALE:-1}" --timeout=120000 --gl=angle --concurrency=1 --browser-executable=/usr/bin/google-chrome 2>&1 | grep -iE "error|cannot|undefined" -A2 | head -12 || true
