#!/usr/bin/env bash
# Gate C1 helper: checks (and if needed installs, in the user's home only) the tools a code-drawn video needs.
# Mac without Homebrew: Node comes from the official nodejs.org tarball into ~/.ricks-node (shared with other skills).
# Prints "ENV OK" at the end, or "STOP: <why>" at the first failure. Never uses brew, never needs sudo.
set -u
STOP() { echo "STOP: $1"; exit 1; }
export PATH="$HOME/.ricks-node/bin:$HOME/.deno/bin:$PATH"
echo "== python3";  command -v python3 >/dev/null || STOP "python3 missing"; python3 --version
echo "== ffmpeg";   if command -v ffmpeg >/dev/null; then ffmpeg -version | head -1; else
  echo "ffmpeg missing: will use npm package ffmpeg-static after Node is ready"; NEED_FFMPEG_STATIC=1; fi
echo "== python packages (rulecheck needs them)"
python3 -c "import numpy, PIL" 2>/dev/null || STOP "run: python3 -m pip install --user numpy pillow   (add --break-system-packages on a managed Python)"
python3 -c "import cv2, playwright" 2>/dev/null || STOP "the art kit needs: python3 -m pip install --user opencv-python-headless playwright   (add --break-system-packages on a managed Python), then python3 -m playwright install chromium if no Chromium is present"
echo "== node"
if ! command -v node >/dev/null; then
  ARCH=$(uname -m); case "$ARCH" in arm64|aarch64) A=arm64;; x86_64) A=x64;; *) STOP "unknown CPU $ARCH";; esac
  case "$(uname -s)" in Darwin) OS=darwin;; Linux) OS=linux;; *) STOP "unknown OS";; esac
  VER="v22.11.0"
  echo "installing official Node $VER into ~/.ricks-node (host: nodejs.org)"
  mkdir -p "$HOME/.ricks-node" && cd "$HOME/.ricks-node" || STOP "cannot create ~/.ricks-node"
  curl -fsSL -o node.tar.gz "https://nodejs.org/dist/$VER/node-$VER-$OS-$A.tar.gz" || STOP "download from nodejs.org failed (ask the owner to allow that exact host)"
  tar -xzf node.tar.gz --strip-components=1 && rm -f node.tar.gz || STOP "unpack failed"
fi
node --version || STOP "node still missing"
npm --version || STOP "npm missing"
if [ "${NEED_FFMPEG_STATIC:-0}" = "1" ]; then
  mkdir -p "$HOME/.ricks-node/ffmpeg" && cd "$HOME/.ricks-node/ffmpeg" && npm init -y >/dev/null 2>&1 && npm i ffmpeg-static >/dev/null 2>&1 || STOP "ffmpeg-static install failed (registry.npmjs.org)"
  mkdir -p "$HOME/.ricks-node/bin" && ln -sf "$(node -e 'process.stdout.write(require("ffmpeg-static"))')" "$HOME/.ricks-node/bin/ffmpeg"; echo "ffmpeg at: $(node -e 'console.log(require("ffmpeg-static"))')"
fi
echo "== chrome (for headless frame capture)"
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "/Applications/Chromium.app/Contents/MacOS/Chromium"; do
  [ -x "$c" ] && { echo "found: $c"; FOUND=1; break; }; done
[ "${FOUND:-0}" = "1" ] || echo "WARN: no Chrome found; puppeteer will download its own browser (host: storage.googleapis.com or cdn.playwright.dev)"
echo "== disk"; df -h "$HOME" | tail -1
echo "ENV OK"
