"""remixa so o som dos shorts: sem whoosh de corte (menos efeitos por minuto) e remonta sem renderizar video"""
import sys,subprocess,numpy as np,audio5,rend
from shorts5 import prep,SFXP
for sid in sys.argv[1:]:
    r,tl,tot,rr=prep(sid); SR=44100; N=int(tot*SR); v=np.zeros(N,np.float32); a=audio5.ld(f'shorts/{sid}/narr.wav'); v[:min(N,len(a))]=a[:N]
    mu=audio5.ld(audio5.find(r[3]))[:N].copy(); mu/=np.sqrt((mu**2).mean())+1e-9; f=int(.8*SR); mu[-f:]*=np.linspace(1,0,f)
    D=audio5.Diretor(v,tot,longo=False); mu=D.musica(mu,-20); D.add('whoosh_boom',.02); D.teto=16
    for s in tl:
        for w,n,e,o in SFXP.get(s['sc'],[])[:2]:
            q=s['A'](w,n,None)
            if q<90: D.add(e,s['t0']+q+o,prio=1)
    fx=D.render(); print(sid,D.relatorio()[:70]); audio5.mixdown(v,mu,fx,f'shorts/{sid}/mix.wav')
    subprocess.run(f'ffmpeg -loglevel error -y -i shorts/{sid}/v.mp4 -i shorts/{sid}/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart shorts/tmp_{sid}.mp4 && mv shorts/tmp_{sid}.mp4 shorts/EM_{sid}.mp4',shell=True,check=True)
