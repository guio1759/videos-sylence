"""Round 2 dialogue edit. voice.wav and lines/ are 3 dB lower than round 1 (headroom); mix.py gives the 3 dB back. Reads backup_r1 (untouched), writes lines/, timeline.json, voice.wav. Scene boundaries fixed.
Unchanged beats keep every word time; only the level of each phrase moves (GAIN, dB)."""
import json,sys,re,numpy as np,soundfile as sf; sys.path[:0]=['/home/claude/filme/audio']
import voice as V, listen as E; from lines import LINES; from lines_r2 import R2
A=V.A; SR=48000; O=A+'backup_r1/'; T0=json.load(open(O+'timeline.json')); B0={b['id']:b for b in T0['beats']}; PR=json.load(open(A+'pick_r2.json'))
CH={'s10b02.0':'c4f0e15279288a','s11b04.1':None}
def new(k,src=None,idx=0):
    L=R2[src or k]; q=PR[src or k]; p=next((x for x in q if CH.get(k) and CH[k] in x['file']),q[idx]); V.PK[k]=p; y,al=V.one(k,L); return y,[(a,u,v) for a,u,v,_,_ in al],al
def old(b):
    """phrases of the first-round beat, cut in the middle of the silences between them"""
    s=B0[b]['speech']; x,_=sf.read(O+f'lines/{b}.wav'); w=[(q['w'],q['t0']-s['t0'],q['t1']-s['t0']) for q in s['words']]; n=np.cumsum([len(E.words_of(L['variants'][0])) for L in LINES[b]]); assert n[-1]==len(w),b
    out=[];i=0
    for k in n: out.append((i,int(k))); i=int(k)
    cut=[0]+[(w[a-1][2]+w[a][1])/2 for a,_ in out[1:]]+[len(x)/SR]; return x,w,out,cut
G={'s01b03':(-2,-1.5),'s01b07':(1,),'s02b02':(-1.5,),'s02b03':(1,),'s02b04':(-1.5,),'s02b06':(.5,-.8,0),'s02b07':(-3,),'s03b01':(-1,-.5),'s03b02':(.5,),'s03b04':(.3,.8),'s03b05':(1,.5),
's04b01':(0,-2),'s04b02':(-2,),'s04b04':(1.5,),'s04b05':(1,),'s04b06':(.5,-2.2),'s05b02':(1.5,),'s05b04':(-.7,-.7),'s05b06':(0,1),'s05b07':(-2.5,),'s05b08':(1,0),'s06b01':(-1.5,),'s06b02':(0,1,-1.5),'s06b04':(-3,),'s06b05':(-2,),
's07b02':(.7,),'s07b03':(1.7,),'s07b04':(-1.7,),'s07b05':(.7,),'s07b06':(-1.7,),'s08b01':(-2,-1.2),'s08b02':(-2,),'s08b03':(-1.5,),'s08b04':(-2.2,-2),'s08b05':(-3,),'s08b06':(-2.5,-2.5),
's09b01':(1,),'s09b02':(.3,1.2),'s09b03':(.5,),'s09b04':(.5,.5,1,.5),'s09b06':(-1,-2,-3),'s10b01':(-1.5,-1),'s10b03':(-2,.5),'s10b05':(-2,-2),'s10b06':(-1,-2),'s10b07':(-1.5,-2.7),'s10b08':(-1,),'s11b02':(-1.5,),'s12b01':(.3,),'s12b03':(-1,),'s12b04':(-1,-3),'s12b05':(.7,1)}
B=json.loads(json.dumps(T0)); D={b['id']:b for b in B['beats']}
def tighten(x,w,al,mx):
    """shorten silences between words that are longer than mx seconds"""
    out=[];pos=0;sh=0;m=[]
    for i,(a,u,v) in enumerate(w):
        m.append((a,u-sh,v-sh))
        if i+1<len(w) and w[i+1][1]-v>mx:
            cut=w[i+1][1]-v-mx; c=(v+w[i+1][1])/2; a0,b0=int((c-cut/2)*SR),int((c+cut/2)*SR); y=x[pos:a0].copy(); f=int(.012*SR); y[-f:]*=np.linspace(1,0,f); out.append(y); pos=b0; sh+=cut
    y=x[pos:].copy(); 
    if pos: y[:576]*=np.linspace(0,1,576)
    return np.concatenate(out+[y]),m
