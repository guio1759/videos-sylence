"""python3 mix.py  ->  reads timeline.json + voice.wav + cues.json, writes mix.wav, stems/, report.md   (~1-2 min, 1 core)
Move an effect: change "beat"/"offset" (seconds from the start of that beat) in cues.json, or give an absolute "t", and run again.
cue: id, type fx|bed|music, file, beat+offset or t, [to_beat+to_offset] end, src_in, gain_db, fade_in, fade_out, pan -1..1, space, pitch, duck(false = never ducked), anchor, reason
gain_db: fx = dB on a file whose peak is -6 dBFS; bed = dB on a file at -26 dBFS rms; music = dB on a track levelled to -20 LUFS.
Everything that is not voice is held at least 18-19 dB below the voice while somebody talks (adaptive, smooth), so moving a cue can never bury a word."""
import json,os,sys,subprocess,numpy as np,soundfile as sf,pyloudnorm as pyln
from scipy.signal import fftconvolve,butter,sosfiltfilt,sosfilt,resample_poly
from scipy.ndimage import maximum_filter1d,minimum_filter1d,uniform_filter1d
A=os.path.dirname(os.path.abspath(__file__))+'/'; SR=48000; HOP=480
TL=json.load(open(A+'timeline.json')); CU=[c for c in json.load(open(A+'cues.json'))['cues'] if not c.get('off')]; B={b['id']:b for b in TL['beats']}; N=int(round(TL['total']*SR))
def bp(x,lo,hi,ax=0): return sosfiltfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x,axis=ax)
def ir(T,lo,hi,pre=.0,early=(),seed=0,sl=6.9):
    r=np.random.default_rng(seed); n=int(T*SR); t=np.arange(n)/SR; h=r.standard_normal((n,2))*np.exp(-sl*t/T)[:,None]; h=bp(h,lo,hi); h/=np.sqrt((h**2).sum(0)); h=np.vstack([np.zeros((int(pre*SR),2)),h])
    for d,g,p in early: h=np.pad(h,((0,max(0,int(d*SR)+2-len(h))),(0,0))); h[int(d*SR)]+=[g*(1-p),g*(1+p)]
    return h
E1=((.0045,.7,-.4),(.0081,.55,.5),(.0127,.4,-.2))
IR={'tent':(ir(.16,180,3200,.003,E1,1),-16.5),'snowhouse':(ir(.13,160,2300,.003,E1,2),-17),'room':(ir(.42,150,5000,.006,E1,3),-17),'porch':(ir(.30,200,3500,.012,((.017,.5,.3),),4),-19),
    'out':(ir(1.1,250,1900,.05,((.09,.22,.4),(.21,.12,-.5)),5),-22),'arctic':(ir(4.2,120,1300,.12,((.31,.5,.6),(.74,.33,-.6),(1.32,.2,.3)),6,5.0),-11),'fog':(ir(1.6,120,900,.06,((.12,.25,.3),),7),-10),'hall':(ir(2.6,200,4000,.02,(),8),-12),
    'deck':(ir(.9,250,3200,.03,((.034,.35,-.5),(.071,.2,.4)),11),-20),'sea':(ir(.7,300,2200,.05,(),12),-29),'steel':(ir(1.5,220,2800,.03,((.041,.5,.5),(.083,.3,-.5),(.16,.2,.2)),13),-15),'cabin':(ir(.22,160,3600,.003,E1,14),-15),
    'wheelhouse':(ir(.18,200,4800,.003,E1,15),-18),'memory':(ir(2.8,300,2600,.05,((.23,.35,.3),(.46,.2,-.3)),16,5.0),-9),'inquiry':(ir(1.2,180,3600,.018,((.022,.3,.4),),17),-16)}
def verb(x,sp,wet=0):
    h,g=IR[sp]; w=np.stack([fftconvolve(x[:,c],h[:,c]) for c in(0,1)],1)*10**((g+wet)/20); y=np.zeros((len(w),2)); y[:len(x)]=x; return y+w
