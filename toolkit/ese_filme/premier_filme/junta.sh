#!/bin/bash
# junta blocos + som -> /home/claude/ese/final.mp4 (< 100 MB, 2 passadas; começo com mais bitrate)
cd /home/claude/ese; rm -f junta.fim; ls r/??.mp4 | sed "s#^#file '#;s#\$#'#" > lista.txt
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 mix.wav); BR=$(python3 -c "print(int(92e6*8/$D/1000-165))")
for p in 1 2; do ffmpeg -y -loglevel error -f concat -safe 0 -i lista.txt -i mix.wav -map 0:v -map 1:a -vf "hqdn3d=1:1:3:3,format=yuv420p" -c:v libx264 -preset medium -b:v ${BR}k -maxrate 7M -bufsize 14M -x264-params "zones=0,450,b=2.2" -pass $p -passlogfile pl -g 60 -c:a aac -b:a 160k -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -shortest $([ $p = 1 ] && echo "-f mp4 /dev/null" || echo final.mp4); done
ffmpeg -y -loglevel error -i final.mp4 -vf scale=1280:-2 -c:v libx264 -preset veryfast -b:v 480k -maxrate 2M -bufsize 4M -c:a aac -b:a 96k -movflags +faststart leve.mp4; echo FIM > junta.fim