def put(b,items):
    """items: (absolute start, samples, words, gain dB)"""
    s0=min(i[0] for i in items); s1=max(i[0]+len(i[1])/SR for i in items); x=np.zeros(int((s1-s0)*SR)+16); ws=[]
    for t,y,w,g in items: k=int((t-s0)*SR); x[k:k+len(y)]+=y*10**((g-3)/20); ws+=[(a,u+t,v+t) for a,u,v in w]
    d=D[b]; sf.write(A+f'lines/{b}.wav',x,SR,'PCM_24'); txt=' '.join(a for a,_,_ in ws); al=E.align(A+f'lines/{b}.wav',txt)
    return x,s0,s1,ws,al
def commit(b,items,text):
    x,s0,s1,ws,al=put(b,items); d=D[b]; sp=d['speech']; sp.update(t0=round(s0,3),t1=round(s1,3),text=text,words=[dict(w=a,t0=round(u,3),t1=round(v,3)) for a,u,v in ws]); sp['visemes']=E.visemes([(a,u-s0,v-s0,c,q) for (a,u,v),(_,_,_,c,q) in zip(ws,al)],end=s1-s0)
def piece(b,k,mx=None):
    x,w,o,c=old(b); a,z=o[k]; i,j=int(c[k]*SR),int(c[k+1]*SR); t=w[a][1]-c[k]; e=max(0,w[a][1]-.05); i=int(e*SR); j=min(j,int((w[z-1][2]+.12)*SR)); y=x[i:j].copy(); y[-960:]*=np.linspace(1,0,960); y[:240]*=np.linspace(0,1,240); ww=[(q,u-i/SR,v-i/SR) for q,u,v in w[a:z]]
    return tighten(y,ww,None,mx) if mx else (y,ww)
