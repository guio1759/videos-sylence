"""som do filme: trilha suave por bloco + efeitos pelo diretor_som. python3 mix.py -> /home/claude/ese/mix.wav"""
import sys,os,json,re,unicodedata,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+"/../../common"]
from diretor_som import Diretor; from roteiro import MUS; import musicas
SR=44100;S=json.load(open(H+"/dados.json"))["segs"];B={s["id"]:s for s in S};DUR=S[-1]["b"]+13;PRE=2.3
v,_=sf.read("/home/claude/ese/audio/narr.wav",dtype="float32");v=v[:int(DUR*SR)];voz=np.zeros(int(DUR*SR),np.float32);voz[:len(v)]=v
n=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode())
def w(i,q):
    o=0;m=re.match(r"^(.*)\+(-?[\d.]+)$",q)
    if m:q=m[1];o=float(m[2])
    W=B[i]["w"];t=[n(x) for x in q.split()]
    for k in range(len(W)):
        if all(k+j<len(W) and n(W[k+j][0]).startswith(x) for j,x in enumerate(t)): return W[k][1]+o
    raise SystemExit(f"palavra {i} {q}")
D=Diretor(voz,DUR,longo=True);D.teto=10;a=lambda q,t,**k:D.add(q,t,**k)
for s in S:
    i,p,c=s["id"],s["p"],s["c"]
    if s["cap"]: a("whoosh_1",s["a"]-PRE-.25,prio=2);a("tambor_impacto",s["a"]-PRE+.2)
    if c=="gol":
        t=w(i,p["w"]);a("chute_bola_1" if s["a"]%2>1 else "chute_bola_2",t-.5,prio=3);a("estadio_ambiente",s["a"]);a("ding" if p["atk"] in("PAL","FLA") else "bass_hit",t+.02)
        if p.get("emp"): a("chute_bola_2",w(i,p["emp"])-.05)
    elif c=="goleada":
        for q in p["ws"]: a("chute_bola_2",w(i,q)-.1)
        a("estadio_ambiente",s["a"])
    elif c=="ficha":
        for q in p["ws"]: a("pop_1",w(i,q)-.1)
    elif c=="torre": a("whoosh_2",w(i,p["w"])-.5)
    elif c=="chega": a("bass_hit",w(i,p["w"]),prio=1);a("estadio_ambiente",s["a"])
    elif c=="gps": a("digitando",s["a"]+1.2)
    elif c in("cidade","estadios"): a("camera_click",(w(i,p["w"])-.1) if c=="cidade" else s["a"]+.15)
    elif c=="bus" and p["m"] in("estrada","lados"): a("whoosh_3",s["a"]+.1)
