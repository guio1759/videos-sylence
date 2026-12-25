"""som do filme: trilha suave por bloco + efeitos pelo diretor_som. python3 mix.py -> /home/claude/ese/mix.wav"""
import sys,os,json,re,unicodedata,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+"/../../common"]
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
D=Diretor(voz,DUR,longo=True);D.teto=13;a=lambda q,t,**k:D.add(q,t,**k)
for s in S:
    i,p,c=s["id"],s["p"],s["c"]
    if s["cap"]: a("whoosh_1",s["a"]-PRE-.25,prio=2);a("tambor_impacto",s["a"]-PRE+.2)
    if c=="lance":
        tp=w(i,p["w"]);dt={"falta":.85,"cruz":.5}.get(p["tipo"],.7);a("chute_bola_1" if s["a"]%2>1 else "chute_bola_2",tp-dt,prio=2);a("estadio_ambiente",s["a"])
        if p["res"]=="gol": a("bass_hit" if p["atk"]!="RMA" else "ding",tp+.02)
        elif p["res"]=="trave": a("tambor_impacto",tp,prio=2)
    elif c=="goleada":
        for q in p["ws"]: a("chute_bola_2",w(i,q)-.3)
        a("estadio_ambiente",s["a"]);a("torcida_comemora",w(i,p["ws"][-1])+.05,clima=(i=="b2"))
    elif c=="fichas":
        for q in p["ws"]: a("pop_1",w(i,q)-.12)
    elif c=="torre": a("whoosh_2",w(i,p["w"])-.5)
    elif c=="foto": a("camera_click",s["a"]+.05)
    elif c=="mapa": a("whoosh_3",w(i,p["legs"][0][2])+.2)
    elif c=="chega": a("bass_hit",s["a"]+.15)
    elif c=="muro": a("swish_1",s["a"]+.1)
T=[("tambor_impacto",w("g1","ultima")),("chute_bola_1",w("g1","bola")-.35),("riser",w("g1","no ar")-.6),("whoosh_grave",w("g2","se nao")),("bass_hit",B["g3"]["a"]+.2),("ding",w("g3","quinze")),("carimbo",w("g4","vila")+1),("whoosh_1",B["g5"]["a"]),("ding",w("g6","dourados")),("bass_hit",w("g6","vermelhos")),("tambor_impacto",w("g7","em que")),("carimbo",w("r1","previsao")-.2),("whoosh_2",w("r3","real")),("whoosh_3",w("r4","doze")),("ding",w("r6","wanderley")),("pop_1",w("a4","diferenca")),("ding",w("a5","elenco")+1),("ding",w("a7","faixa")),("whoosh_2",w("a14","tirou")),("tambor_impacto",w("b5","ultimo")),("bass_hit",w("b9","estranha")-.2),("whoosh_1",w("b17","dezenove")),("whoosh_1",w("b18","brasileirao")),("ding",w("b18","triplo")),("digitando",w("b6","anotar")),("pop_1",w("c1","quarenta")),("tambor_impacto",w("c14","dezoito")),("carimbo",w("c15","fora")),("torcida_grita_gol",w("d13","campeao")),("pop_1",w("e4","ganhar")),("pop_1",w("e4","empatar")),("pop_1",w("e4","perder")),("bass_hit",B["e1"]["a"]+.1),("chute_bola_1",w("e9","bola")-.35),("coracao_batida",w("e9","se entra")),("coracao_batida",w("e9","e quarto")),("torcida_aww",B["e10"]["a"]+.2),("bass_hit",w("e11","quinto")-.1),("tambor_impacto",w("h1","cubo")),("whoosh_1",w("h1","nenhuma")),("ding",w("h3","trinta")),("ding",w("h4","mirassol")),("carimbo",w("h6","rebaixado")),("ding",w("h7","campeao")),("pop_1",w("h8","sim")),("pop_1",w("h8","nao")),("whoosh_2",S[-1]["b"]+.4)]
for q,t in T: D.add(q,t,clima=q in("torcida_grita_gol","torcida_aww"),prio=1)
fx=D.render();N=len(voz);m=np.zeros(N,np.float32);X=int(1.8*SR);st=[max(0,B[i]["a"]-(PRE+.2 if B[i]["cap"] else .1)) for i,_,_ in MUS]+[DUR]
for k,(i,q,ss) in enumerate(MUS):
    t0,t1=st[k],st[k+1];o="/tmp/mx.wav";subprocess.run(["ffmpeg","-loglevel","error","-y","-stream_loop","3","-ss",str(ss),"-t",str(t1-t0+2),"-i",musicas.arquivo(q),"-ac","1","-ar",str(SR),o],check=True)
    x,_=sf.read(o,dtype="float32");x=x/(np.sqrt((x**2).mean())+1e-9)
    e=np.sqrt(np.convolve(x**2,np.ones(SR)/SR,"same"));x=x/np.maximum(e,.35)**.6   # segura as partes muito altas/baixas
    x=x/(np.sqrt((x**2).mean())+1e-9);r=np.ones(len(x),np.float32);r[:X]=np.linspace(0,1,X);L=int((t1-t0)*SR);r[L:]=np.linspace(1,0,len(r)-L) if len(r)>L else 1
    j=int(t0*SR);e2=min(N,j+len(x));m[j:e2]+=(x*r)[:e2-j]
mu=D.musica(m,db=-19)
c0,c1=int((B["e10"]["a"]-.7)*SR),int((B["e11"]["a"]-.1)*SR);f=int(.3*SR);g=np.ones(N,np.float32);g[c0:c1]=.08;g[c0-f:c0]=np.linspace(1,.08,f);g[c1:c1+f]=np.linspace(.08,1,f);mu*=g   # silêncio no lance final
F=int(3*SR);mu[-F:]*=np.linspace(1,0,F);y=voz+mu+fx;sf.write("/tmp/mixraw.wav",y/max(1,np.abs(y).max()/.98),SR)
subprocess.run("ffmpeg -loglevel error -y -i /tmp/mixraw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 /home/claude/ese/mix.wav",shell=True,check=True);print(D.relatorio());print("dur",DUR)
