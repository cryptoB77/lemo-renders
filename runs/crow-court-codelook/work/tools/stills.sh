#!/bin/bash
# run from my-shorts: ../work/tools/stills.sh OUTDIR Composition SCALE frame frame ... (bundles once, 3 stills at a time)
O=$1; C=$2; S=$3; shift 3; mkdir -p $O; source <(grep RENDER_FLAGS ../render.env); [ -n "$NOBUNDLE" ] || npx remotion bundle shorts/crow-court/index.tsx --out-dir=out/bundle-cc >/tmp/claude-0/s/692261531787/scratchpad/bundle.log 2>&1 || { tail -20 /tmp/claude-0/s/692261531787/scratchpad/bundle.log; exit 1; }
export C S O RENDER_FLAGS; printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'timeout 170 npx remotion still out/bundle-cc $C $O/$C-{}.png --frame={} --scale=$S --timeout=120000 --log=error $RENDER_FLAGS 2>&1 | grep -v "^$" | cut -c1-300 | head -12; true'
