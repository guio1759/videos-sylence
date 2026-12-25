#!/bin/bash
# render.sh [ids de blocos]: blocos de 30 s, 2 processos, pula os prontos
cd /home/claude/e3d; export NODE_PATH=/opt/node22/lib/node_modules; mkdir -p /home/claude/ese/r
python3 -c "
D=557.7;k=0
while k*30<D: print(k, k*30, min(D,(k+1)*30)); k+=1" | xargs -P2 -L1 bash -c 'o=/home/claude/ese/r/$(printf %02d $0).mp4; [ -s $o ] || { node captura.js pub video $1 $2 $o.tmp.mp4 > /home/claude/ese/r/$0.log 2>&1 && mv $o.tmp.mp4 $o; }'
echo FIM > /home/claude/ese/r/fim
