#!/bin/bash
# Renders the banner poses: $1 = engine working copy, $2 = output folder, $3 = composition (Sprites, Faces), $4 = frames
set -e; HERE=$(cd "$(dirname "$0")" && pwd); W="$1/shorts/dt-brand-$3"; rm -rf "$W"; cp -R "$HERE" "$W"; cd "$1"
npx remotion render "shorts/dt-brand-$3/Brand.tsx" "$3" "$2/$3" --sequence --image-format=png --frames="$4" --timeout=120000 --gl=angle --concurrency=1 --browser-executable=/usr/bin/google-chrome 2>&1 | grep -iE "error|cannot|undefined" -A2 | head -12 || true
