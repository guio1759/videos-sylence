"""Som: tudo pelo diretor_som (SOM LIMPO)."""
import subprocess, sys, numpy as np; from scipy.io import wavfile
sys.path.insert(0,"/home/claude/videos-sylence/toolkit/common")
from diretor_som import Diretor; import sfx_encaixe as SE
O="/home/claude/e3d"; SR=44100; T=34.9; N=int(T*SR)
v=wavfile.read("/home/claude/ter22/narr.wav")[1].astype(np.float32)/32768; v=v.mean(1) if v.ndim>1 else v
vo=np.zeros(N,np.float32); vo[:min(N,len(v))]=v[:N]
subprocess.run(f"ffmpeg -loglevel error -y -t 37 -i /home/claude/musica/Big_Rock.mp3 -ac 1 -ar 44100 {O}/m.wav",shell=True,check=True)
m=wavfile.read(O+"/m.wav")[1].astype(np.float32)/32768; m=np.pad(m,(0,max(0,N-len(m))))[:N]
R=Diretor(vo,T,longo=False); a=lambda n,t,**k:R.add(n,max(0,t-SE.pico(n)),**k)
a("tambor_impacto",1.98,prio=2); a("ding",4.06,prio=1); a("bass_hit",4.7)
for i,(p,g,b) in enumerate(((5.26,7.58,9.8),(12.83,14.31,16.56),(19.08,21.14,23.4))):
    a("whoosh_2",p); [R.add("tique",g+k*(b-g)/3) for k in range(3)]; a("ding",b,prio=2); a("carimbo",b+1.1,prio=1)
a("whoosh_2",26.42); a("whoosh_grave",28.1); a("stinger_3",30.34,prio=2); a("whoosh_2",31.68); R.add("torcida_aww",30.4,clima=True)
fx=R.render(); mu=R.musica(m,-20); mu[:6000]*=np.linspace(0,1,6000); f=int(.7*SR); mu[-f:]*=np.linspace(1,0,f)
x=vo+mu+fx; x/=max(1,np.abs(x).max()/.98); wavfile.write(O+"/mix.wav",SR,(x*32767).astype(np.int16)); print(R.relatorio())
subprocess.run(f"cd {O} && ffmpeg -loglevel error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 mixn.wav",shell=True,check=True)
