#!/bin/bash
# junta blocos + remendos + som -> /home/claude/ese/final.mp4 (< 100 MB, 2 passadas)
cd /home/claude/ese; while [ ! -f p/fim ]; do sleep 2; done
ls r/??.mp4 | sed "s#^#file '#;s#\$#'#" > lista.txt; I="-f concat -safe 0 -i lista.txt"; F="[0:v]setpts=PTS-STARTPTS[v0]"; n=0
while read a b; do n=$((n+1)); I="$I -i p/$n.mp4"; F="$F;[$n:v]setpts=PTS-STARTPTS+$a/TB[q$n];[v$((n-1))][q$n]overlay=enable='between(t,$a-0.005,$b-0.02)':eof_action=pass[v$n]"; done < trechos.txt
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 mix.wav); BR=$(python3 -c "print(int(93e6*8/$D/1000-132))")
ffmpeg -y -loglevel error $I -filter_complex "$F;[v$n]hqdn3d=1.5:1.5:4:4,format=yuv420p[o]" -map "[o]" -c:v libx264 -preset fast -crf 12 -r 30 meio.mp4 || exit 1
for p in 1 2; do ffmpeg -y -loglevel error -i meio.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v ${BR}k -maxrate 6M -bufsize 12M -pass $p -passlogfile pl -g 60 -c:a aac -b:a 128k -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -shortest $([ $p = 1 ] && echo "-f mp4 /dev/null" || echo final.mp4); done
ffmpeg -y -loglevel error -i final.mp4 -vf scale=1280:-2 -c:v libx264 -preset veryfast -b:v 480k -maxrate 1.6M -bufsize 3M -c:a aac -b:a 96k -movflags +faststart leve.mp4; echo FIM > junta.fim
