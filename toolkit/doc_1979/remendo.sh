#!/bin/bash
# re-renderiza os trechos de /home/claude/ese/trechos.txt (início fim) -> p/N.mp4
cd /home/claude/e3d; export NODE_PATH=/opt/node22/lib/node_modules; rm -f /home/claude/ese/p/*; while [ ! -f /home/claude/ese/r/fim ]; do sleep 3; done
awk '{print NR,$1,$2}' /home/claude/ese/trechos.txt | xargs -P2 -L1 bash -c 'node captura.js pub video $1 $2 /home/claude/ese/p/$0.mp4 > /home/claude/ese/p/$0.log 2>&1'
echo FIM > /home/claude/ese/p/fim
