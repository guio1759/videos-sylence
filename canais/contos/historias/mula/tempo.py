# monta a narração (narr.wav), os tempos (tempo.json: segs, palavras, slots) e a boca de cada personagem
import json,sys,numpy as np,soundfile as sf,re
sys.path.insert(0,'/home/claude/mula'); from roteiro import R; A=json.load(open('alin.json')); G=json.load(open('grupos.json')); SR=48000; H=[sf.read(f'voz/h{i}.wav',dtype='float32')[0] for i in range(8)]; Q={a:b for a,b,_ in R}
def rms(x,h=480): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
E=[rms(h) for h in H]
def corte(gi,a,b):  # limite no ponto mais silencioso entre a fala a e a b
    i,j=int(a*100),max(int(a*100)+1,int(b*100)); return (i+int(np.argmin(np.convolve(E[gi][i:j],np.ones(5)/5,'same'))))/100
LIM={}
for gi,ids in enumerate(G):
    for k,i in enumerate(ids):
        a=0 if k==0 else LIM[ids[k-1]][1]; b=len(H[gi])/SR if k==len(ids)-1 else corte(gi,A[i]['t1'],max(A[i]['t1']+.05,A[ids[k+1]]['t0'])); LIM[i]=[a,b]
MAXP={'N':.62,'P':.6,'M':.5,'D':.5,'R':.8}
def fala(i,w0=None,w1=None):
    gi=A[i]['g']; a,b=LIM[i]; ws=A[i]['ws']
    if w0 is not None: a=corte(gi,ws[w0-1][2],ws[w0][1])
    if w1 is not None: b=corte(gi,ws[w1-1][2],ws[w1][1])
    e=E[gi][int(a*100):int(b*100)]; lim=max(.004,np.percentile(e,95)*.035); on=np.where(e>lim)[0]; s,f=max(0,on[0]-7),min(len(e),on[-1]+22); vivo=e>lim; keep=np.ones(len(e),bool); keep[:s]=False; keep[f:]=False; k=s
    while k<f:
        if not vivo[k]:
            j=k
            while j<f and not vivo[j]: j+=1
            m=int(MAXP[Q[i]]*100)
            if j-k>m: keep[k+m//2:j-(m-m//2)]=False
            k=j
        else: k+=1
    x=H[gi][int(a*100)*480:]; ix=np.where(keep)[0]; out=[]; mp={}
    pr=None
    for run in np.split(ix,np.where(np.diff(ix)>1)[0]+1):
        q=x[run[0]*480:(run[-1]+1)*480].copy(); n=min(240,len(q)//2); q[:n]*=np.linspace(0,1,n); q[-n:]*=np.linspace(1,0,n); out.append(q)
    y=np.concatenate(out); ac=np.cumsum(keep)/100
    pt=lambda t: float(ac[min(len(ac)-1,max(0,int((t-a)*100)))]); W=[[w[0],pt(w[1]),pt(w[2])] for w in ws[w0 or 0:w1] if w[1] is not None]; return y,W
i3=[w[0] for w in A['i3']['ws']]; c3=i3.index('ele')
# sequência: (id | SLOT, duração do slot | respiro depois)
SEQ=[('START',2.4),'o1','o2','o3','o4',('JUMP',2.0),('TITULO',4.2),'a1','a2','a3','a3b','r0',('R0B',.8),'a4','p1','a5',('RESP1',.5),'b1','b2','d1','m1','d2','m2','d3','m3','b3',('RESP2',.7),'c1',('COPO',3.4),'c2',('PASSA',3.6),'c3','c4',('CHORO',4.2),'c5',('VAI',2.6),'e1','m4','e2','e3','e4',('CABECA',1.7),'f1',('NAVE',1.5),'d4','f2','p2','p2b','f3',('RESP3',1.2),'g1','g1b','g2',('RUA',2.0),'g3','g4',('MONTA',6.2),'d5',('RELINCHO',2.8),'h1',('CORRE',5.0),'h2',('CASCOS',5.0),'h3',('CHORO2',2.6),'m5','h5',('MAE',2.0),'h6','h7',('OLHOS',1.6),'h8',('FITA',3.0),'i1',('EMPINA',3.2),'i2','m6','i3a','ECO_r0','i3b','d6',('ROSA',3.2),'i4',('PUXA',3.8),('SOLTA',4.6),'j1','r1',('ABRACO',4.0),'j2','j3','k1',('FREIO',2.8),'k2','k2b','ECO_p2b','p4',('PORTA',3.6),('SINO',4.0),'k2c','k3',('MESA',1.6),'k4','k5',('JUMP2',2.3),'z1',('FIM',2.2),'w1','w2',('END',5.0)]
GAP={'o1':.55,'o2':.5,'o3':.55,'o4':.35,'a2':.4,'a3':.5,'a3b':.35,'a4':.3,'p1':.5,'b2':.5,'d1':.35,'m1':.25,'d2':.3,'m2':.45,'d3':.5,'m3':.5,'c4':.2,'e4':.12,'f2':.45,'p2':.45,'g4':.05,'m5':.55,'h7':.1,'i3b':.12,'ECO_r0':.35,'d6':.05,'ECO_p2b':.3,'k5':.05,'k4':.6,'z1':.3,'w1':.5}
t=0; Y=[]; S={}; WW={}; tr={}; T=[]
for s in SEQ:
    if isinstance(s,tuple): S[s[0]]=[t,t+s[1]]; t+=s[1]; continue
    eco=s.startswith('ECO_'); b=s[4:] if eco else s; y,W=fala('i3',None,c3) if s=='i3a' else fala('i3',c3) if s=='i3b' else fala(b); d=len(y)/SR; S[s]=[t,t+d]; WW[s]=[[w,round(t+a,3),round(t+c,3)] for w,a,c in W]; T.append((s,Q['i3' if s[:2]=='i3' else b],t,y,eco)); t+=d+GAP.get(s,.42)
TOT=t; N=int(TOT*SR)+SR; tr={k:np.zeros(N,np.float32) for k in ('voz','eco')}
for s,q,t0,y,eco in T:
    r=np.sqrt((y[np.abs(y)>.01]**2).mean()); y=y*min(6,(.10 if s not in('d6','m5','p4','m6') else .125)/r); y=np.tanh(y*1.1)/1.1; k=int(t0*SR); tr['eco' if eco else 'voz'][k:k+len(y)]+=y
sf.write('voz.wav',tr['voz'],SR); sf.write('eco.wav',tr['eco'],SR)
# boca: abertura por quadro de 1/48 s
L={}
for s,q,t0,y,eco in T:
    if q=='N' or eco: continue
    e=rms(y,1000); e=e/np.percentile(e,92); f=np.abs(np.fft.rfft(np.stack([np.pad(y,(0,2000))[i*1000:i*1000+2000]*np.hanning(2000) for i in range(len(e))]),axis=1)); fr=np.fft.rfftfreq(2000,1/SR); alto=(f[:,(fr>1800)&(fr<4500)].sum(1))/(f[:,(fr>200)&(fr<1000)].sum(1)+1e-6); alto=np.clip(alto/ (np.median(alto)+1e-6),.4,2.2); ab=np.clip(e,0,1.15)**.75*.62; ab[e<.08]=0; ab=np.convolve(ab,[.25,.5,.25],'same'); la=.78+.24*np.clip(alto,.4,2)/1.4; la=np.convolve(la,np.ones(3)/3,'same')
    L.setdefault(q,[]).append([round(t0,3),[round(float(v),2) for v in ab],[round(float(v),2) for v in la]])
json.dump(dict(total=round(TOT,3),segs={k:[round(a,3),round(b,3)] for k,(a,b) in S.items()},words=WW,lab=L),open('tempo.json','w'))
print('total',round(TOT,1)); print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k,(a,b) in S.items()))
