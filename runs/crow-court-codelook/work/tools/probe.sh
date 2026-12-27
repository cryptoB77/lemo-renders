#!/bin/bash
# run from my-shorts: ../work/tools/probe.sh [ids or frames]
npx esbuild ../work/tools/probe.ts --bundle --platform=node --log-level=error --outfile=out/probe.cjs --alias:three=./node_modules/three/build/three.module.js && node out/probe.cjs "$@"
