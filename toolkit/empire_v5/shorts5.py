"""python3 shorts5.py voz|sheet s1 [n]|render s1 .."""
import sys,json,subprocess,numpy as np
import rend,act,cenasp,voz5,audio5
from act import *
from shorts_rot import SHORTS
SFXP={'tag':[('Now',0,'tambor_impacto',.2)],'who':[('who',0,'whoosh_grave',0)],'bal':[('dollar',0,'pop_1',0),('five',0,'ding',0)],'c12':[('twelve',0,'ding',.1)],'stack':[('four',0,'pop_1',0),('thirteen',0,'ding',.2)],'stair':[('forty',0,'tambor_impacto',-.2),('same',0,'pop_1',0)],'end':[('Full',0,'ding',.1)],
'mini':[('Twelve',0,'pop_1',0),('look',0,'carimbo',0)],'fill':[('seven',0,'lorota_bolha',0),('twelve',0,'lorota_bolha',0)],'oz':[('hundred',0,'swish_1',0),('seventy-five',0,'pop_1',0),('half',0,'carimbo',0)],'per':[('seventy-five',0,'tambor_impacto',-.1)],'less':[('cheaper',0,'carimbo',0)],
'nick':[('1959',0,'carimbo',.4)],'law':[('dollar',0,'swish_1',-.2),('never',0,'carimbo',0)],'jug':[('ninety-two',0,'pop_1',0),('Forever',0,'carimbo',.1)],'noex':[('raised',0,'pop_1',0),('nothing',0,'carimbo',0),('selling',0,'swish_1',0)],'adp':[('five',0,'swish_1',0)],'coinp':[('1953',0,'pop_1',0),('seven',0,'ding',0),("didn't",0,'tambor_impacto',0)],
'vs':[('five',0,'tambor_impacto',0)],'fall':[('one',0,'pop_1',0),('three',0,'swish_1',0)],'same':[('different',0,'ding',0)],'q1':[('right',0,'tambor_impacto',0)],'q2':[("don't",0,'pop_1',0)],'upp':[('again',0,'carimbo',0)],
'two':[('fills',0,'swish_1',-.3),('owns',0,'pop_1',-.2)],'b13':[('seventeen',0,'pop_1',0),('thirteen',0,'ding',0)],'c29':[('twenty-nine',0,'ding',0),('billion',0,'pop_1',0)],'comp':[('double',0,'carimbo',0)],
'empty':[('empty',0,'ding',0)],'mach':[('nickel',0,'ding',.6)],'dime':[('dime',0,'pop_1',0),('double',0,'carimbo',.1)],'nine':[('empty',0,'swish_1',0),('nothing',0,'carimbo',.1)],'math':[('five',0,'ding',0)],'coin6':[('seven',0,'ding',0),("didn't",0,'carimbo',.1)]}
def cap(g,words,tt):
    cur=next((i for i,w in enumerate(words) if w['t0']-.04<=tt<w['x1']),None)
    if cur is None: return
    b=[w for w in words if w['b']==words[cur]['b']]; z=88; T=[w['w'].upper() for w in b]
    while True:
        sp=g.tw(' ',z); tw=sum(g.tw(s,z) for s in T)+sp*(len(T)-1)
        if tw<960 or z<50: break
        z-=4
    x=540-tw/2
    for w,s in zip(b,T): on=w is words[cur]; g.text(s,x,1545,z,GOLD if on else WHITE,'b','l',st=9); x+=g.tw(s,z)+sp
def prep(sid):
    r=[s for s in SHORTS if s[0]==sid][0]; tl,tot,ch=rend.load([(sid,'',r[3],0,r[4])],cenasp,out='/home/claude/em5/shorts',endt=0); tot+=1.1; tl[-1]['t1']=tot
    ws=[];b=0
    for s in tl:
        n=0
        for w in s['w']:
            if n%3==0 or (ws and ws[-1]['w'][-1] in '.?!,' and n%3): b+=1; n=0
            n+=1; ws.append(dict(w,b=b))
    for i,w in enumerate(ws): w['x1']=min(ws[i+1]['t0']-.04 if i<len(ws)-1 else 1e9,w['t1']+.35)
    def hud(g,tt,s): 
        g.text('EMPIRE MATH',540,110,40,WHITE if s['sc'] in('who','per','vs','fall','q1','q2','upp','b13','c29','comp','adp','law') else INK,'d',a=.8) if s['sc']!='end' else None
        cap(g,ws,tt)
        if s['sc']=='end': g.text('Music: “'+r[3].replace('_',' ')+'” Kevin MacLeod (incompetech.com), CC BY 4.0',540,1660,26,(190,190,205),'m')
    return r,tl,tot,rend.R(tl,1080,1920,hud)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='voz':
        for s in SHORTS: print(s[0],round(voz5.build(f'shorts/{s[0]}',s[4],1.03,.2),1))
    if m=='sheet':
        n=int(sys.argv[3]) if len(sys.argv)>3 else 2; r,tl,tot,rr=prep(sys.argv[2]); ts=[]
        for i,s in enumerate(tl): d=s['t1']-s['t0']; ts+=[s['t0']+(0 if i==0 and k==0 else .3)+(d-.6)*k/(n-1) for k in range(n)]
        rend.sheet(rr,ts,f'sheet_{sys.argv[2]}.jpg',cols=7,w=270); print(rend.MISS)
    if m=='render':
        for sid in sys.argv[2:]:
            r,tl,tot,rr=prep(sid); SR=44100; N=int(tot*SR); v=np.zeros(N,np.float32); a=audio5.ld(f'shorts/{sid}/narr.wav'); v[:min(N,len(a))]=a[:N]
            mu=audio5.ld(audio5.find(r[3]))[:N].copy(); mu/=np.sqrt((mu**2).mean())+1e-9; f=int(.8*SR); mu[-f:]*=np.linspace(1,0,f)
            D=audio5.Diretor(v,tot,longo=False); mu=D.musica(mu,-20); D.add('whoosh_boom',.02); audio5.fxs(tl,D,SFXP); fx=D.render(); print(sid,D.relatorio()); audio5.mixdown(v,mu,fx,f'shorts/{sid}/mix.wav')
            rend.video(rr,0,int(tot*30),f'shorts/{sid}/v.mp4',20); subprocess.run(f'ffmpeg -loglevel error -y -i shorts/{sid}/v.mp4 -i shorts/{sid}/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart shorts/EM_{sid}.mp4',shell=True,check=True); print(sid,round(tot,1),'ok',rend.MISS,flush=True)
