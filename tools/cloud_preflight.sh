#!/usr/bin/env bash
# Cloud preflight: can this machine run the Rick's Clips kit? Prints a report; changes nothing outside ./preflight-work.
# Usage: bash tools/cloud_preflight.sh        (about 5-12 minutes, $0)
set -u
# Cloud containers reach the internet only through a proxy; Node's built-in fetch ignores it unless this is set.
[ -n "${HTTPS_PROXY:-}${https_proxy:-}" ] && export NODE_USE_ENV_PROXY=1
OUT="$PWD/preflight-report.txt"; : > "$OUT"
say() { echo "$*" | tee -a "$OUT"; }
say "== 1 machine =="
say "cpu cores: $(nproc)"; say "memory: $(free -m | awk '/Mem:/{print $2" MB total, "$7" MB free"}')"
say "disk free: $(df -h / | awk 'NR==2{print $4}')"
say "node: $(node -v 2>&1)  python: $(python3 -V 2>&1)  git: $(git --version 2>&1)"
say "ffmpeg: $(command -v ffmpeg || echo MISSING)"
say "chrome: ${CHROME_PATH:-unset} -> $(${CHROME_PATH:-google-chrome} --version 2>&1 | head -1)"
say "== 2 hosts (OPEN = reachable, BLOCKED = needs adding to Allowed domains) =="
for h in registry.npmjs.org nodejs.org github.com raw.githubusercontent.com dl.polyhaven.org storage.googleapis.com; do
  code=$(curl -sS -o /dev/null -m 20 -w "%{http_code}" "https://$h/" 2>/dev/null || true)
  case "$code" in 000|"") say "$h: BLOCKED";; *) say "$h: OPEN (http $code)";; esac
done
say "== 3 ffmpeg (installed only if missing) =="
if ! command -v ffmpeg >/dev/null 2>&1; then
  (timeout 240 apt-get install -y -qq ffmpeg >/tmp/ffmpeg_install.log 2>&1 || timeout 240 sh -c 'apt-get update -qq && apt-get install -y -qq ffmpeg' >>/tmp/ffmpeg_install.log 2>&1)
  say "ffmpeg after install try: $(command -v ffmpeg || echo STILL MISSING)"; tail -n 3 /tmp/ffmpeg_install.log | tee -a "$OUT"
fi
say "== 4 WebGL in headless Chrome (the kit draws its 3D world with it) =="
mkdir -p preflight-work; cat > preflight-work/gl.html <<'HTML'
<!doctype html><body><pre id=o>pending</pre><script>
var c=document.createElement('canvas');var g=c.getContext('webgl2')||c.getContext('webgl');
document.getElementById('o').textContent=g?('WEBGL OK '+g.getParameter(g.VERSION)):'WEBGL MISSING';
</script>
HTML
CH="${CHROME_PATH:-google-chrome}"
r=$(timeout 60 "$CH" --headless=new --no-sandbox --disable-gpu --use-angle=swiftshader --enable-unsafe-swiftshader --virtual-time-budget=3000 --dump-dom "file://$PWD/preflight-work/gl.html" 2>/dev/null | grep -o "WEBGL [A-Za-z0-9 .()]*" | head -1)
say "result: ${r:-NO ANSWER}"
say "== 5 kit install + selftest full (10-frame timing) =="
S=$(date +%s)
bash .claude/skills/ricks-clips/install.sh preflight-work/ricks-work > preflight-work/install.log 2>&1; say "install exit $? ($(( $(date +%s)-S )) s); last line: $(tail -n 1 preflight-work/install.log)"
cp -R .claude/skills/ricks-clips/tools preflight-work/ricks-tools 2>/dev/null
S=$(date +%s)
python3 -I preflight-work/ricks-tools/selftest.py full --work preflight-work/ricks-work/my-shorts --skill .claude/skills/ricks-clips > preflight-work/selftest.log 2>&1
say "selftest ($(( $(date +%s)-S )) s):"; grep -E "VERDICT|sec|per frame|ESTIMATE|FAIL|LIMITED" preflight-work/selftest.log | tail -n 8 | tee -a "$OUT"
say "== done: report saved in preflight-report.txt =="
