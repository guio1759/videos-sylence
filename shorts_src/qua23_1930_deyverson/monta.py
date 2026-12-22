"""Junta narração (atempo) + falas reais do Deyverson + pausa do replay e gera dados.json com os novos tempos. Ordem: N0..N6, replay, N7, N8, C1, N9, C2, N10, N11."""
import json, os, sys, subprocess, numpy as np; from scipy.io import wavfile as W
H=os.path.dirname(os.path.abspath(__file__)); A="/home/claude/qua23d"; K=1.08; SR=44100
sys.path.insert(0,H); subprocess.run(["python3",H+"/../../toolkit/estadio3d/prep.py",A,H,str(K)],check=True,stdout=subprocess.DEVNULL)
d=json.load(open(H+"/dados.json")); f=lambda p:(lambda x:(x.mean(1) if x.ndim>1 else x))(W.read(p)[1].astype(np.float32)/32768)
n=subprocess.run(["ffmpeg","-loglevel","error","-y","-i",A+"/narr_k.wav","-ac","1","-ar",str(SR),A+"/nk.wav"]); v=f(A+"/nk.wav"); s=d["segs"]; rv=np.sqrt((v[np.abs(v)>.02]**2).mean())
C={"c1":(f(A+"/c1.wav"),[["NÃO",.05],["ME",.13],["ARREPENDO",.25],["DE",.51],["NADA",.53],["NÃO",.65],["#",0],["PORQUE,",1.95],["SE",2.19],["EU",2.37],["NÃO",2.49],["FIZESSE",2.57],["#",0],["TUDO",2.83],["QUE",2.91],["EU",3.05],["FIZ,",3.09],["#",0],["TALVEZ",3.33],["EU",3.49],["NÃO",3.59],["FIZESSE",3.67],["#",0],["O",3.85],["GOL",3.91],["DA",4.03],["LIBERTADORES",4.1]]),
   "c2":(f(A+"/c2.wav"),[["MAS",.08],["EU",.4],["FICO",.5],["MUITO",.64],["FELIZ",.86],["#",0],["DA",1.12],["FORMA",1.28],["QUE",1.46],["#",0],["O",1.7],["TORCEDOR",1.74],["#",0],["HOJE",2.04],["EM",2.2],["DIA",2.28],["ME",2.34],["ABORDA",2.54],["#",0],["MUITOS",3.52],["ME",3.72],["PEDEM",3.88],["#",0],["DESCULPA",4.08],["E",4.4],["PERDÃO",4.5]])}
out=[]; t=0; S=[]; Wd=[]; Cp=[]; meta={}
def sil(x):
    global t; out.append(np.zeros(int(x*SR),np.float32)); t+=x
def narr(i,pausa=None):
    global t; a,b=s[i]; k=len(S); seg=v[int(max(0,a-.02)*SR):int((b+.06)*SR)].copy(); seg[-600:]*=np.linspace(1,0,600); off=t+.02-a; out.append(seg); S.append([t+.02,b+off])
    for w in d["words"]:
        if w[2]==i: Wd.append([w[0],round(w[1]+off,3),k])
    for c in d["caps"]:
        if a-.03<=c[0][1]<b+.05: Cp.append([[x[0],round(x[1]+off,3)] for x in c])
    t+=len(seg)/SR; sil(pausa if pausa is not None else (s[i+1][0]-b-.06 if i+1<len(s) else .1))
def clipe(k):
    global t; x,w=C[k]; r=np.sqrt((x[np.abs(x)>.02]**2).mean()); x=x*rv/r*1.05; x[:400]*=np.linspace(0,1,400); x[-1200:]*=np.linspace(1,0,1200); out.append(x.astype(np.float32)); meta[k]=[round(t,3),round(t+len(x)/SR,3)]; S.append([t,t+len(x)/SR]); q=[]
    for a,b in w+[["#",0]]:
        if a=="#":
            if q: Cp.append(q); q=[]
        else: q.append([a,round(t+b,3)]); Wd.append([a,round(t+b,3),len(S)-1])
    t+=len(x)/SR; sil(.22)
for i in range(6): narr(i)
narr(6,.35); meta["replay"]=[round(t,3),round(t+3.0,3)]; sil(3.0); narr(7); narr(8,.12); clipe("c1"); narr(9,.12); clipe("c2"); narr(10); narr(11)
x=np.concatenate(out); x/=max(1,np.abs(x).max()/.97); W.write(A+"/final_narr.wav",SR,(x*32767).astype(np.int16)); T=round(S[-1][1]+.9,2)
json.dump({"segs":[[round(a,3),round(b,3)] for a,b in S],"words":Wd,"caps":Cp,"total":T,"meta":meta},open(H+"/dados.json","w"),ensure_ascii=False); print("total",T,meta); print([round(a,2) for a,b in S])
