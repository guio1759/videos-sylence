"""Som do piloto 3D: tudo pelo diretor_som (regra SOM LIMPO 21/12)."""
import sys, subprocess, numpy as np; from scipy.io import wavfile
C="/home/claude/videos-sylence/toolkit/common"; sys.path.insert(0,C)
from diretor_som import Diretor; import sfx_encaixe as SE
D="/home/claude/qua23"; O="/home/claude/e3d"; SR=44100; T=29.2; N=int(T*SR)
_,v=wavfile.read(D+"/narr.wav"); v=v.astype(np.float32)/32768; v=v.mean(1) if v.ndim>1 else v
vo=np.zeros(N,np.float32); vo[:min(N,len(v))]=v[:N]
subprocess.run(f"ffmpeg -loglevel error -y -ss 6 -t 31 -i /home/claude/musica/Clash_Defiant.mp3 -ac 1 -ar 44100 {O}/m.wav",shell=True,check=True)
m=wavfile.read(O+"/m.wav")[1].astype(np.float32)/32768; m=np.pad(m,(0,max(0,N-len(m))))[:N]
R=Diretor(vo,T,longo=False); a=lambda n,t,**k:R.add(n,max(0,t-SE.pico(n)),**k)
a("tambor_impacto",1.02,prio=2); a("bass_hit",3.68,prio=1); a("whoosh_boom",4.7,prio=1); a("carimbo",12.8,prio=1); a("stinger_3",19.5,prio=3); a("bass_hit",16.28)
for t in (2.62,6.3,7.78,11.55,15.3,21.95,25.75): a("whoosh_2",t)
for s,d in ((9.6,.65),(17.2,.6),(23.6,.7)):
    for k in range(3): R.add("tique",s+k*d)
R.add("torcida_comemora",13.94,clima=True)
fx=R.render(); mu=R.musica(m,-19); mu[:8000]*=np.linspace(0,1,8000); f=int(.7*SR); mu[-f:]*=np.linspace(1,0,f)
x=vo+mu+fx; x/=max(1,np.abs(x).max()/.98); wavfile.write(O+"/mix.wav",SR,(x*32767).astype(np.int16)); print(R.relatorio())
subprocess.run(f"cd {O} && ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 mixn.wav",shell=True,check=True)
