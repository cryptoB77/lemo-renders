set -e
for v in A B; do python3 audio.py $v; done
python3 render.py A clip > la.txt 2>&1 & p=$!; python3 render.py B clip > lb.txt 2>&1; wait $p; cat la.txt lb.txt
L="alimiter=attack=2:release=60:level=false:limit"
for v in A B; do ffmpeg -v error -y -i a$v.wav -af "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=160,aresample=192000,$L=0.35,aresample=48000" m$v.wav
G=$(ffmpeg -hide_banner -nostats -i m$v.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -n 1 | awk '{print -14-$2}')
ffmpeg -v error -y -i pic$v.mp4 -i m$v.wav -af "volume=${G}dB,aresample=192000,$L=0.72,aresample=48000" -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart monk-pace-$v.mp4
ffmpeg -hide_banner -nostats -i monk-pace-$v.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -n 2; ffprobe -v error -show_entries format=duration,size -of csv=p=0 monk-pace-$v.mp4; done
