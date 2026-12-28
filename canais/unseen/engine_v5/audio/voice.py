"""Dialogue edit: picks -> trimmed, re-timed pauses, treatment by emotion, levelled -> lines/<beat>.wav, timeline.json, voice.wav"""
import json,os,re,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,sosfilt,lfilter
sys.path[:0]=['/home/claude/filme/audio']; from lines import LINES; import listen as E
A='/home/claude/filme/audio/'; SR=48000; os.makedirs(A+'lines',exist_ok=True)
S=json.load(open('/home/claude/filme/story/script.json')); PK=json.load(open(A+'pick.json'))
# seconds of picture for silent beats, and holds that need more air than the script's number because of a visible action
SILENT={'s01b02':4.0,'s01b04':8.4,'s05b01':6.0,'s06b03':4.6,'s07b01':9.6,'s10b04':8.6,'s12b02':9.0}
POST={'s01b07':3.2,'s02b07':2.2,'s03b05':1.9,'s04b04':1.2,'s04b05':1.3,'s04b06':1.6,'s05b07':1.3,'s05b08':1.2,'s07b07':3.0,'s08b05':1.6,'s08b06':1.6,'s10b03':1.2,'s10b08':2.0}
def bq(x,typ,f,g=0,q=.707):
    a=10**(g/40); w=2*np.pi*f/SR; al=np.sin(w)/(2*q); c=np.cos(w)
    if typ=='pk': b,d=[1+al*a,-2*c,1-al*a],[1+al/a,-2*c,1-al/a]
    elif typ=='ls': s=2*np.sqrt(a)*al; b=[a*((a+1)-(a-1)*c+s),2*a*((a-1)-(a+1)*c),a*((a+1)-(a-1)*c-s)]; d=[(a+1)+(a-1)*c+s,-2*((a-1)+(a+1)*c),(a+1)+(a-1)*c-s]
    else: s=2*np.sqrt(a)*al; b=[a*((a+1)+(a-1)*c+s),-2*a*((a-1)+(a+1)*c),a*((a+1)+(a-1)*c-s)]; d=[(a+1)-(a-1)*c+s,2*((a-1)-(a+1)*c),(a+1)-(a-1)*c-s]
    return lfilter(np.array(b)/d[0],np.array(d)/d[0],x)