def kwf(x):
    # K weighting (BS.1770) on 48 kHz
    from scipy.signal import lfilter
    y=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0); return lfilter([1.,-2.,1.],[1,-1.99004745483398,.99007225036621],y,axis=0)
def lev(x,win=.4):
    """short-term K loudness every 10 ms (LUFS)"""
    q=np.zeros(len(x)//HOP)
    for c in range(x.shape[1]): p=kwf(x[:,c].astype(np.float64))**2; q+=p[:len(p)//HOP*HOP].reshape(-1,HOP).mean(1); del p
    return -.691+10*np.log10(uniform_filter1d(q,int(win/.01))+1e-12)
_c={}
def load(f):
    if f in _c: return _c[f]
    if f.endswith('.mp3'):
        r=subprocess.run(['ffmpeg','-v','quiet','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32).reshape(-1,2); x=x*np.float32(1)*10**((-20-pyln.Meter(SR).integrated_loudness(x))/20).__float__(); return x.astype(np.float32)
    else:
        x,sr=sf.read(A+f if not f.startswith('/') else f)
    x=x.astype(np.float32); _c[f]=x; return x
def tm(c,k='',d=None):
    if k+'t' in c: return c[k+'t']
    b=c.get(k+'beat'); return d if b is None else B[b]['t0']+c.get(k+'offset',0)
def fades(y,a,b):
    a=min(int(a*SR),len(y)//2); b=min(int(b*SR),len(y)//2)
    if a: y[:a]*=(np.sin(np.linspace(0,np.pi/2,a))**2)[:,None]
    if b: y[-b:]*=(np.cos(np.linspace(0,np.pi/2,b))**2)[:,None]
    return y
def cue(c):
    x=load(c['file']); t=tm(c); g=10**(c.get('gain_db',0)/20); s=int(c.get('src_in',0)*SR)
    if c['type']=='fx':
        y=x[s:]; 
        if 'dur' in c: y=y[:int(c['dur']*SR)]
        if c.get('pitch'): k=c['pitch']; y=resample_poly(y,100,int(100*k))
        if c.get('lp'): y=sosfiltfilt(butter(2,c['lp'],'low',fs=SR,output='sos'),y)
        p=c.get('pan',0); th=(p+1)*np.pi/4; y=np.stack([y*np.cos(th),y*np.sin(th)],1)*1.0; y=fades(y,c.get('fade_in',.0),c.get('fade_out',.01))
        if c.get('space'): y=verb(y,c['space'],c.get('wet',0))
    elif c['type']=='bed':
        L=int((tm(c,'to_')-t)*SR); o=(np.arange(L)+s)%len(x); q=(o+len(x)//3)%len(x); r=(o+2*len(x)//3)%len(x); y=np.stack([.8*x[o]+.6*x[q],.8*x[o]*0+.8*x[r]+.6*x[q]],1); y=fades(y,c.get('fade_in',2),c.get('fade_out',2))
        if c.get('lp'): y=sosfiltfilt(butter(2,c['lp'],'low',fs=SR,output='sos'),y,axis=0)
    else:
        L=int((tm(c,'to_')-t)*SR); y=x[s:s+L].copy(); y=fades(y,c.get('fade_in',1),c.get('fade_out',2))
        if len(y)<L-SR: print('  music shorter than cue',c['id'])
    return int(t*SR),y*g
def put(bus,i,y):
    if i<0: y=y[-i:]; i=0
    e=min(len(bus),i+len(y)); 
    if e>i: bus[i:e]+=y[:e-i]
def smooth(g,att,rel):
    """g in dB (<=0) at 10 ms; look-ahead attack, slow release, no steps"""
    k=int(att/.01); g=minimum_filter1d(g,2*k+1); o=np.empty(len(g)); v=0; r=.01/rel
    for i,q in enumerate(g): v=q if q<v else v+(q-v)*r; o[i]=v
    return uniform_filter1d(uniform_filter1d(o,k),k)
# room of each character voice: by (set, state), then by set; SPACE_BEAT wins. The narrator is always close and dry.
SPACE={'deep':'room','boatdeck':'deck','nightsea':'sea','desk':'inquiry',('home','inquiry'):'inquiry',('home','telephone'):'room','yacht':'out',('yacht','harbour'):'steel','cabin':'cabin'}
SPACE_BEAT={'s09b03':'wheelhouse','s09b04':'wheelhouse','s09b05':'memory','s09b06':'wheelhouse','s09b07':'wheelhouse','s09b10':'wheelhouse','s10b05':'memory','s08b03':'out','s08b08':'out'}
def VOICE_SPACE(b):
    if b['speech'] is None or b['speech']['speaker']=='NARRATOR': return None
    return SPACE_BEAT.get(b['id']) or SPACE.get((b['set'],b['state'])) or SPACE[b['set']]
LIFT=3.5
at=lambda b,o=0,k='t0': B[b][k]+o
MWIN=[(at('s09b13',0,'t1')-2,at('s10b01',.6)),(B['s11b07']['speech']['t1']+.4,at('s11b07',0,'t1'))]   # windows where music may come forward (beats, never absolute seconds)
LOUDER={}   # beat: cap in dB, where the ambience is the scene
def main():
    v,_=sf.read(A+'voice.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]; V=(np.stack([v,v],1)*.7071*10**(3/20))   # round 2: voice.wav carries 3 dB of headroom
    V=V.astype(np.float32); del v
    for b in TL['beats']:
        sp=VOICE_SPACE(b)
        if sp: i,j=int(b['speech']['t0']*SR),int(b['speech']['t1']*SR); seg=V[i:j].copy(); w=verb(seg,sp); k=np.float32(np.sqrt((seg**2).mean()/((w[:len(seg)]**2).mean()+1e-12))); V[i:j]=0; put(V,i,(w*k).astype(np.float32))   # same level with the room on
    bus={k:np.zeros((N,2),np.float32) for k in('fx','bed','music')}; hits=[]
    for c in CU:
        i,y=cue(c); y=y.astype(np.float32); put(bus[c['type']],i,y); hits.append((c,i/SR,len(y)/SR))
    r=np.random.default_rng(1); w=np.stack([sosfilt(butter(1,400,'low',fs=SR,output='sos'),r.standard_normal(N)).astype(np.float32) for _ in (0,1)],1); w*=np.float32(10**(-63/20)/np.sqrt((w**2).mean())); tone=w   # room tone, always there
    # ---- adaptive ducking against the voice
    m=N//HOP; talk=np.zeros(m,bool); ref=np.full(m,-17.); 
    lv=lev(V,.4)
    for b in TL['beats']:
        if not b['speech']: continue
        i,j=int(b['speech']['t0']*100),int(b['speech']['t1']*100); L=lv[i:j]; g=L[L>L.max()-12]; b['_v']=-.0+10*np.log10((10**(g/10)).mean())
        ws=b['speech']['words']; 
        for q in ws: talk[max(0,int(q['t0']*100)-3):int(q['t1']*100)+4]=True
        isl=[];
        for q in ws:
            if isl and q['t0']-isl[-1][1]<.3: isl[-1][1]=q['t1']
            else: isl.append([q['t0'],q['t1']])
        ph=[]
        for u,z in isl:
            k=lv[int(u*100):max(int(u*100)+8,int(z*100))]; k=k[k>k.max()-10]; ph.append(10*np.log10((10**(k/10)).mean()))
        b['_ph']=ph; P=[(u-.6 if n==0 else (isl[n-1][1]+u)/2, z+.9 if n==len(isl)-1 else (z+isl[n+1][0])/2,min(p,ph[max(0,n-1)]+3,ph[min(len(ph)-1,n+1)]+3)) for n,((u,z),p) in enumerate(zip(isl,ph))]
        for u,z,p in P: ref[max(0,int(u*100)):int(z*100)]=p
    # join talk islands closer than .9 s so that music does not pump between sentences
    k=np.where(talk)[0]; tk=talk.copy()
    for a,b_ in zip(k[:-1],k[1:]):
        if 1<b_-a<90: tk[a:b_]=True
    # music breathes: +3.5 dB in the gaps between phrases and in the two emotional windows, never above the 17 dB line
    k=np.where(talk)[0]; lift=np.zeros(m)
    for a,b_ in zip(k[:-1],k[1:]):
        if 45<=b_-a<=400: lift[a+4:b_-4]=LIFT
    for a,b_ in MWIN: lift[int(a*100):int(b_*100)]=LIFT
    lift=uniform_filter1d(uniform_filter1d(lift,25),25); win=np.zeros(m,bool)
    for a,b_ in MWIN: win[int(a*100):int(b_*100)]=True
    bus['music']*=(10**(np.interp(np.arange(N),np.arange(m)*HOP+HOP/2,lift)/20)).astype(np.float32)[:,None]
    CAP={'music':-20.5,'bed':-20.5,'fx':-19.0}; out=V+tone
    for n,x in bus.items():
        cap=np.full(m,CAP[n])
        if n=='music': cap=np.where(win|~talk,-17.0,cap)
        if n=='bed':
            for q,z in LOUDER.items(): cap[int(B[q]['t0']*100):int(B[q]['t1']*100)]=z
        l=lev(x,.4 if n!='fx' else .12); g=np.where(tk if n!='fx' else talk,np.minimum(0,ref+cap-l),0); s=smooth(g,.28 if n!='fx' else .05,1.1 if n!='fx' else .18); gg=(10**(np.interp(np.arange(N),np.arange(len(s))*HOP+HOP/2,s)/20)).astype(np.float32); x*=gg[:,None]; out+=x; del gg
    if '--bus' in sys.argv:   # for the shorts (shorts/build.py mix)
        for n in('fx','bed'): np.save(f'/home/claude/work/bus_{n}.npy',bus[n].astype(np.float32))
    # ---- master: -14 LUFS, true peak under -1.2
    me=pyln.Meter(SR); G=0
    def tp(x): return max(np.abs(resample_poly(x[k:k+SR*20],4,1,axis=0)).max() for k in range(0,len(x),SR*20))
    def limit(x,c):
        p=np.abs(x).max(1); p=np.maximum(p,np.abs(resample_poly(x,2,1,axis=0)[1::2]).max(1)[:len(p)]); n=int(.004*SR); g=np.minimum(1,c/np.maximum(1e-9,maximum_filter1d(p,2*n+1))); q=np.empty(len(g)//16+1); z=1.; h=g[::16]
        for i,a in enumerate(h): z=a if a<z else z+(a-z)*.006; q[i]=z
        q=q[:len(h)]; g=np.minimum(g,np.interp(np.arange(len(g)),np.arange(len(h))*16,q)); g=uniform_filter1d(g,n).astype(np.float32); return x*g[:,None]
    y=out
    for _ in range(4):
        L=me.integrated_loudness(y); G+=-14.0-L; y=limit(out*np.float32(10**(G/20)),10**(-1.55/20))
    L=me.integrated_loudness(y); P=20*np.log10(tp(y)); sf.write(A+'mix.wav',y,SR,'PCM_24'); os.makedirs(A+'stems',exist_ok=True); g=10**(G/20)
    for n,x in dict(voice=V,**bus).items(): sf.write(A+f'stems/{n}.flac',np.clip(x*np.float32(g),-1,1),SR)
    # ---- report
    bed=bus['music']+bus['bed']+tone; al=bed+bus['fx']; lb=lev(bed,.4); la=lev(al,.4); lm=lev(bus['music'],.4); fail=[]; R=[]
    for b in TL['beats']:
        i,j=int(b['t0']*100),int(b['t1']*100); s=b['speech']
        def mean(z,k): return 10*np.log10((10**(z[k]/10)).mean()) if k.any() else -99
        if s:
            k=np.zeros(m,bool); 
            for q in s['words']: k[int(q['t0']*100):int(q['t1']*100)]=True
            vv=b['_v']; d=vv-mean(lb,k); da=vv-mean(la,k); dm=vv-mean(lm,k); wc=len(s['words']); gaps=[round(q['t0']-p['t1'],2) for p,q in zip(s['words'],s['words'][1:]) if q['t0']-p['t1']>.25]; nt=b['t1']-s['t1']
            R.append(f"| {b['id']} | {s['speaker']} | {b['t0']:.1f} | {b['t1']-b['t0']:.1f} | {vv+G:.1f} | {'-' if dm>60 else f'{dm:.1f}'} | {d:.1f} | {da:.1f} | {wc/(s['t1']-s['t0']-sum(gaps)):.2f} | {wc/(s['t1']-s['t0']):.2f} | {' '.join(map(str,gaps))} | {nt:.1f} |")
            if d<15: fail.append(f"{b['id']}: bed only {d:.1f} dB below the voice")
            if da<15: fail.append(f"{b['id']}: bed+effects only {da:.1f} dB below the voice")
            if dm<15: fail.append(f"{b['id']}: music only {dm:.1f} dB below the voice")
        else: R.append(f"| {b['id']} | (acting) | {b['t0']:.1f} | {b['t1']-b['t0']:.1f} | | | bed {mean(lb,np.arange(m)//1*0+1>0) if 0 else 10*np.log10((10**(lb[i:j]/10)).mean())+G:.1f} LUFS | peak {20*np.log10(np.abs(y[int(b['t0']*SR):int(b['t1']*SR)]).max()):.1f} dB | | | | |")
    if abs(L+14)>.3: fail.append(f'loudness {L:.2f}')
    if P>-1.2: fail.append(f'true peak {P:.2f}')
    n=int(.1*SR); e=np.sqrt((y[:N//n*n].reshape(-1,n,2)**2).mean((1,2))); q=20*np.log10(e.min()+1e-9)
    if q<-75: fail.append(f'digital silence {q:.0f} dB')
    vs=np.array([b['_v'] for b in TL['beats'] if b['speech']]); mus=(lev(bus['music'],.4)+G>-58).mean()
    if mus>.55: fail.append(f'music on {mus*100:.0f}% of the film')
    fxon=(lev(bus['fx'],.4)+G>-48).mean()
    open(A+'report.md','w').write(f"# Mix report\nTotal {TL['total']:.1f} s ({int(TL['total']//60)}:{TL['total']%60:04.1f}). Integrated {L:.2f} LUFS, true peak {P:.2f} dBTP, quietest 100 ms {q:.0f} dBFS. Voice loudness per beat {vs.min()+G:.1f} to {vs.max()+G:.1f} LUFS. Music audible {mus*100:.0f}% of the film, effects {fxon*100:.0f}%. {len(CU)} cues.\n\n## Automatic failures\n"+('\n'.join('- '+f for f in fail) or 'None')+"\n\nColumns: voice = K-weighted level of the speech; music / bed / bed+fx = how many dB they sit under the voice while words are spoken; w/s net = words per second without pauses, gross = with pauses.\n\n| beat | who | start s | length s | voice LUFS | music dB under | bed dB under | bed+fx dB under | w/s net | w/s gross | pauses s | air after s |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n"+'\n'.join(R)+'\n')
    print(f'{L:.2f} LUFS, TP {P:.2f}, min {q:.0f} dBFS, gain {G:.1f}, music {mus*100:.0f}%, fx {fxon*100:.0f}%'); print('FAIL:',fail or 'none')
if __name__=='__main__': main()
