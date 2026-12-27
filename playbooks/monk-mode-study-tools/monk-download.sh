export PATH="$HOME/.deno/bin:$PATH"
D="$HOME/Downloads/ricks-study/monk"
mkdir -p "$D/full" "$D/small" && cd "$D" || { echo "STOP: cannot make folder"; exit 1; }
YT=""
for c in "$HOME/yt-venv/bin/yt-dlp" "$(command -v yt-dlp)" "$HOME/Downloads/ricks-clips-cuts/yt-dlp" "$HOME/Downloads/yt-dlp"; do
  if [ -n "$c" ] && [ -x "$c" ]; then YT="$c"; break; fi
done
[ -z "$YT" ] && { echo "STOP: yt-dlp not found"; exit 1; }
FF="$(command -v ffmpeg)"
[ -z "$FF" ] && FF="$(find "$HOME/Downloads" -maxdepth 4 -type f -name ffmpeg 2>/dev/null | head -1)"
[ -z "$FF" ] && { echo "STOP: ffmpeg not found"; exit 1; }
n=0
for id in ZBOrlg7_YV0 spITWqYE53Y cOPd3TmhWzQ 6iiUZwkPnu8; do
  n=$((n+1))
  [ -s "small/monk$n.mp4" ] && continue
  echo "== video $n of 4 =="
  "$YT" --remote-components ejs:github --sleep-interval 5 -S "res:480,vcodec:h264" -f "bv*[ext=mp4],ba[ext=m4a]" -o "full/%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id" </dev/null || { echo "STOP: download failed at video $n"; break; }
  "$FF" -nostdin -y -hide_banner -loglevel error -i "full/$id.mp4" -i "full/$id.m4a" -map 0:v -map 1:a -vf "scale=640:-2" -c:v libx264 -crf 22 -preset veryfast -c:a aac -b:a 96k -movflags +faststart "small/part.mp4" && mv "small/part.mp4" "small/monk$n.mp4" || { echo "STOP: shrink failed at video $n"; break; }
done
ls -l small
echo "FINISHED: $(ls small/monk*.mp4 2>/dev/null | wc -l) of 4"
open small