T=[("bass_hit",w("g1","entra")),("tambor_impacto",w("g1","nao entra")),("riser",w("g1","se ela nao")-.7),("whoosh_grave",B["g2"]["a"]),("ding",w("g2","chute")),("whoosh_2",w("g3","jogassem")),("whoosh_1",B["g4"]["a"]),("ding",w("g5","verdes")),("bass_hit",w("g5","vermelhos")),("ding",w("g6","cubo")),("tambor_impacto",B["g7"]["a"]),("carimbo",w("r1","nao e")),("ding",w("r2","noventa")),("carimbo",w("r2","empate")),("whoosh_2",w("r3","dezoito")),("pop_1",w("r4","cento")),("swish_1",w("r5","coventry")),("swish_1",w("r5","hull")),("ding",w("r7","wanderley")),("pop_1",w("r8","entrou")),("swish_1",w("a3","gelo")),("carimbo",w("a10","oito")),("ding",w("b2","guarda")),("ding",w("b4","madrid")),("whoosh_1",B["b6"]["a"]),("estadio_ambiente",w("e9","bola")+.3),("pop_1",w("b7","quatro")),("carimbo",w("b11","passageiro")),("whoosh_3",w("b12","dezenove")),("tambor_impacto",w("b13","trinta")),("ding",w("b14","cento")),("pop_1",w("c2","catorze")),("ding",w("c2","oito")),("whoosh_grave",B["c5"]["a"]),("bass_hit",w("c7","nove")),("coracao_batida",w("c8","sabe")),("tambor_impacto",w("c8","trinta e uma")),("bass_hit",w("c9","flamengo")),("carimbo",w("d5","imprimiu")),("ding",w("d8","vitorias")),("carimbo",w("d10","empate")),("apito_curto",w("e1","mesma")),("pop_1",w("e3","sunderland")),("bass_hit",w("e5","gol")),("torcida_comemora",w("e6","gol")+.05),("whoosh_2",w("e7","sai")),("tambor_impacto",w("e8","quem cai")),("chute_bola_1",w("e9","bola")-.3),("coracao_batida",w("e9","bola")+.5),("porta_chute",B["e10"]["a"]+.1),("torcida_aww",B["e10"]["a"]+.25),("apito_juiz",w("e11","acabou")),("whoosh_grave",w("e12","rebaixado")),("torcida_grita_gol",w("e12","fica")),("carimbo",w("e13","trocou")+.2),("ding",w("h1","oitocentas")),("carimbo",w("h1","caiu em")),("whoosh_1",w("h2","moeda")),("ding",w("h2","cinco")),("ding",w("h4","cinquenta")),("ding",w("h5","decimo")),("pop_1",w("h6","flamengo")),("pop_1",w("h6","palmeiras")),("pop_1",w("h6","nenhum")),("swish_1",w("h7","brasileirao")),("swish_1",w("h7","selecao")),("whoosh_2",S[-1]["b"]+.4)]
for q,t in T: D.add(q,t,clima=q.startswith("torcida"),prio=1)
fx=D.render();N=len(voz);m=np.zeros(N,np.float32);X=int(1.8*SR);st=[max(0,B[i]["a"]-(PRE+.2 if B[i]["cap"] else .1)) for i,_,_ in MUS]+[DUR]
for k,(i,q,ss) in enumerate(MUS):
    t0,t1=st[k],st[k+1];o="/tmp/mx.wav";subprocess.run(["ffmpeg","-loglevel","error","-y","-stream_loop","3","-ss",str(ss),"-t",str(t1-t0+2),"-i",musicas.arquivo(q),"-ac","1","-ar",str(SR),o],check=True)
    x,_=sf.read(o,dtype="float32");x=x/(np.sqrt((x**2).mean())+1e-9);cs=np.cumsum(np.pad(x.astype(np.float64)**2,(SR//2,SR-SR//2)));e=np.sqrt(np.maximum(0,(cs[SR:]-cs[:-SR])/SR))[:len(x)];x=x/np.maximum(e,.35)**.6
    x=x/(np.sqrt((x**2).mean())+1e-9);r=np.ones(len(x),np.float32);r[:X]=np.linspace(0,1,X);L=int((t1-t0)*SR);r[L:]=np.linspace(1,0,len(r)-L) if len(r)>L else 1
    j=int(t0*SR);e2=min(N,j+len(x));m[j:e2]+=(x*r)[:e2-j]
mu=D.musica(m,db=-19)
c0,c1=int((w("e9","bola")+.2)*SR),int((B["e11"]["a"]-.1)*SR);f=int(.3*SR);g=np.ones(N,np.float32);g[c0:c1]=.06;g[c0-f:c0]=np.linspace(1,.06,f);g[c1:c1+f]=np.linspace(.06,1,f);mu*=g
F=int(3*SR);mu[-F:]*=np.linspace(1,0,F);y=voz+mu+fx;sf.write("/tmp/mixraw.wav",y/max(1,np.abs(y).max()/.98),SR)
subprocess.run("ffmpeg -loglevel error -y -i /tmp/mixraw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 /home/claude/ese/mix.wav",shell=True,check=True);print(D.relatorio());print("dur",DUR)
