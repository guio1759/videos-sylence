import sys,json; sys.path.insert(0,'/home/claude/v5'); sys.path.insert(0,'/home/claude/v5/sh')
import types; from story6 import SH
m=types.ModuleType('story'); m.L=[(t,s,g,None) for q in SH.values() for t,s,g in q['L']]; sys.modules['story']=m
import os; os.chdir('/home/claude/v5'); import voz,numpy as np; from scipy.io import wavfile
import concurrent.futures as cf
with cf.ThreadPoolExecutor(4) as e: list(e.map(voz.one,[x[0] for x in m.L]))
allS=[]
for k,q in SH.items():
    T=0;S=[];V=[]
    for t,sh,g in q['L']:
        sr,x=wavfile.read(voz.f(t)); i=np.where(np.abs(x/32768)>.012)[0]; o,d=i[0]/sr-.02,(i[-1]-i[0])/sr+.08; pre=.08 if T==0 else .15; V.append(dict(t=t,at=T+pre-max(0,o),d=d,s=T+pre)); tot=pre+d+g; a=T
        for n,w in sh: S.append(dict(n=n,a=round(a*12)/12,b=round((a+tot*w)*12)/12,lb=None)); a+=tot*w
        T+=tot
    json.dump(dict(shots=S,voice=V,total=S[-1]['b']),open(f'sh/tl{k}.json','w')); print(k,round(T,1)); 