def kw(x): return bq(bq(x,'hs',1500,4),'pk',38,0) if len(x)<100 else sosfilt(butter(2,38,'high',fs=SR,output='sos'),bq(x,'hs',1500,4))
def loud(x):
    """gated K-weighted loudness of the spoken part (LUFS), works for half-second lines"""
    y=kw(x); n=int(.1*SR); e=np.array([(y[i:i+n]**2).mean() for i in range(0,max(1,len(y)-n),n//2)]); g=e[e>e.max()*10**(-1.6)]; return -.691+10*np.log10(g.mean()+1e-12)
def loudw(x):
    """what the mix measures: K energy in 400 ms windows, gated 12 dB under the loudest"""
    y=kw(np.pad(x,SR//4)); n=int(.4*SR); e=np.array([(y[i:i+n]**2).mean() for i in range(0,max(1,len(y)-n),n//8)]); g=e[e>e.max()*10**-1.2]; return -.691+10*np.log10(g.mean()+1e-12)
def comp(x,th=-22,ra=2.2,at=.006,re=.12):
    e=np.abs(x); a=np.exp(-1/(at*SR)); r=np.exp(-1/(re*SR)); st=16; ee=e[:len(e)//st*st].reshape(-1,st).max(1); a**=st; r**=st; v=0; o=np.zeros(len(ee))
    for i,q in enumerate(ee): v=q+(v-q)*(a if q>v else r); o[i]=v
    g=np.minimum(0,(th-20*np.log10(o+1e-6))*(1-1/ra)); return x*10**(np.interp(np.arange(len(x)),np.arange(len(g))*st,g)/20)
def deess(x,amt=5):
    s=sosfiltfilt(butter(2,[5200,11000],'band',fs=SR,output='sos'),x); n=int(.004*SR); e=np.sqrt(np.convolve(s**2,np.ones(n)/n,'same')); t=np.sqrt(np.convolve(x**2,np.ones(int(.05*SR))/int(.05*SR),'same'))+1e-5; r=e/t; g=np.clip((r-.35)/.35,0,1); return x-s*g*(1-10**(-amt/20))
def breathy(x,amt):
    """stage whisper: the voiced buzz is turned down, breath noise shaped by the same mouth (WORLD spectral envelope) comes up"""
    import pyworld as pw
    x=x.astype(np.float64); f0,t=pw.harvest(x,SR,f0_floor=60,f0_ceil=500); sp=pw.cheaptrick(x,f0,t,SR); ap=np.ones_like(sp); w=pw.synthesize(np.zeros_like(f0),sp,ap,SR)[:len(x)]; w=np.pad(w,(0,len(x)-len(w)))
    w=sosfiltfilt(butter(2,350,'high',fs=SR,output='sos'),w); w=bq(w,'hs',2500,3); rx=np.sqrt((x**2).mean()); w*=rx/(np.sqrt((w**2).mean())+1e-9)
    v=bq(x,'ls',320,-9*amt); return v*(1-.62*amt)+w*.75*amt
def weak(x,amt):
    """less chest, less edge, small unsteadiness"""
    x=bq(bq(x,'ls',220,-5*amt),'hs',4200,-4*amt); n=len(x); r=np.random.default_rng(n); m=sosfiltfilt(butter(2,7,'low',fs=SR,output='sos'),r.standard_normal(n+SR))[:n]; m/=np.abs(m).max()+1e-9; return x*(1+.22*amt*m)
EQ={'Algenib':lambda x:bq(bq(x,'pk',260,-1.5,1),'pk',3200,1.5,.9),'Leda':lambda x:bq(bq(x,'ls',200,1),'pk',2800,1,.9),'Algieba':lambda x:bq(bq(x,'pk',180,-1,1),'pk',2600,2,.8),'Achird':lambda x:bq(x,'pk',3000,1,.9)}
def edge(x):
    n=int(.01*SR); e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); th=max(e.max()*10**(-33/20),1e-4); e=np.array([np.sort(e[max(0,k-3):k+4])[2 if 3<=k<len(e)-3 else 0] for k in range(len(e))]); i=np.where(e>th)[0]; a=max(0,i[0]*n-int(.045*SR)); b=min(len(x),(i[-1]+1)*n+int(.13*SR)); return a,b
def fio(x,a=.008,b=.05): x=x.copy(); n=int(a*SR); m=int(b*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m)**1.5; return x
def one(key,L):
    p=PK[key]; x,sr=sf.read(p['file']); assert sr==SR; al=E.align(p['file'],p['text']); W=E.words_of(p['text']); a,b=edge(x)
    # sentence boundaries by words of the script text
    segs=[s for s in re.split(r'(?<=[.?!])\s+',L['variants'][0]) if s.strip()]; cnt=np.cumsum([len(E.words_of(s)) for s in segs])[:-1]; cuts=[]
    n=int(.01*SR); e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1)); floor=e.max()*10**(-33/20)
    lvl=20*np.log10(e/e.max()+1e-9)
    for c,g in zip(cnt,L['gaps']):
        i0=int(al[c-1][1]/.01); i1=max(i0+4,int(al[c][1]/.01)+1); m=i0+int(np.argmin(np.convolve(e[i0:i1],np.ones(3)/3,'same')))
        u=i0
        while u<m and lvl[u:u+11].max()>-32: u+=1   # 110 ms of real quiet: a stop closure inside a word is not a pause
        k=i1
        while k>m and lvl[max(0,k-4):k].max()>-32: k-=1
        cuts.append((u*n,k*n,g) if k-u>2 else (m*n,m*n+1,max(0,g*.6)))
    from scipy.ndimage import median_filter
    e=median_filter(e,7)
    # undirected silences longer than the cap are tightened
    k=max(1,int(a/n)); 
    while k<b//n-1:
        if e[k]<floor:
            j=k
            while j<b//n-1 and e[j]<floor: j+=1
            if (j-k)*.01>L['cap'] and k*n>a and not any(u<=j*n and v>=k*n for u,v,_ in cuts): cuts.append((k*n,j*n,L['cap']))
            k=j
        k+=1
    cuts.sort()
    out=[];pos=a;tm=[] # time map pieces (src0,src1,dst0)
    d=0
    for u,v,g in cuts:
        keep=int(min(.10,g/2)*SR); y=fio(x[pos:min(u+keep,v if v>u+1 else u+1)],.004,.04); out.append(y); tm.append((pos/SR,(pos+len(y))/SR,d/SR)); d+=len(y); pre=int(min(.04,g/3)*SR); z=max(0,int(g*SR)-(len(y)-(u-pos))-pre); out.append(np.zeros(z)); d+=z; pos=max(v-pre,pos+len(y)) if v>u+1 else u+1
    y=fio(x[pos:b],.004,.06); out.append(y); tm.append((pos/SR,b/SR,d/SR)); y=np.concatenate(out)
    y=sosfiltfilt(butter(2,68,'high',fs=SR,output='sos'),y); y=EQ[L['voice']](y); y*=10**((-18-loud(y))/20)
    if L.get('weak'): y=weak(y,L['weak'])
    if L.get('breath'): y=breathy(y,L['breath'])
    y=comp(deess(y)); y*=10**((-17+L.get('lvl',0)-loudw(y))/20); y=fio(y)
    def mp(t):
        for s0,s1,d0 in tm:
            if t<=s1: return max(d0,d0+t-s0)
        return len(y)/SR
    al2=[(w,mp(u),max(mp(u)+.04,mp(v)),[(mp(c0),mp(c1)) for c0,c1 in ch],sc) for w,u,v,ch,sc in al]
    # CTC ends are early: extend each word to the energy end, never past the next word
    n=int(.01*SR); e=np.sqrt((y[:len(y)//n*n].reshape(-1,n)**2).mean(1)); th=e.max()*10**(-30/20); fx=[]
    for i,(w,u,v,ch,sc) in enumerate(al2):
        nx=al2[i+1][1]-.02 if i+1<len(al2) else len(y)/SR; k=int(v/.01)
        while k<len(e) and k*.01<nx and e[k]>th: k+=1
        k0=int(u/.01); lo=(fx[-1][2] if fx else 0)
        while k0>0 and (k0-1)*.01>=max(lo,u-.06) and e[k0-1]>th: k0-=1
        fx.append((w,k0*.01,max(v,min(nx,k*.01)),ch,sc))
    return y,fx
def main():
    from concurrent.futures import ThreadPoolExecutor
    T=1.2; beats=[]; items=[]   # 1.2 s of picture and wind before anything else
    T=0.; cache={}
    for sc in S['scenes']:
        for b in sc['beats']:
            i=b['id']; t0=T; sp=None
            if i in LINES:
                pc=[];t=0;al=[]; 
                for k,L in enumerate(LINES[i]):
                    y,w=one(f'{i}.{k}',L)
                    if k: t+=L.get('pre',.4)
                    pc.append((t,y)); al+=[(a,u+t,v+t,[(c+t,d+t) for c,d in ch],s) for a,u,v,ch,s in w]; t+=len(y)/SR
                x=np.zeros(int(t*SR)+10)
                for u,y in pc: x[int(u*SR):int(u*SR)+len(y)]+=y[:len(x)-int(u*SR)]
                en=LINES[i][0]; sf.write(A+f'lines/{i}.wav',x,SR,'PCM_24'); s0=t0+LINES[i][0].get('pre',.4); s1=s0+t; items.append((s0,x))
                sp=dict(file=f'audio/lines/{i}.wav',t0=round(s0,3),t1=round(s1,3),speaker=(b['speaker'] or 'NARRATOR'),text=b['text'],words=[dict(w=a,t0=round(s0+u,3),t1=round(s0+v,3)) for a,u,v,_,_ in al],visemes=E.visemes(al,end=t))
                T=s1+POST.get(i,min(b['hold'],.35+.6*b['hold']))
            else: T=t0+SILENT[i]
            beats.append(dict(id=i,scene=sc['id'],kind=b['kind'],set=b.get('set_override',sc['set']),state=b.get('state_override',sc['state']),t0=round(t0,3),t1=round(T,3),speech=sp))
    T=np.ceil(T*24)/24; beats[-1]['t1']=round(float(T),3); json.dump(dict(fps=24,total=round(float(T),3),beats=beats),open(A+'timeline.json','w'),indent=1,ensure_ascii=False)
    v=np.zeros(int(T*SR)+SR,np.float32)
    for s,x in items: v[int(s*SR):int(s*SR)+len(x)]+=x
    sf.write(A+'voice.wav',v[:int(T*SR)],SR,'PCM_24'); W=sum(len(b['speech']['words']) for b in beats if b['speech']); print('total %.1f s = %d:%04.1f, words %d'%(T,T//60,T%60,W))
    q={}
    for b in beats: q.setdefault(b['scene'],[b['t0'],0])[1]=b['t1']
    print({k:(round(a,1),round(c-a,1)) for k,(a,c) in q.items()})
if __name__=='__main__': main()
