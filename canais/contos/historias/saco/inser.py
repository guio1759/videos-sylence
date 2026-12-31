# encaixa a cena EXTRA (filmada no fim do tempo.json) no meio do filme: tempo_m.json, voz_m.wav, eco_m.wav
import json,math,numpy as np,soundfile as sf
C=197.20; J=json.load(open('tempo.json')); G=J['segs']; X0,X1=G['EXTRA']; f=lambda x:math.ceil(x*24-1e-6); FC=f(C); FX0,FX1=f(X0),f(X1); K=FX1-FX0; D=K/24
m=lambda t:t+D if t>=C-.2 else t
G2={}
for k,(a,b) in G.items():
    if k!='EXTRA': G2[k]=[m(a),m(b)]
    if k=='c6': G2['EXTRA']=[FC/24,FC/24+D]
W={k:[[w,m(a),m(b)] for w,a,b in v] for k,v in J['words'].items()}; W['EXTRA']=[]
json.dump(dict(total=X0+D,segs=G2,words=W,lab={},D=D,FC=FC,FX0=FX0,FX1=FX1),open('tempo_m.json','w'))
nv,SR=sf.read('voz/n48.wav',dtype='float32'); y=nv[int(33.10*SR):int(38.25*SR)].copy(); y[:480]*=np.linspace(0,1,480); y[-4800:]*=np.linspace(1,0,4800); y*=.10/np.sqrt((y[np.abs(y)>.01]**2).mean()); y=np.tanh(y*1.1)/1.1
for n in ('voz','eco'):
    v,_=sf.read(n+'.wav',dtype='float32'); i=int(round(FC/24*SR)); z=np.zeros(int(round(D*SR)),np.float32)
    if n=='voz': q=y[:len(z)+4000]; z=np.zeros(len(z),np.float32); q=q[:len(z)-int(.1*SR)]; z[int(.1*SR):int(.1*SR)+len(q)]=q
    sf.write(n+'_m.wav',np.concatenate([v[:i],z,v[i:]]),SR)
print(K,D,G2['EXTRA'],G2['c7'],X0+D)
for k in ('a1','a4','a6','b4','c2','h1','c4','EXTRA','c9','d2','d4','h3','d6','e1','b13','f1','g1','g4','z1'): print(k,'%d:%02d'%divmod(int(G2[k][0]),60),end=' ')
