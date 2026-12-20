#!/usr/bin/env bash
# install.sh: unpack the bundled engine (no zip to attach) and run its setup until SETUP OK.
# Usage: bash <skill dir>/install.sh [work dir]   default work dir: ./nvidia-3d-work (inside the current folder, so the app can open the files)
# Idempotent: re-running keeps 02-videos/ and 99-exports/ and only refreshes the engine code.
set -u
SK="$(cd "$(dirname "$0")" && pwd)"; W="${1:-$PWD/nvidia-3d-work}"; P="$W/StickStory-Pack"; mkdir -p "$W"
if [ -d "$P/02-videos" ]; then
  echo "== engine already unpacked at $P: refreshing code, keeping 02-videos and 99-exports"
  tar -xzf "$SK/engine.tar.gz" -C "$W" --exclude='StickStory-Pack/02-videos/*' --exclude='StickStory-Pack/99-exports/*'
else
  echo "== unpacking engine to $P"; tar -xzf "$SK/engine.tar.gz" -C "$W"
fi
mkdir -p "$P/00-setup/nv3d-tools" && cp "$SK"/tools/* "$P/00-setup/nv3d-tools/" && chmod +x "$P/00-setup/nv3d-tools/"*
rm -f "$P/00-setup/SETUP-OK"; cd "$P" && SKIP_KOKORO="${SKIP_KOKORO:-1}" bash 00-setup/setup.sh 2>&1 | tail -25
if [ -f "$P/00-setup/SETUP-OK" ]; then echo "INSTALL OK: pack at $P, tools at $P/00-setup/nv3d-tools"; else echo "INSTALL FAILED: read the setup output above, fix, run again"; exit 1; fi
