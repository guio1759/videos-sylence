import re,rend,sys
from collections import Counter
import roteiro,shorts_rot
nz=rend.nz
def chk(files,scenes):
    src=''.join(open(f).read() for f in files); 
    for m in re.split(r'\n(?=def |s_\w+=)',src):
        h=re.match(r'def s_(\w+)\(',m)
        if not h or h[1] not in scenes: continue
        ws=[nz(w) for w in scenes[h[1]].split()]; c=Counter(ws)
        for a in re.finditer(r"A\('([^']+)'(?:,(\d+))?",m) :
            w=nz(a[1]); n=int(a[2] or 0)
            if c[w]>1 and a[2] is None:
                k=[i for i,x in enumerate(ws) if x==w]; print(h[1],repr(a[1]),c[w],'x ->',[' '.join(scenes[h[1]].split()[max(0,i-2):i+3]) for i in k])
S={}
for c in roteiro.CAPS:
    for a,b in c[4]: S[a]=S.get(a,'')+' '+b.replace('[V2] ','')
chk(['cen0.py','cen1.py','cen2.py','cen6.py'],S); print('---- shorts')
S={}
for c in shorts_rot.SHORTS:
    for a,b in c[4]:
        if a!='end': S[a]=S.get(a,'')+' '+b
chk(['cenasp.py'],S)
