#!/bin/bash
# previa.sh todos | ids... : folhas de contato em /home/claude/ese/f (4 quadros por frase)
cd /home/claude/e2d; export NODE_PATH=/opt/node22/lib/node_modules; mkdir -p /home/claude/ese/f; rm -f /home/claude/ese/f/*
T=$(python3 - "$@" <<'P'
import json,sys
d=json.load(open('/home/claude/e2d/dados.json'))['segs'];a=sys.argv[1:];O=open('/home/claude/ese/f/idx.txt','w')
for i,s in enumerate(d):
    if a[0]!='todos' and s['id'] not in a: continue
    e=d[i+1]['a']-(2.3 if d[i+1]['cap'] else 0) if i+1<len(d) else s['b']+6
    for f in (.10,.40,.70,.97): t=round(s['a']+(e-s['a'])*f,2);O.write(f"{t:g} {s['id']}\n");print(f"{t:g}",end=',')
P
)
node captura.js pub frames ${T%,} /home/claude/ese/f/q 2>&1 | grep -v 'GL Driver' | sort | uniq -c | head -30
python3 - <<'P'
from PIL import Image,ImageDraw
L=[l.split() for l in open('/home/claude/ese/f/idx.txt') if l.strip()];W=480;H=270;n=24
for k in range(0,len(L),n):
    S=Image.new('RGB',(W*4,H*((min(n,len(L)-k)+3)//4)))
    for j,(t,i) in enumerate(L[k:k+n]):
        im=Image.open(f'/home/claude/ese/f/q_{t}.jpg').resize((W,H));ImageDraw.Draw(im).text((4,256),f'{i} {t}',fill='yellow');S.paste(im,(j%4*W,j//4*H))
    S.save(f'/home/claude/ese/f/S{k//n:02d}.jpg',quality=88)
P
