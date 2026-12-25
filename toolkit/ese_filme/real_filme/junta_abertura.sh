#!/bin/bash
cd /home/claude/ese; rm -f junta.fim; read A B < AB
F="[1:v]setpts=PTS-STARTPTS[a];[2:v]setpts=PTS-STARTPTS+$A/TB[b];[0:v][a]overlay=enable='lt(t,16.49)':eof_action=pass[x];[x][b]overlay=enable='between(t,$A-0.005,$B-0.02)':eof_action=pass,format=yuv420p[v]"
for p in 1 2; do ffmpeg -y -loglevel error -i meio.mp4 -i p/ab1.mp4 -i p/ab2.mp4 -i mix.wav -filter_complex "$F" -map "[v]" -map 3:a -c:v libx264 -preset slow -b:v 1215k -maxrate 9M -bufsize 18M -x264-params "zones=0,495,b=3.2" -pass $p -passlogfile pl2 -g 60 -c:a aac -b:a 128k -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -shortest $([ $p = 1 ] && echo "-f mp4 /dev/null" || echo final2.mp4); done
ffmpeg -y -loglevel error -i final2.mp4 -t 40 -c copy comeco.mp4; echo FIM > junta.fim
