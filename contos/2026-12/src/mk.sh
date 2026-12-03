#!/bin/bash
# mk.sh short N | mk.sh long
cd /home/claude/cs
if [ "$1" = short ]; then n=$(( $2 + 1 )); b=out/cap$n; python3 render.py short $2 && python3 mix2.py ${b}_tl.json ${b}_a.wav && ffmpeg -loglevel error -y -i ${b}_v.mp4 -i ${b}_a.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ${b}.mp4
else b=out/longo; python3 render.py long && python3 mix2.py ${b}_tl.json ${b}_a.wav long && ffmpeg -loglevel error -y -i ${b}_v.mp4 -i ${b}_a.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ${b}.mp4; fi
echo done $*