def cell(b,t0,t1): D[b]['t0']=round(t0,3); D[b]['t1']=round(t1,3)
L_=lambda y:len(y)/SR
def build():
    # level only
    for b,s in B0.items():
        if not s['speech']: continue
        x,w,o,c=old(b); g=G.get(b,(0,)*len(o)); assert len(g)==len(o),b; e=np.interp(np.arange(len(x))/SR,sum([[c[k]+(.02 if k else 0),c[k+1]-.02] for k in range(len(o))],[]),sum([[q,q] for q in g],[])); sf.write(A+f'lines/{b}.wav',x*10**((e-3)/20),SR,'PCM_24')
    # s01: open on the breathing
    y,w=piece('s01b01',1); commit('s01b01',[(.30,y,w,.5)],"Something is breathing outside this woman's tent.")
    # s06
    b0=D['s06b03']['t0']; cell('s06b03',b0,b0+4.0); cell('s06b04',b0+4.0,b0+9.15); cell('s06b05',b0+9.15,b0+13.2); cell('s06b06',b0+13.2,D['s06b06']['t1'])
    for b,pre,g in(('s06b04',.42,-3),('s06b05',.35,-2)): y,w=piece(b,0); commit(b,[(D[b]['t0']+pre-.05,y,w,g)],B0[b]['speech']['text'])
    t=D['s06b06']['t0']+.36; y1,w1=piece('s06b06',0,.5); y2,w2=piece('s06b06',1); y3,w3,_=new('s06b06.2'); a2=t+L_(y1)+1.0; a3=a2+L_(y2)+.42
    commit('s06b06',[(t,y1,w1,-2.7),(a2,y2,w2,-.3),(a3,y3,w3,.3)],'I said to myself, I must stay alive. I will live. I will not let Bennett have stepmother.')
    # s10 a duck
    y,w,_=new('s10b02.0'); commit('s10b02',[(395.56,y,w,-.5)],'A duck.')
    # s11
    n1,m1=piece('s11b01',0,.3); r,mr,_=new('s11b01.1'); a1,ma=piece('s11b02',0,.62); f1,mf=piece('s11b03',0,.36); k1,mk,_=new('s11b03.1',idx=0); k2,mk2,_=new('s11b03.2',idx=2); q,mq,_=new('s11b04.0'); h,mh,_=new('s11b04.1','s11b04.1c'); p,mp,_=new('s11b04.2'); z,mz=piece('s11b04',3)
    S=D['s11b01']['t0']; END=B0['s11b04']['t1']; 
    seq=[('s11b01',.30,n1,m1,1),('s11b01',.42,r,mr,-1.5),('s11b02',.85,a1,ma,-1.5),('s11b03',1.42,f1,mf,.8),('s11b03',.68,k1,mk,-.8),('s11b03',.30,k2,mk2,-1.8),('s11b04',1.0,q,mq,0),('s11b04',.32,h,mh,.5),('s11b04',.24,p,mp,.5),('s11b04',.48,z,mz,-2)]
    tot=sum(g+L_(y) for _,g,y,_,_ in seq); print('s11 needs %.2f + tail, has %.2f'%(tot,END-S),[round(L_(y),2) for _,_,y,_,_ in seq]); t=S; it={}
    for b,g,y,w,db in seq: t+=g; it.setdefault(b,[]).append((t,y,w,db)); t+=L_(y)
    print('s11 speech ends %.2f, scene ends %.2f'%(t,END)); TX={'s11b01':B0['s11b01']['speech']['text']+' He later took it back.','s11b02':B0['s11b02']['speech']['text'],'s11b03':'Knight\'s own father answered him. He wrote, "Ada Blackjack was a real heroine." Knight had promised her his Bible. His mother kept that promise.','s11b04':"So how did the seamstress outlive the explorers? When a trap didn't work, she looked, and set the trap again. When she couldn't shoot, she practiced. And somebody was waiting for her."}
    ids=list(it); e=[it[b][-1][0]+L_(it[b][-1][1]) for b in ids]; c=S
    for k,b in enumerate(ids): n=END if k==3 else e[k]+{0:.40,1:1.05,2:.45}[k]; cell(b,c,n); c=n; commit(b,it[b],TX[b])
    for a,b in zip(B['beats'],B['beats'][1:]): assert abs(a['t1']-b['t0'])<.002,(a['id'],a['t1'],b['t0'])
    for b in B['beats']:
        s=b['speech']
        if s: assert b['t0']-.001<=s['t0'] and s['t1']<=b['t1']+.001,(b['id'],b['t0'],b['t1'],s['t0'],s['t1'])
    N=int(round(T0['total']*SR)); v=np.zeros(N+SR)
    for b in B['beats']:
        if b['speech']: x,_=sf.read(A+f"lines/{b['id']}.wav"); i=int(b['speech']['t0']*SR); v[i:i+len(x)]+=x
    pk=np.abs(v).max(); print('voice peak %.2f'%pk); sf.write(A+'voice.wav',np.clip(v[:N],-.999,.999),SR,'PCM_24'); json.dump(B,open(A+'timeline.json','w'),indent=1,ensure_ascii=False)
    for b in B['beats']:
        o=B0[b['id']]; s,t=b['speech'],o['speech']
        if (b['t0'],b['t1'])!=(o['t0'],o['t1']) or s and (s['t0'],s['t1'],s['words'])!=(t['t0'],t['t1'],t['words']): print(b['id'],f"beat {o['t0']}-{o['t1']} -> {b['t0']}-{b['t1']}",s and f"speech {t['t0']}-{t['t1']} -> {s['t0']}-{s['t1']} | "+' '.join(f"{q['w']}@{q['t0']:.2f}" for q in s['words']))
    sc={}; so={}
    for d,X in((sc,B['beats']),(so,T0['beats'])):
        for b in X: d.setdefault(b['scene'],[b['t0'],0])[1]=b['t1']
    assert sc==so; print('scene boundaries identical')
if __name__=='__main__': build()
