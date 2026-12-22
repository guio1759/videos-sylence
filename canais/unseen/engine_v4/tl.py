import json,numpy as np
from scipy.io import wavfile
from story import L; from voz import f
def dur(t):
    if not t: return 0,0,0
    sr,x=wavfile.read(f(t)); x=np.abs(x/32768); i=np.where(x>.012)[0]; return i[0]/sr-.02,(i[-1]-i[0])/sr+.08,sr
T=.4; S=[];V=[]
for t,sh,g,lb in L:
    o,d,_=dur(t); a=T; pre=.35 if t else 0
    V.append(dict(t=t,at=T+pre-max(0,o),d=d)); tot=pre+d+g; w=sum(q for _,q in sh); x=a
    for i,(n,q) in enumerate(sh): e=x+tot*q/w; S.append(dict(n=n,a=round(x*12)/12,b=round(e*12)/12,lb=lb if i==0 else None)); x=e
    T=a+tot
json.dump(dict(shots=S,voice=V,total=round(T*12)/12),open('tl.json','w'),indent=0); print(T/60, sum(s['b']-s['a'] for s in S if s['n'][0].islower()))
