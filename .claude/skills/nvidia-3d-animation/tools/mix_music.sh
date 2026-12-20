#!/usr/bin/env bash
# mix_music.sh: duck the music bed under the voice, add it to the voice+SFX mix, master to -14 LUFS / -1.6 dBTP (lands
# about -1.2 dBFS after AAC), then mux onto the already-rendered MP4 with the picture copied (never re-encoded).
# Usage: bash mix_music.sh <music_bed.wav> <vo.wav> <mix.wav (voice+sfx)> <video_nomusic.mp4> <out.mp4> [music_gain_db=-10]
set -euo pipefail
BED=$1 VO=$2 MIX=$3 IN=$4 OUT=$5 G=${6:--10}; W=$(mktemp -d)
ffmpeg -y -v error -i "$BED" -i "$VO" -i "$MIX" -filter_complex \
 "[1:a]aformat=channel_layouts=stereo[key];[0:a]volume=${G}dB[m];[m][key]sidechaincompress=threshold=0.015:ratio=6:attack=30:release=450:makeup=1[md];[2:a][md]amix=inputs=2:normalize=0:duration=first[mx]" \
 -map "[mx]" "$W/pre.wav"
J=$(ffmpeg -v info -i "$W/pre.wav" -af loudnorm=I=-14:TP=-1.6:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
M=$(python3 -c 'import sys,json;d=json.loads(sys.argv[1]);print("measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s"%(d["input_i"],d["input_tp"],d["input_lra"],d["input_thresh"],d["target_offset"]))' "$J")
ffmpeg -y -v error -i "$W/pre.wav" -af "loudnorm=I=-14:TP=-1.6:LRA=11:$M:linear=true,aresample=48000" -c:a pcm_s16le "$W/final.wav"
ffmpeg -y -v error -i "$IN" -i "$W/final.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest "$OUT"
ffmpeg -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 "$OUT"
ffmpeg -v error -i "$OUT" -f null - && echo "DECODE-OK -> $OUT"
rm -rf "$W"
