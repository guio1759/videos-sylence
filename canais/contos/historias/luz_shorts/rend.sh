#!/bin/bash
# rend.sh N : 4 pedaços, 2 por vez, tenta de novo se cair; junta com o som
cd /home/claude/c2; N=$1; K=4
one(){ for t in 1 2 3; do python3 sh2.py part $N $1 $K > /tmp/v1/p${N}_$1.log 2>&1 && return; echo "retry $N $1" >> /tmp/v1/rend.log; done; }
export -f one; export N K; printf '%s\n' 0 1 2 3 | xargs -P 2 -I{} bash -c 'one {}'
rm -f /tmp/v1/l$N.txt; for i in 0 1 2 3; do echo "file r${N}_$i.mp4" >> /tmp/v1/l$N.txt; done
python3 sh2.py mux $N > /tmp/v1/som$N.log 2>&1; cd /tmp/v1; ffmpeg -v error -y -f concat -safe 0 -i l$N.txt -i a$N.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 44100 -af "loudnorm=I=-17:TP=-4.6,aresample=44100,pan=stereo|c0=c0|c1=c0" -movflags +faststart -shortest Luz_vampira_v3_short$N.mp4 && echo "feito $N $(date +%T)" >> /tmp/v1/rend.log
