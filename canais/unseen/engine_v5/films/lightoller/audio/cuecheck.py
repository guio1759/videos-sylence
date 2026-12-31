"""per effect: when, over speech?, how loud it really is in the mix against what else is there"""
import json,numpy as np,soundfile as sf
import mix as M
fx,_=sf.read(M.A+'stems/fx.flac',dtype='float32'); be=sum(sf.read(M.A+f'stems/{n}.flac',dtype='float32')[0] for n in('bed','music')); lf=M.lev(fx,.1); lb=M.lev(be,.4); v,_=sf.read(M.A+'stems/voice.flac',dtype='float32'); lv=M.lev(v,.1)
W=[(q['t0'],q['t1'],q['w']) for b in M.TL['beats'] if b['speech'] for q in b['speech']['words']]
for c in M.CU:
    if c['type']!='fx': continue
    t=M.tm(c); x=M.load(c['file']); d=min(c.get('dur',9e9),len(x)/M.SR/c.get('pitch',1)); i,j=int(t*100),int((t+min(d,2.5))*100); k=i+int(np.argmax(lf[i:j])) if j>i else i; ov=[w for a,b,w in W if a<t+min(d,.6) and b>t]
    f=''
    if lf[k]<lb[k]+2: f+=' WEAK'
    if ov and lf[k]>-34: f+=' BUSY'
    if lf[k]>-22: f+=' LOUD'
    print(f"{c['id']:14s}{c['beat']} +{c['offset']:5.2f} t{t:6.1f} pk@{k/100-t:4.2f} fx {lf[k]:5.1f} bed {lb[k]:5.1f}{f:12s} {'over: '+' '.join(ov) if ov else ''}")
