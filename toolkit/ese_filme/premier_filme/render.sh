#!/bin/bash
# blocos de 30 s, 2 processos, pula os prontos. ~12 min para 8:30
cd /home/claude/e2d; export NODE_PATH=/opt/node22/lib/node_modules; mkdir -p /home/claude/ese/r; rm -f /home/claude/ese/r/fim
D=$(python3 -c "import json;print(json.load(open('dados.json'))['segs'][-1]['b']+13)")
python3 -c "
D=$D;k=0
while k*30<D: print(k, k*30, min(D,(k+1)*30)); k+=1" | xargs -P2 -L1 bash -c 'o=/home/claude/ese/r/$(printf %02d $0).mp4; [ -s $o ] || { node captura.js pub video $1 $2 $o.tmp.mp4 > /home/claude/ese/r/$0.log 2>&1 && mv $o.tmp.mp4 $o; }'
echo FIM > /home/claude/ese/r/fim
