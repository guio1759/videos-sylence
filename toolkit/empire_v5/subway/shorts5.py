"""python3 shorts5.py voz|sheet s1 [n]|render s1 .."""
import sys,json,subprocess,numpy as np
import rend,act,cenasp,voz5,audio5
from act import *
from shorts_rot import SHORTS
SFXP={'end':[('Full',0,'ding',.1)],
'half':[('Twelve',0,'pop_1',0),('Six',0,'tambor_impacto',-.12)],'infl':[('five',0,'riser',-.4),('seven',0,'ding',0)],'tag12':[('twelve',0,'digitando',-.25),('ninety-nine',0,'ding',.2)],'whyno':[('tried',0,'carimbo',0),('Twice',0,'carimbo',0),('numbers',0,'pop_1',-.2)],
'vs':[('nineteen',0,'digitando',-.4),('thirty-two',0,'pop_1',-.3)],'till':[('four',0,'ding',0),('one',0,'ding',-.1)],'one3':[('nearly',0,'pop_1',-.1),('three',0,'tambor_impacto',.05)],'dir':[('two',0,'ding',0),('lost',0,'whoosh_grave',-.2),('seven',0,'tambor_impacto',0)],
'cut0':[('see',0,'swish_1',-.2)],'cut1':[('food',0,'swish_1',.1),('two',0,'ding',0)],'cut2':[('Headquarters',0,'swish_1',.35),('forty',0,'ding',0),('Advertising',0,'swish_1',0)],'cut3':[('workers',0,'swish_1',-.2),('rent',0,'swish_1',-.2),('power',0,'swish_1',-.2),('card',0,'swish_1',-.2)],'cut4':[('over',0,'tambor_impacto',0),('had',0,'whoosh_2',-.3)],'cut5':[('gets',0,'pop_1',0),('slice',1,'tambor_impacto',.1)],
'guy':[('boardroom',0,'carimbo',0),('came',0,'whoosh_2',-.2),('two',0,'pop_1',-.1)],'slow':[('Stuart',0,'pop_1',-.1),('slow',0,'whoosh_grave',-.4)],'sign':[('five',0,'ding',-.1),('buck',0,'swish_1',-.3),('liked',0,'pop_1',-.2)],'line':[('two',0,'pop_1',0),('money',0,'ding',-.3)],'no':[('no',0,'carimbo',.2),('changed',0,'ding',.2)],'bn':[('three',0,'tambor_impacto',-.2),('billion',0,'ding',-.1)],
'dark':[('seven',0,'tambor_impacto',0),('two',0,'whoosh_grave',-.2)],'up':[('six',0,'ding',-.1)],'how':[('Local',0,'pop_1',.1),('rent',0,'swish_1',-.2),('crew',0,'swish_1',-.2)],'eight':[('eight',0,'swish_1',.1),('Not',0,'carimbo',0),('Sales',1,'ding',0)],'reb':[('hundred',0,'ding',-.2)],'fair2':[('company',0,'whoosh_grave',-.1),('five',0,'tambor_impacto',-.2)],
'mc':[('Who',0,'pop_1',0)],'mc2':[('nineteen',0,'riser',-.8),('thirteen',0,'pop_1',0)],'peak':[('twenty-seven',0,'whoosh_boom',-.6),('Nearly',0,'ding',-.1)],'why':[('cheap',0,'pop_1',-.2),('hundred',0,'ding',-.2)],'why2':[('target',0,'swish_1',-.2),('Match',0,'pop_1',0)],'lose':[('eight',0,'whoosh_grave',-.3),('gone',0,'tambor_impacto',0)],
'corner':[('Follow',0,'swish_1',-.1),('money',0,'ding',-.2)],'one':[('ten',0,'ding',-.1),('takes',0,'swish_1',-.2),('eight',1,'pop_1',-.1)],'two2':[('opens',0,'tambor_impacto',-.2),('seven',0,'whoosh_grave',-.2),('six',0,'pop_1',0)],'res':[('thousand',0,'ding',-.1),('More',0,'carimbo',0)],'res2':[('three',0,'tambor_impacto',-.1)],'noter':[('made-up',0,'carimbo',-.1),('contract',0,'swish_1',-.3),('protected',0,'tambor_impacto',0)],
'seven7':[('seven',0,'ding',0)],'kid':[('Fred',0,'pop_1',-.1),('thousand',0,'ding',-.1)],'open2':[('opens',0,'tambor_impacto',-.05),('notice',0,'pop_1',-.1)],'sixteen':[('sixteen',0,'tambor_impacto',-.1),('selling',0,'pop_1',-.2)],'world':[('nearly',0,'riser',-.8),('thirty-four',0,'ding',-.1)]}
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
        g.text('EMPIRE MATH',540,110,40,WHITE if s['sc'] in('whyno','vs','till','dir','cut0','cut1','cut2','cut3','cut4','cut5','no','dark','up','eight','mc','mc2','peak','lose','corner','res','res2','sixteen','world') else INK,'d',a=.8) if s['sc']!='end' else None
        cap(g,ws,tt)
        if s['sc']=='end': g.text('Music: “'+r[3].replace('_',' ')+({'Dancing_in_the_street':'” Loyalty Freak Music, CC0','Street_of_love':'” Loyalty Freak Music, CC0','Puppy_Love':'” HoliznaCC0, CC0'}.get(r[3],'” Kevin MacLeod (incompetech.com), CC BY 4.0')),540,1660,26,(190,190,205),'m')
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
