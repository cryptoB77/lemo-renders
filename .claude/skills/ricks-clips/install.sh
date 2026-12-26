#!/usr/bin/env bash
# ricks-clips install (Step 0, Claude Code). Usage: bash install.sh [WORKDIR]   (default ./ricks-work)
# Follows the kit README: npm install, fetch-assets, typecheck, check. Adds what the owner's Mac needs:
# no Homebrew and no Node there, so Node is fetched from nodejs.org into ~/.ricks-node when it is missing.
# Prints INSTALL OK at the end. On the first failure it stops and says which step failed.
set -u
[ -n "${HTTPS_PROXY:-}${https_proxy:-}" ] && export NODE_USE_ENV_PROXY=1  # cloud sessions: Node downloads must use the proxy
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORK="${1:-$PWD/ricks-work}"
WORK="$(mkdir -p "$WORK" && cd "$WORK" && pwd)"
LOGS="$WORK/logs"; mkdir -p "$LOGS"
fail() { echo "INSTALL FAILED at: $1"; echo "see $LOGS/$2"; tail -n 8 "$LOGS/$2" 2>/dev/null; exit 1; }

echo "== 1/7 node =="
need_node=1
if command -v node >/dev/null 2>&1; then
  major=$(node -v | sed 's/v\([0-9]*\).*/\1/')
  [ "${major:-0}" -ge 18 ] && need_node=0
fi
if [ "$need_node" = 1 ]; then
  [ -x "$HOME/.ricks-node/bin/node" ] && export PATH="$HOME/.ricks-node/bin:$PATH"
  if ! command -v node >/dev/null 2>&1 || [ "$(node -v | sed 's/v\([0-9]*\).*/\1/')" -lt 18 ]; then
    os=$(uname -s | tr 'A-Z' 'a-z'); arch=$(uname -m)
    case "$arch" in arm64|aarch64) arch=arm64;; x86_64) arch=x64;; esac
    echo "Node 18+ not found: fetching Node 22 (official nodejs.org build, no Homebrew) into ~/.ricks-node"
    curl -fsSL https://nodejs.org/dist/latest-v22.x/SHASUMS256.txt -o "$LOGS/node_shasums.txt" || fail "node download list (is nodejs.org allowed?)" node_shasums.txt
    file=$(grep -o "node-v22[0-9.]*-$os-$arch.tar.gz" "$LOGS/node_shasums.txt" | head -1)
    [ -n "$file" ] || fail "no Node build for $os-$arch" node_shasums.txt
    curl -fsSL "https://nodejs.org/dist/latest-v22.x/$file" -o "$LOGS/$file" || fail "node download" node_shasums.txt
    want=$(grep " $file\$" "$LOGS/node_shasums.txt" | awk '{print $1}')
    got=$(shasum -a 256 "$LOGS/$file" 2>/dev/null | awk '{print $1}'); [ -n "$got" ] || got=$(sha256sum "$LOGS/$file" | awk '{print $1}')
    [ "$want" = "$got" ] || fail "node checksum mismatch (download is not the official file)" node_shasums.txt
    rm -rf "$HOME/.ricks-node"; mkdir -p "$HOME/.ricks-node"
    tar -xzf "$LOGS/$file" -C "$HOME/.ricks-node" --strip-components=1 || fail "node unpack" node_shasums.txt
    export PATH="$HOME/.ricks-node/bin:$PATH"
    echo 'Node lives in ~/.ricks-node. Add this line to your shell profile to keep it: export PATH="$HOME/.ricks-node/bin:$PATH"'
  fi
fi
echo "node $(node -v), npm $(npm -v)"

echo "== 2/7 unpack engine =="
if [ ! -f "$WORK/my-shorts/package.json" ]; then
  mkdir -p "$WORK/my-shorts"; tar -xzf "$SKILL_DIR/engine.tar.gz" -C "$WORK/my-shorts" || fail "unpack engine" npm_install.log
fi
cp -R "$SKILL_DIR/overlay/." "$WORK/my-shorts/" || fail "copy overlay (shot checks, joins, render lock)" npm_install.log
mkdir -p "$WORK/ricks-tools"; cp -R "$SKILL_DIR/tools/." "$WORK/ricks-tools/"; mkdir -p "$WORK/lockstep"; cp "$SKILL_DIR/lockstep/"*.json "$WORK/lockstep/"
cd "$WORK/my-shorts" || exit 1

echo "== 3/7 npm install =="
npm install --no-audit --no-fund > "$LOGS/npm_install.log" 2>&1 || fail "npm install" npm_install.log
echo "== 4/7 fetch-assets (free CC0 skies, about 20 MB) =="
npm run fetch-assets > "$LOGS/fetch_assets.log" 2>&1 || fail "fetch-assets (is dl.polyhaven.org allowed?)" fetch_assets.log
echo "== 5/7 typecheck (must print nothing) =="
npm run typecheck > "$LOGS/typecheck.log" 2>&1 || fail "typecheck" typecheck.log
echo "== 6/7 check (must end RESULT: PASS) =="
npm run check > "$LOGS/check.log" 2>&1 || fail "check" check.log
grep -q "RESULT: PASS" "$LOGS/check.log" || fail "check did not end in RESULT: PASS" check.log
tail -n 2 "$LOGS/check.log"
echo "== 7/7 selftest quick (installs numpy, scipy, Pillow if missing) =="
if ! python3 -I -c "import numpy, scipy, PIL" 2>/dev/null; then
  echo "installing Python helpers: numpy scipy pillow (binary wheels only)"
  python3 -m pip install --only-binary=:all: numpy scipy pillow >"$LOGS/pip.txt" 2>&1 \
    || python3 -m pip install --user --only-binary=:all: numpy scipy pillow >>"$LOGS/pip.txt" 2>&1 \
    || python3 -m pip install --break-system-packages --only-binary=:all: numpy scipy pillow >>"$LOGS/pip.txt" 2>&1 \
    || fail "pip could not install numpy scipy pillow" pip.txt
fi
python3 -I "$WORK/ricks-tools/selftest.py" quick --work "$WORK/my-shorts" --skill "$SKILL_DIR" | tee "$LOGS/selftest.txt"
grep -q "VERDICT: OK" "$LOGS/selftest.txt" || fail "selftest verdict is not OK" selftest.txt
echo "INSTALL OK  (working copy: $WORK/my-shorts, tools: $WORK/ricks-tools, render flags: $WORK/render.env)"
