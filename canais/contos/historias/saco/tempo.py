# monta a narração (narr.wav), os tempos (tempo.json: segs, palavras, slots) e a boca de cada personagem
import json,sys,numpy as np,soundfile as sf,re
sys.path.insert(0,'/home/claude/saco'); from roteiro import R; A=json.load(open('alinf.json')); G=json.load(open('grupos.json')); SR=48000; H=[sf.read(f'voz/h{i}.wav',dtype='float32')[0] for i in range(9)]; Q={a:b for a,b,_ in R}
def rms(x,h=480): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
E=[rms(h) for h in H]
def corte(gi,a,b):  # limite no ponto mais silencioso entre a fala a e a b
    i,j=int(a*100),max(int(a*100)+1,int(b*100)); return (i+int(np.argmin(np.convolve(E[gi][i:j],np.ones(5)/5,'same'))))/100
LIM={}
for gi,ids in enumerate(G):
    for k,i in enumerate(ids):
        a=0 if k==0 else LIM[ids[k-1]][1]; b=len(H[gi])/SR if k==len(ids)-1 else corte(gi,A[i]['t1'],max(A[i]['t1']+.05,A[ids[k+1]]['t0'])); LIM[i]=[a,b]
MAXP={'N':.62,'M':.5,'B':.5,'T':.6,'H':.75,'V':.5}
def fala(i,w0=None,w1=None):
    gi=A[i]['g']; a,b=LIM[i]; ws=A[i]['ws']
    if w0 is not None: a=corte(gi,ws[w0-1][2],ws[w0][1])
    if w1 is not None: b=corte(gi,ws[w1-1][2],ws[w1][1])
    e=E[gi][int(a*100):int(b*100)]; lim=max(.004,np.percentile(e,95)*.035); on=np.where(e>lim)[0]; s,f=max(0,on[0]-7),min(len(e),on[-1]+22)
    if w0 is None and w1 is None: s=max(s,int((A[i]['t0']-a)*100)-25); f=min(f,int((A[i]['t1']-a)*100)+40)
    vivo=e>lim; keep=np.ones(len(e),bool); keep[:s]=False; keep[f:]=False; k=s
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
# sequência: (id | SLOT, duração do slot | respiro depois)
SEQ=[('START',2.6),'o1','o2','o3','o4',('GRADE',2.2),('TITULO',4.0),'a1',('BRINCA',1.8),'a2','a3',('APITO1',1.1),'b0','a4','m1','m2',('RISO',.5),'a5','a6','t0','b1b','b1',('NOVELA',2.2),'b2',('APITO2',1.6),'b3','b4','b5',('GRITO',1.0),'b6','b7',('POSTES',5.2),'t1','b8','c1','c2',('ARRASTA',3.4),'c3',('TOC',2.6),'h1','b9','h2',('SOMBRA',2.0),'c4','b10',('MONTINHO',1.8),'c5',('PUXA',2.6),'c6','c7',('APITO3',1.5),'c8','c9',('CORRE1',1.4),'d1',('CORRE2',1.2),'d1b',('VIRA1',1.6),'d1c',('SEGUE',1.6),'ECO_t0','d2',('ESTACAO',2.6),'d3','d4',('MAOS',1.8),'t2','b11','d5',('CORDA',3.0),'h3','b12','h4','d6',('FLASH',1.6),'h5','d6b','d7','h6','e1',('COBRA',2.2),'e2',('LEVANTA',6.0),('ARRASTAO',3.8),'e3','e4',('SILENCIO',.8),'b13',('OLHA',1.0),'b14',('PAROU',1.0),'e5',('ENGOLE',6.2),'f1',('CRIANCAS',2.6),'f2',('APITO4',1.4),'b15',('ABRACO',2.6),'f3','f4',('TRILHO',4.4),'g1','m3','g2','g3','ECO_h5','g4','v1',('ECO2',1.0),'g5',('FINAL',4.0),'z1','w1',('END',4.5),('EXTRA',5.4)]
GAP={'o1':.5,'o2':.5,'o3':.55,'o4':.15,'a2':.4,'a3':.2,'b0':.5,'a5':.6,'t0':.3,'b1b':.7,'b5':.1,'b7':.3,'t1':.3,'b8':.5,'c3':.3,'h1':.35,'b9':.4,'h2':.3,'c5':.15,'d1':.2,'d1b':.15,'d4':.2,'t2':.35,'d5':.1,'h3':.4,'b12':.45,'h4':.6,'h5':.6,'d7':.5,'h6':.5,'e2':.1,'e3':.5,'e4':.2,'b13':.15,'b14':.1,'e5':.1,'f2':.1,'g3':.1,'ECO_h5':.8,'v1':.1,'g5':.05,'z1':.7,'w1':.2}
t=0; Y=[]; S={}; WW={}; tr={}; T=[]
for s in SEQ:
    if isinstance(s,tuple): S[s[0]]=[t,t+s[1]]; t+=s[1]; continue
    eco=s.startswith('ECO_'); b=s[4:] if eco else s; y,W=fala(b); d=len(y)/SR; S[s]=[t,t+d]; WW[s]=[[w,round(t+a,3),round(t+c,3)] for w,a,c in W]; T.append((s,Q[b],t,y,eco)); t+=d+GAP.get(s,.42)
TOT=t; N=int(TOT*SR)+SR; tr={k:np.zeros(N,np.float32) for k in ('voz','eco')}
for s,q,t0,y,eco in T:
    r=np.sqrt((y[np.abs(y)>.01]**2).mean()); y=y*min(6,(.10 if s not in('b5','b13','b14','v1','b12') else .125)/r); y=np.tanh(y*1.1)/1.1; k=int(t0*SR); tr['eco' if eco else 'voz'][k:k+len(y)]+=y
sf.write('voz.wav',tr['voz'],SR); sf.write('eco.wav',tr['eco'],SR)
# boca: abertura por quadro de 1/48 s
L={}
for s,q,t0,y,eco in T:
    if q=='N' or eco: continue
    e=rms(y,1000); e=e/np.percentile(e,92); f=np.abs(np.fft.rfft(np.stack([np.pad(y,(0,2000))[i*1000:i*1000+2000]*np.hanning(2000) for i in range(len(e))]),axis=1)); fr=np.fft.rfftfreq(2000,1/SR); alto=(f[:,(fr>1800)&(fr<4500)].sum(1))/(f[:,(fr>200)&(fr<1000)].sum(1)+1e-6); alto=np.clip(alto/ (np.median(alto)+1e-6),.4,2.2); ab=np.clip(e,0,1.15)**.75*.62; ab[e<.08]=0; ab=np.convolve(ab,[.25,.5,.25],'same'); la=.78+.24*np.clip(alto,.4,2)/1.4; la=np.convolve(la,np.ones(3)/3,'same')
    L.setdefault(q,[]).append([round(t0,3),[round(float(v),2) for v in ab],[round(float(v),2) for v in la]])
json.dump(dict(total=round(TOT,3),segs={k:[round(a,3),round(b,3)] for k,(a,b) in S.items()},words=WW,lab=L),open('tempo.json','w'))
print('total',round(TOT,1)); #print(' '.join(f'{k}:{a:.1f}-{b:.1f}' for k,(a,b) in S.items()))

for k,(a,b) in S.items():
    if k in WW and 'ECO' not in k: print(k,round(b-a,1),end=' | ')
