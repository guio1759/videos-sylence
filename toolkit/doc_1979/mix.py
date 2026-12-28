"""som: trilha por capítulo + efeitos pelo diretor_som -> /home/claude/ese/mix.wav"""
import sys,os,json,re,unicodedata,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+"/../common"]
from diretor_som import Diretor; from roteiro import MUS; import musicas
SR=44100;D0=json.load(open(H+"/dados.json"));S=D0["segs"];B={s["id"]:s for s in S};DUR=S[-1]["b"]+13;PRE=2.3
v,_=sf.read("/home/claude/ese/audio/narr.wav",dtype="float32");v=v[:int(DUR*SR)];voz=np.zeros(int(DUR*SR),np.float32);voz[:len(v)]=v
n=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode())
def w(i,q):
    o=0;m=re.match(r"^(.*)\+([\d.]+)$",q)
    if m:q=m[1];o=float(m[2])
    W=B[i]["w"];t=[n(x) for x in q.split()]
    for k in range(len(W)):
        if all(k+j<len(W) and n(W[k+j][0]).startswith(x) for j,x in enumerate(t)): return W[k][1]+o
    raise SystemExit(f"palavra {i} {q}")
D=Diretor(voz,DUR,longo=True);D.teto=12;a=lambda q,t,**k:D.add(q,t,**k)
for s in S:
    i,p,c=s["id"],s["p"],s["c"]
    if s["cap"]: a("whoosh_1",s["a"]-PRE-.25,prio=2);a("tambor_impacto",s["a"]-PRE+.2)
    if c=="lance":
        tp=w(i,p["w"]);dt=.95 if p.get("longe") else {"falta":.85,"cruz":.5}.get(p["tipo"],.7);a("chute_bola_1" if s["a"]%2>1 else "chute_bola_2",tp-dt,prio=2);a("estadio_ambiente",s["a"]);a("bass_hit" if p["atk"]=="PAL" else "ding",tp+.03)
    elif c=="goleada":
        for q in p["ws"]: a("chute_bola_2",w(i,q)-.55)
        a("estadio_ambiente",s["a"]);a("torcida_comemora",w(i,"Zé")+.1,clima=True)
    elif c=="fichas":
        for q in p["f"]: a("pop_1",w(i,q[0])-.12)
    elif c=="foto": a("camera_click",s["a"]+.05)
    elif c=="num3":
        for q in p["n"]:
            if q[1]!="x": a("tambor_impacto",w(i,q[0])-.05)
    elif c=="chega": a("bass_hit",w(i,p["wa"]))
T=[("bass_hit",1.15),("whoosh_2",w("g2","sem")-.2),("whoosh_grave",w("g3","caiu")),("whoosh_3",B["g4"]["a"]),("swish_1",B["g5"]["a"]),("ding",w("a1","vinte")),("riser",w("a2","setenta e nove")-.4),("bass_hit",w("a2","noventa")+.3),("digitando",w("a3","ditadura")),("ding",w("a5","Piauí")),("ding",w("a6","menos o")),("pop_1",w("b1","Oitenta")),("whoosh_1",w("b2","entram")+.2),("ding",w("b3","Palmeiras")),("buzzer" if False else "carimbo",w("b5","não")),("whoosh_3",w("b5","foram")),("carimbo",w("b7","Eliminado")),("whoosh_3",w("c6","Sport")-.5),("whoosh_1",w("c6","mesma")),("carimbo",w("c10","não foi")),("glitch_1",w("d3b","desligou")),("ding",w("d8","Mococa")),("whoosh_2",w("d9","manhã")),("bass_hit",B["e1"]["a"]-.05),("carimbo",w("e2","provocar")),("riser",w("e6","resposta")-.7),("whoosh_1",w("e9","respondeu")),("bass_hit",w("e9","Falcão")),("ding",w("f2","Chico")),("torcida_grita_gol",w("f6","Falcão")+.1),("whoosh_grave",w("h1","segunda")),("carimbo",w("h1","Nunca")),("coracao_batida",w("h6","quarenta")),("coracao_batida",B["h6"]["b"]+.1),("whoosh_boom",B["h7"]["a"]),("whoosh_2",w("h7","Mesmo")-.2),("tambor_impacto",w("h7","contrário")-.35),("pop_1",w("h9","vale mais")),("pop_1",w("h9","vale menos")),("whoosh_2",S[-1]["b"]+.4)]
for q,t in T: D.add(q,t,clima=q in("torcida_grita_gol",),prio=1)
fx=D.render();N=len(voz);m=np.zeros(N,np.float32);X=int(1.8*SR);st=[max(0,B[i]["a"]-(PRE+.2 if B[i]["cap"] else .1)) for i,_,_ in MUS]+[DUR]
for k,(i,q,ss) in enumerate(MUS):
    t0,t1=st[k],st[k+1];o="/tmp/mx.wav";subprocess.run(["ffmpeg","-loglevel","error","-y","-stream_loop","3","-ss",str(ss),"-t",str(t1-t0+2),"-i",musicas.arquivo(q),"-ac","1","-ar",str(SR),o],check=True)
    x,_=sf.read(o,dtype="float32");x=x/(np.sqrt((x**2).mean())+1e-9)
    c_=np.cumsum(np.r_[0,x.astype(np.float64)**2]);i_=np.arange(len(x));e=np.sqrt((c_[np.minimum(len(x),i_+SR//2)]-c_[np.maximum(0,i_-SR//2)])/SR).astype(np.float32);x=x/np.maximum(e,.35)**.6
    x=x/(np.sqrt((x**2).mean())+1e-9);r=np.ones(len(x),np.float32);r[:X]=np.linspace(0,1,X);L=int((t1-t0)*SR);r[L:]=np.linspace(1,0,len(r)-L) if len(r)>L else 1
    j=int(t0*SR);e2=min(N,j+len(x));m[j:e2]+=(x*r)[:e2-j]
mu=D.musica(m,db=-19)
c0,c1=int(w("h6","quarenta")*SR),int((B["h7"]["a"]-.05)*SR);f=int(.3*SR);g=np.ones(N,np.float32);g[c0:c1]=.12;g[c0-f:c0]=np.linspace(1,.12,f);g[c1:c1+f]=np.linspace(.12,1,f);mu*=g
F=int(3*SR);mu[-F:]*=np.linspace(1,0,F);y=voz+mu+fx;sf.write("/tmp/mixraw.wav",y/max(1,np.abs(y).max()/.98),SR)
subprocess.run("ffmpeg -loglevel error -y -i /tmp/mixraw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 /home/claude/ese/mix.wav",shell=True,check=True);print(D.relatorio());print("dur",DUR)
