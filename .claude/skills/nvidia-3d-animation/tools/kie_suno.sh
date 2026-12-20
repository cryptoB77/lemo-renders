#!/usr/bin/env bash
# kie_suno.sh: one instrumental Suno V5 generation through Kie.ai (2 versions back). 12 Kie credits = $0.06 per call
# (measured 2026-12-11). Needs api.kie.ai + tempfile.aiquickdraw.com allowed and the Kie key saved as an environment
# network secret (the proxy injects it; the header below is a placeholder). PRICE IT AND GET THE OWNER'S YES FIRST.
# Usage: bash kie_suno.sh <out_dir> <cue_letter> "<title>" "<style prompt>"
set -euo pipefail
D=$1 K=$2 TITLE=$3 STYLE=$4; mkdir -p "$D"; A="Authorization: Bearer proxy-injected"
python3 -c 'import json,sys;json.dump({"customMode":True,"instrumental":True,"model":"V5","title":sys.argv[1],"style":sys.argv[2],"prompt":"","callBackUrl":"https://example.com/cb"},open(sys.argv[3],"w"))' "$TITLE" "$STYLE" "$D/req_$K.json"
B0=$(curl -s -m 30 -H "$A" https://api.kie.ai/api/v1/chat/credit | python3 -c 'import sys,json;print(json.load(sys.stdin)["data"])')
ID=$(curl -s -m 60 -X POST https://api.kie.ai/api/v1/generate -H "$A" -H "Content-Type: application/json" --data @"$D/req_$K.json" | python3 -c 'import sys,json;print(json.load(sys.stdin)["data"]["taskId"])')
echo "$K=$ID" >> "$D/tasks.txt"; echo "task $ID (balance before $B0)"
for i in $(seq 1 60); do
  R=$(curl -s -m 30 -H "$A" "https://api.kie.ai/api/v1/generate/record-info?taskId=$ID"); echo "$R" > "$D/rec_$K.json"
  ST=$(echo "$R" | python3 -c 'import sys,json;print(json.load(sys.stdin)["data"]["status"])')
  [ "$ST" = SUCCESS ] && break; case $ST in *FAIL*|*ERROR*) echo "FAILED: $R"; exit 1;; esac; sleep 10
done
python3 -c 'import json,sys;d=json.load(open(sys.argv[1]))["data"]["response"]["sunoData"];[print(j,x["duration"],x["audioUrl"]) for j,x in enumerate(d)]' "$D/rec_$K.json" | while read j dur u; do curl -s -m 180 -o "$D/cue_$K$j.mp3" "$u"; echo "cue_$K$j.mp3 ${dur}s"; done
B1=$(curl -s -m 30 -H "$A" https://api.kie.ai/api/v1/chat/credit | python3 -c 'import sys,json;print(json.load(sys.stdin)["data"])')
echo "charged: $(python3 -c "print(round($B0-$B1,2))") credits (balance $B1)"
