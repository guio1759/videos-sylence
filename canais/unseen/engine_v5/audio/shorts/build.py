"""python3 build.py voice|mix [s1 ..]   voice: assemble + word times (sN_words.json, sN_voice.wav); mix: segments from plan.py -> sN_mix.wav + sN.json"""
import sys,json,os,re,numpy as np,soundfile as sf
H='/home/claude/filme/audio/'; O=H+'shorts/'; sys.path[:0]=[H]
import listen as E; from importlib import util as iu
def mod(n,p): s=iu.spec_from_file_location(n,p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
SPOKEN={'1923':'nineteen twenty three','28':'twenty eighth','1':'first'}
def words_of(t): t=re.sub(r'\[[^\]]*\]',' ',t); t=re.sub(r'\d+',lambda m:SPOKEN[m[0]],t); return [w for w in re.findall(r"[A-Za-zñÑ'’\-]+",t) if re.search('[A-Za-z]',w)]
E.words_of=words_of
SR=48000; TL=json.load(open(H+'timeline.json')); TB={b['id']:b for b in TL['beats']}
def tokens(text,ws):
    """display words of the script with the time of the spoken word(s)"""
    o=[];i=0
    for k in text.split(): n=len(words_of(k)); o.append((k,ws[i][1],ws[i+n-1][2])); i+=n
    assert i==len(ws),(text,len(ws)); return o
def voice(s):
    S=mod('sc',O+'script.py').S[s]; V=mod('fv',H+'voice.py'); PK=json.load(open(O+'pick.json')); CH=json.load(open(O+'choice.json')) if os.path.exists(O+'choice.json') else {}; t=0; y=[]; items=[]
    for i,q in enumerate(S['items']):
        t+=q['pre']
        if q['k']=='n':
            p=PK[f'{s}.{i}'][CH.get(f'{s}.{i}',0)]; V.PK['x']=p; a,al=V.one('x',q['L']); ws=[(w,u,v) for w,u,v,_,_ in al]; txt=q['L']['variants'][0]; it=dict(k='n')
        else:
            sp=TB[q['beat']]['speech']; a,_=sf.read(H+f"lines/{q['beat']}.wav"); a=a*10**((-17+{'s08b02':-.5,'s08b03':-.5,'s08b04':-.5}.get(q['beat'],0)-V.loudw(a))/20); ws=[(w['w'],w['t0']-sp['t0'],w['t1']-sp['t0']) for w in sp['words']]; txt=sp['text']; it=dict(k='f',beat=q['beat'],film=sp['t0'],speaker=sp['speaker'],sync=q['cont'])
        it.update(t0=t,t1=t+len(a)/SR,text=txt,words=[(w,round(t+u,3),round(t+v,3)) for w,u,v in tokens(txt,ws)]); items.append(it); y.append((t,a)); t+=len(a)/SR
    x=np.zeros(int((t+1.6)*SR))
    for u,a in y: k=int(u*SR); x[k:k+len(a)]+=a
    print(s,'speech ends %.2f total %.2f'%(t,t+1.6))
    sf.write(O+f'{s}_voice.wav',x*10**(-3/20),SR,'PCM_24'); json.dump(dict(end=t,items=items),open(O+f'{s}_words.json','w'),indent=1,ensure_ascii=False)
    for i,it in enumerate(items): print(' ',i,it.get('beat',''),f"{it['t0']:.2f}-{it['t1']:.2f}",' '.join(f'{w}@{u:.2f}' for w,u,v in it['words']))
if __name__=='__main__' and sys.argv[1]=='voice':
    for s in sys.argv[2:] or ['s1','s2','s3','s4','s5','s6']: voice(s)
def segs(s,W):
    PL=mod('pl',O+'plan.py').P[s]; LIM=json.load(open(O+'shot_limits.json')); T=W['end']+1.6; R=[]
    for shot,a,t in PL:
        if t is None:      # continuous with the previous picture: starts at the shot's own first frame
            it=W['items'][int(a[4:])]; a=LIM[shot][0]; t=it['t0']+a-it['film']
        elif isinstance(a,str): it=W['items'][int(a[4:])]; a=it['film']+t-it['t0']
        R.append([shot,a,t])
    q=lambda t,c=0:(np.floor(t*24+1e-6) if c else round(t*24))/24; Z=[]; cont=[x[2] is None for x in PL]+[0]
    for i,((sh,a,t),nx) in enumerate(zip(R,R[1:]+[[0,0,T]])):
        t0,t1=q(t,cont[i]),q(nx[2],cont[i+1]) if nx[2]!=T else T; t0,t1=float(t0),float(t1)
        if a is None: Z.append(dict(shot=sh,**{'in':None,'out':None},t0=round(t0,3),t1=round(t1,3))); continue
        a+=t0-t; b=a+t1-t0; l=LIM[sh]
        if a<l[0]-1e-3: d=l[0]-a; print('   nudge',s,sh,'in %.3f->%.3f'%(a,l[0])) if d>.045 else None; a+=d; b+=d
        if 0<b-l[1]<.02: b=l[1]
        if b>l[1]+1e-3: print('   !!',s,sh,'out %.3f over limit %.3f'%(b,l[1]))
        Z.append(dict(shot=sh,**{'in':round(a,3),'out':round(b,3)},t0=round(t0,3),t1=round(t1,3)))
    return Z,T
def caps(words,mx=21):
    """phrases (pause or full stop) cut into even chunks of <= mx characters that do not end on a small word"""
    ph=[[]]
    for k,w in enumerate(words):
        if ph[-1] and (w[1]-ph[-1][-1][2]>.40 or ph[-1][-1][0].rstrip('"')[-1] in '.?!:'): ph.append([])
        ph[-1].append(w)
    out=[]
    for p in ph:
        n=len(p); ln=lambda i,j:len(' '.join(x[0] for x in p[i:j])); best=[0]+[1e9]*n; bk=[0]*(n+1)
        for j in range(1,n+1):
            for i in range(j-1,-1,-1):
                if ln(i,j)>mx: break
                w=p[j-1][0].lower().strip('.,"'); c=best[i]+((mx-3-ln(i,j))/6)**2+1.2+(2.5 if j<n and w in 'a an the to of in on at for and her his with was were had'.split() else 0)+(3 if ln(i,j)<7 and n>1 else 0)-(.8 if p[j-1][0][-1]==',' else 0)
                if c<best[j]: best[j]=c; bk[j]=i
        j=n; r=[]
        while j: r.append(p[bk[j]:j]); j=bk[j]
        out+=r[::-1]
    out=[dict(text=' '.join(x[0] for x in c),t0=round(max(0,c[0][1]-.03),3),t1=round(c[-1][2]+.12,3)) for c in out]
    for a,b in zip(out,out[1:]): a['t1']=round(b['t0'] if b['t0']-a['t1']<.35 else a['t1'],3)
    return out
def mix(s,M):
    from scipy.signal import butter,sosfilt,resample_poly
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    import pyloudnorm as pyln
    W=json.load(open(O+f'{s}_words.json')); Z,T=segs(s,W); SC=mod('sc',O+'script.py').S[s]; mf,ms=mod('pl',O+'plan.py').MUS[s]; N=int(T*SR); m=N//480+1; X=lambda:np.zeros((N,2),np.float32)
    v,_=sf.read(O+f'{s}_voice.wav'); v=v[:N]*10**(3/20)*.7071; V=X(); V[:len(v)]=v[:,None]
    B={k:np.load(f'/home/claude/work/bus_{k}.npy',mmap_mode='r') for k in('fx','bed')}; bus=dict(fx=X(),bed=X(),music=X())
    for k,tail,g in(('fx',.22,3),('bed',.12,1)):
        for z in Z:
            if z['in'] is None: continue
            a=int(z['in']*SR); n=int((z['t1']-z['t0']+tail)*SR); y=np.array(B[k][a:a+n],np.float32); f=int((.006 if k=='fx' else .05)*SR); y[:f]*=np.linspace(0,1,f)[:,None]; h=int(tail*SR); y[-h:]*=(np.cos(np.linspace(0,np.pi/2,h))**2)[:,None]; M.put(bus[k],int(z['t0']*SR),y*10**(g/20))
    e=int(Z[-1]['t0']*SR); L=bus['bed'][max(0,e-SR//2):e]   # end card: no hole under the last line, only the tone and the music
    y=M.load(f'/home/claude/musica/{mf}.mp3')[int(ms*SR):int(ms*SR)+N].copy(); bus['music'][:len(y)]=M.fades(y,.35,1.3)*10**(-8/20); M._c.clear()
    r=np.random.default_rng(3); tone=np.stack([sosfilt(butter(1,400,'low',fs=SR,output='sos'),r.standard_normal(N)) for _ in(0,1)],1).astype(np.float32); tone*=np.float32(10**(-60/20)/np.sqrt((tone**2).mean()))
    ws=[w for it in W['items'] for w in it['words']]; talk=np.zeros(N//480,bool)
    for _,a,b in ws: talk[max(0,int(a*100)-3):int(b*100)+4]=True
    tk=talk.copy(); k=np.where(talk)[0]
    for a,b in zip(k[:-1],k[1:]):
        if 1<b-a<60: tk[a:b]=True
    lv=M.lev(V,.4); g=lv[tk]; ref=10*np.log10((10**(g[g>g.max()-12]/10)).mean()); out=V+tone
    for n,cap in(('music',-20.5),('bed',-20.5),('fx',-17.5)):
        x=bus[n]; l=M.lev(x,.4 if n!='fx' else .12); q=np.where(tk if n!='fx' else talk,np.minimum(0,ref+cap-l),0); q=M.smooth(q,.2 if n!='fx' else .05,.7 if n!='fx' else .18); x*=(10**(np.interp(np.arange(N),np.arange(len(q))*480+240,q)/20)).astype(np.float32)[:,None]; out=out+x
    me=pyln.Meter(SR); G=0
    def lim(x,c):
        p=np.maximum(np.abs(x).max(1),np.abs(resample_poly(x,2,1,axis=0)[1::2]).max(1)[:len(x)]); n=int(.004*SR); g=np.minimum(1,c/np.maximum(1e-9,maximum_filter1d(p,2*n+1))); h=g[::16]; o=np.empty(len(h)); z=1.
        for i,a in enumerate(h): z=a if a<z else z+(a-z)*.006; o[i]=z
        g=np.minimum(g,np.interp(np.arange(len(g)),np.arange(len(h))*16,o)); return x*uniform_filter1d(g,n).astype(np.float32)[:,None]
    y=out
    for _ in range(5): G+=-14-me.integrated_loudness(y); y=lim(out*np.float32(10**(G/20)),10**(-1.6/20))
    I=me.integrated_loudness(y); P=20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max()); y[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None].astype(np.float32); sf.write(O+f'{s}_mix.wav',y,SR,'PCM_24')
    pw=lambda x:10*np.log10((10**(M.lev(x,.4)[talk]/10)).mean()); d={n:pw(V)-pw(x) for n,x in bus.items()}; al=pw(V)-pw(bus['fx']+bus['bed']+bus['music']+tone)
    # checks by transcription
    txt=' '.join(it['text'] for it in W['items']); D=E.norm(re.sub(r'\b(28|1)\b',lambda k:{'28':'twenty eighth','1':'first'}[k[0]],txt)); t=''
    for it in W['items']: q0=max(0,int((it['t0']-.2)*SR)); t+=' '+E.asr((y[q0:int((it['t1']+.25)*SR)],SR))[0]
    t=re.sub(r'\b28(th)?\b','twenty eighth',t); t=re.sub(r'\b1(st)?\b','first',t); w=E.wer(' '.join(D),t)
    C=caps(ws); json.dump(dict(id=s,title=SC['title'],hook=SC['hook'],question=SC['question'],slot=SC['slot'],fps=24,total=round(T,3),end_card=dict(t0=Z[-1]['t0'],t1=Z[-1]['t1'],credit=f"Music: {mf.replace('_',' ')}, Kevin MacLeod (incompetech.com), CC BY 4.0"),audio=f'audio/shorts/{s}_mix.wav',segments=Z,words=[dict(w=a,t0=b,t1=c) for a,b,c in ws],captions=C,lines=[dict(speaker=it.get('speaker','NARRATOR'),t0=round(it['t0'],3),t1=round(it['t1'],3),text=it['text'],film=it.get('film') and round(it['film'],3),lipsync=bool(it.get('sync'))) for it in W['items']]),open(O+f'{s}.json','w'),indent=1,ensure_ascii=False)
    print(f"{s} | {T:.2f} s | first word {ws[0][1]:.2f} | {I:.2f} LUFS | TP {P:.2f} | under voice: music {d['music']:.1f}, bed {d['bed']:.1f}, fx {d['fx']:.1f}, all {al:.1f} | WER {w*100:.1f}% | caps {len(C)} longest {max(len(c['text']) for c in C)} | segs {len(Z)}"); 
    if w>0: print('   heard:',t)
if __name__=='__main__' and sys.argv[1]=='mix':
    M=mod('fmix',H+'mix.py')
    for s in sys.argv[2:] or ['s1','s2','s3','s4','s5','s6']: mix(s,M)
