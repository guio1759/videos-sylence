#!/bin/bash
# prev.sh ids... ("todos") : folha de contato
cd /home/claude/e3d; export NODE_PATH=/opt/node22/lib/node_modules; rm -f /home/claude/ese/f/q_*.jpg
T=$(python3 - "$@" <<'P'
import json,sys
d=json.load(open('/home/claude/e3d/dados.json'))['segs'];a=sys.argv[1:];O=open('/home/claude/ese/f/idx.txt','w')
for i,s in enumerate(d):
    if a[0]!='todos' and s['id'] not in a: continue
    e=d[i+1]['a']-(2.3 if d[i+1]['cap'] else 0) if i+1<len(d) else s['b']+6
    for f in (.12,.45,.72,.97): O.write(f"{round(s['a']+(e-s['a'])*f,2)} {s['id']}\n");print(round(s['a']+(e-s['a'])*f,2),end=',')
P
)
node captura.js pub frames ${T%,} /home/claude/ese/f/q 2>&1 | grep -v 'GL Driver' | sort | uniq -c | head -20
python3 - <<'P'
from PIL import Image,ImageDraw
import glob
L=[l.split() for l in open('/home/claude/ese/f/idx.txt') if l.strip()]
W=480;H=270;n=24
for o in glob.glob('/home/claude/ese/f/S*.jpg'):
    import os;os.remove(o)
for k in range(0,len(L),n):
    S=Image.new('RGB',(W*4,H*((min(n,len(L)-k)+3)//4)))
    for j,(t,i) in enumerate(L[k:k+n]):
        t=str(float(t)).rstrip('0').rstrip('.') if float(t)==int(float(t)) else str(float(t))
        try: im=Image.open(f'/home/claude/ese/f/q_{t}.jpg').resize((W,H))
        except Exception as e: print(e);continue
        ImageDraw.Draw(im).text((4,254),f'{i} {t}',fill='yellow');S.paste(im,(j%4*W,j//4*H))
    S.save(f'/home/claude/ese/f/S{k//n:02d}.jpg',quality=85)
P
