import subprocess,os,sys,math,json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageEnhance
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from voz import f as VF
F=24;W,H=1920,1080;TL=json.load(open(os.environ.get('TLF','tl.json')));S=TL['shots'];TOT=TL['total'];FR='fr'
ft=lambda s:ImageFont.truetype("fell.ttf",s)
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
SEP=((14,12,11),(236,228,214))
ph=ImageEnhance.Color(Image.open("img/cell.jpg").convert("RGB").resize((1920,1299),Image.LANCZOS)).enhance(.8)
yy,xx=np.mgrid[0:H,0:W]; vg=(1-.24*np.clip(((xx/W-.5)**2*3+(yy/H-.5)**2*3),0,1)**1.3)[...,None].astype(np.float32)
rng=np.random.default_rng(1); G=[(np.array(Image.fromarray(np.clip(128+rng.normal(0,30,(H//2,W//2)),0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR)).astype(np.float32)[...,None]-128)*.11 for _ in range(8)]
c_={}
def fr(i,t):
    j=min(int(t*12+1e-6),round((S[i]['b']-S[i]['a'])*12)-1); k=(i,max(0,j))
    if k not in c_:
        if len(c_)>6: c_.clear()
        c_[k]=Image.open(f"{FR}/{i:03d}_{k[1]:04d}.jpg").convert("RGB")
    return c_[k]
def hand(d,cx,cy,rx,ry,u,sd):
    n=int(60*u); p=[(cx+math.cos(-1.9+k/60*6.9)*(rx+3*math.sin(k*.35+sd))*(1+.04*k/60),cy+math.sin(-1.9+k/60*6.9)*(ry+3*math.cos(k*.3+sd))) for k in range(n+1)]
    if n>1: d.line(p,fill=(196,38,30),width=8,joint="curve")
def label(im,txt,a,xy=None,size=62,anchor="ls",sh=9):
    if a<=0: return im
    l=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); f=ft(size); xy=xy or (96,H-92)
    d.multiline_text(xy,txt,font=f,fill=(0,0,0,int(255*a)),stroke_width=7,stroke_fill=(0,0,0,int(225*a)),anchor=anchor,align="center"); l=l.filter(ImageFilter.GaussianBlur(sh)); d=ImageDraw.Draw(l); d.multiline_text(xy,txt,font=f,fill=(248,241,226,int(255*a)),anchor=anchor,align="center"); return Image.alpha_composite(im.convert("RGBA"),l).convert("RGB")
LG='TLF' not in os.environ; V0=TL['voice'][0]['at']; PEND=S[0]['b']
def photo(t,end=None):
    end=end or PEND; z=1.12-.12*sm(0,end-.3,t); im=ph.copy()
    if LG and t<PEND+1: d=ImageDraw.Draw(im); hand(d,765,470,95,215,sm(V0+.2,V0+.8,t),2)
    w,h=W/z,H/z; cx,cy=960,600; return im.transform((W,H),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC)
bw=lambda im,k:Image.blend(im,ImageOps.colorize(im.convert("L"),*SEP),k)
CR=["Photo: JJM / geograph.org.uk, CC BY-SA 2.0  ·  Chart of the Flannan Isles: Wikimedia Commons","Music: Kevin MacLeod (incompetech.com), CC BY 4.0:  Darkness Speaks · Echoes of Time · Bump in the Night · Ossuary 1 - A Beginning","Crypto · Oppressive Gloom · Gathering Darkness · Private Reflection","Sources: National Records of Scotland (NLC 3/1/1); Northern Lighthouse Board; Mike Dash, Fortean Studies; Mental Floss; History Hit; Wikipedia","Scenes are illustrative miniatures. Documents on the desk are recreations, except the superintendent's words.  Narration: AI voice."]
def shot(i,t):
    s=S[i];n=s['n'];u=t-s['a'];d=s['b']-s['a']
    if n=='PHOTO': return photo(t)
    if n=='PHOTO2':
        z=1+.10*sm(0,d,u); w,h=W/z,H/z; cx,cy=960,600; return ph.transform((W,H),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC)
    if n=='NAMES':
        b=Image.new("RGB",(W,H),(9,8,8)); a=sm(0,1.0,u); b=label(b,"James Ducat",sm(.3,1,u),(W/2,H*.36),74,"mm"); b=label(b,"Thomas Marshall",sm(.7,1.4,u),(W/2,H*.47),74,"mm"); b=label(b,"Donald MacArthur",sm(1.1,1.8,u),(W/2,H*.58),74,"mm"); b=label(b,"Lost from Eilean Mòr, December 1900",sm(1.8,2.5,u),(W/2,H*.70),44,"mm"); return Image.blend(fr(i-1,99),b,a)
    if n=='END':
        im=Image.new("RGB",(W,H),(10,9,9)); a=sm(.2,.9,u); im=label(im,"A wave, or something else?",a,(W/2,H*.36),104,"mm"); im=label(im,"Tell me in the comments",sm(1.2,1.9,u),(W/2,H*.47),56,"mm"); im=label(im,"THE UNSEEN STORY",sm(3.2,4,u),(W/2,H*.60),50,"mm")
        dd=ImageDraw.Draw(im); v=int(165*sm(4,5,u))+10
        for k,l in enumerate(CR): dd.text((W/2,H*.72+k*36),l,font=ft(26),fill=(v,v-4,v-12),anchor="mm")
        return im
    im=fr(i,u)
    if n=='reveal' and u<1.0: im=Image.blend(photo(t,PEND),im,sm(0,1.0,u))
    return im
def frame(t):
    i=next((k for k,s in enumerate(S) if t<s['b']-1e-6),len(S)-1); s=S[i]; im=shot(i,t); u=t-s['a']; d=s['b']-s['a']
    if i and u<.42 and s['n'] not in('reveal','PHOTO','NAMES') and s.get('x'): im=Image.blend(shot(i-1,s['a']-.02),im,sm(0,.42,u))
    lb=s['lb']
    if lb=='TITLE': im=label(im,"Three Keepers. One Coat.",sm(.5,1.3,u)*(1-sm(d-.8,d-.2,u)),(W/2,H*.80),128,"mm",13)
    elif lb:
        r=lb.endswith('|R'); q=lb[:-2] if r else lb; a=sm(4.4 if r else .7,5.1 if r else 1.3,u)*(1-sm(min(d-.6,8 if r else 5.2),min(d-.1,8.6 if r else 5.8),u)); im=label(im,q,a,(W-96,H-92) if r else None,anchor="rs" if r else "ls")
    x=np.asarray(im).astype(np.float32)*vg+G[int(t*12)%8]; x*=sm(0,.35,t)*(1-sm(TOT-1,TOT-.1,t)); return np.clip(x,0,255).astype(np.uint8)
XF=('title','p_chart','build','archtor','hesp_wait','hesp_arrive','moore_land','telegram','papers','westfar','storm15','sets','agree','pegs3','sea_empty2','widows','today','PHOTO2','END','sea_empty','logfake','calendar','storm_days','three','lit','search_wide','room_myth','theories','muirhead','turf','window')
for k in range(1,len(S)): S[k]['x']=S[k]['n'] in XF
SEC=[('PHOTO','Darkness_Speaks',0),('title','Echoes_of_Time',0),('archtor','Bump_in_the_Night',0),('moore_land','Ossuary_1_-_A_Beginning',0),('papers','Crypto',0),('westfar','Oppressive_Gloom',0),('storm15','Gathering_Darkness',0),('pegs3','Private_Reflection',0)]
def st(n,after=0): return next(s['a'] for s in S if s['n']==n and s['a']>=after)
def audio(out="mix.wav"):
    sr=44100;N=int(TOT*sr);v=np.zeros(N,np.float32)
    for q in TL['voice']:
        if q['t']: _,x=wavfile.read(VF(q['t'])); x=x.astype(np.float32)/32768; a=int(q['at']*sr); x=x[max(0,-a):]; a=max(0,a); x=x[:N-a]; v[a:a+len(x)]+=x
    r=np.random.default_rng(3); w=r.normal(0,1,N).astype(np.float32); bp=lambda a,b,x:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x).astype(np.float32); T=np.arange(N)/sr
    lo=bp(120,620,w);hi=bp(700,1500,w);sea=bp(200,2400,w);g=.55+.45*np.sin(T*.9)*np.sin(T*.37+1);sg=(.5+.5*np.sin(T*1.15))**2
    STM=['sea_empty','title','archtor','nolight','hesp_wait','storm15','fined','go_down','run','sets','wave','backwash','window']
    WIND={n:1.3 for n in STM}; WIND.update(dict(PHOTO=.3,reveal=.5,build=.5,haul=.5,landings=.6,lit=.5,rota=.4,three=.4,ducat=.3,marshall=.3,macarthur=.3,hesp_arrive=.5,noflag=.6,rocket=.5,rock_silent=.8,moore_land=.6,climb=.7,gate=.6,search=.7,search_wide=.8,westfar=.7,muirhead=.6,westland=.5,box_smash=.6,rails=.6,stone=.6,turf=.9,agree=.8,sea_empty2=.7,today=.6,peg_one=.3,peg_close=.3,final=.4,mac_stays=.3,pegs3=.2,storm_days=.3))
    SEA=dict(PHOTO=.4,reveal=.5,sea_empty=1.5,title=1.2,build=.4,haul=.9,landings=.6,lit=.6,rota=.8,archtor=1.4,nolight=1.2,hesp_wait=1.5,hesp_arrive=.9,noflag=.6,rocket=.8,rock_silent=.9,moore_land=1.2,climb=.6,westfar=.8,muirhead=1,westland=1,box_smash=.9,rails=.8,stone=.8,turf=.6,storm15=1.4,go_down=1.2,sets=1.8,wave=1.6,backwash=1.6,agree=1.1,sea_empty2=1.3,today=.8,window=.6)
    ew=np.zeros(N,np.float32);es=np.zeros(N,np.float32)
    for s in S: a,b=int(s['a']*sr),int(s['b']*sr); ew[a:b]=WIND.get(s['n'],0); es[a:b]=SEA.get(s['n'],0)
    k=int(.35*sr); cs=lambda e:(lambda c:(np.concatenate([c[k:],np.full(k,c[-1])])-c)/k)(np.cumsum(np.concatenate([[0],e]))[:-1]); ew,es=cs(ew),cs(es)
    m=((lo*g*.085+hi*g**3*.028)*ew+sea*sg*.05*es).astype(np.float32)
    def put(x,t,q):
        a=int(t*sr)
        if a<0 or a>=N: return
        n=min(len(x),N-a); m[a:a+n]+=(x[:n]*q).astype(np.float32)
    def sfx(n,c={}):
        if n not in c: subprocess.run(f"ffmpeg -loglevel error -y -i /home/claude/videos-sylence/assets/sfx/{n}.wav -ac 1 -ar {sr} /tmp/x_{n}.wav",shell=True); _,x=wavfile.read(f"/tmp/x_{n}.wav"); c[n]=x.astype(np.float32)/32768
        return c[n]
    def crunch(): n=int(.17*sr); return bp(500,3800,r.normal(0,1,n)*np.exp(-np.arange(n)/sr*22)*(r.random(n)>.55))
    def paper(): n=int(.3*sr); return bp(1500,7000,r.normal(0,1,n)*np.hanning(n)*(.4+.6*r.random(n)))
    def boom(q=1): n=int(3*sr); return np.sin(2*np.pi*np.cumsum(np.linspace(62*q,34*q,n))/sr)*np.exp(-np.arange(n)/sr*1.5)
    def creak(l=.9,f0=180): n=int(l*sr); return np.sin(2*np.pi*np.cumsum(f0+60*np.sin(np.linspace(0,30,n)))/sr)*r.normal(0,1,n)*np.hanning(n)
    def tick(f0=1900): n=int(.05*sr); return np.sin(2*np.pi*f0*np.arange(n)/sr)*np.exp(-np.arange(n)/sr*110)
    def splash(): n=int(1.6*sr); return bp(250,3500,r.normal(0,1,n))*np.exp(-np.arange(n)/sr*2.6)*np.minimum(1,np.arange(n)/800)
    def drop(): n=int(.12*sr); return np.sin(2*np.pi*r.uniform(500,1100)*np.arange(n)/sr)*np.exp(-np.arange(n)/sr*40)
    def horn(l=1.6): n=int(l*sr); T_=np.arange(n)/sr; return (np.sin(2*np.pi*110*T_)+.5*np.sin(2*np.pi*165*T_)+.3*np.sin(2*np.pi*220*T_))*np.minimum(1,T_/.15)*np.minimum(1,(l-T_)/.3)
    def whoosh(l=1.4): n=int(l*sr); return bp(400,3000,r.normal(0,1,n))*np.sin(np.linspace(0,np.pi,n))**2
    for i,s in enumerate(S):
        n,a,b=s['n'],s['a'],s['b'];d=b-a
        if n.startswith(('p_','telegram','log','poem','papers','report','slate','widows','calendar','storm_days')) and not n.startswith(('telegram2','telegram3','log1','log2')): put(paper(),a+.12,.5)
        if n in('logfake','cross'):
            for q in range(6): put(paper()*.6,a+d*(.35+q*.1),.35)
        if n=='theories':
            for q in range(4): put(paper(),a+q*d*.2+.1,.55)
        if n=='storm_days':
            for q in range(5): put(paper(),a+q*d/5.2+.05,.45)
        if n in('climb','gate','search','fined','go_down','run','moore_land'):
            t0=a+.3; st_=.36 if n=='run' else .5
            while t0<b-.1: put(crunch(),t0,.16); t0+=st_
        if n in('room_clock','room_cold','beds','pegs','pegs2','pegs3','mac_stays','final','calendar'):
            for q in range(int(d)): put(tick(1500 if q%2 else 1900),a+q+.2,.07)
        if n in('peg_one','peg_close','run'): put(creak(.9,140),a+.3,.12)
        if n=='rocket': put(horn(1.8),a+d*.15,.22); put(whoosh(1.2),a+d*.45,.3); put(boom(2.2)[:int(.6*sr)],a+d*.9,.35)
        if n=='hesp_arrive': put(horn(1.4),a+d*.6,.12)
        if n=='archtor': put(horn(2),a+d*.3,.1)
        if n=='lit': put(boom(1.6)[:int(1.2*sr)],a+d*.38,.18)
        if n in('reveal','title','muirhead'): put(boom(),a+.3,.22)
        if n=='box_smash': put(crunch(),a+.3,.5); put(boom(1.3),a+.3,.2)
        if n=='stone': put(boom(.9),a+.3,.3)
        if n=='wave':
            put(boom(.8),a+d*.42,.6); put(splash(),a+d*.42,.55); put(splash(),a+d*.5,.45)
            n2=int(d*.5*sr); put(bp(150,1800,r.normal(0,1,n2))*np.linspace(0,1,n2)**2,a,.22)
        if n=='backwash': n2=int(d*sr); put(bp(300,4000,r.normal(0,1,n2))*np.linspace(1,0,n2)**1.5,a,.25)
        if n=='sets':
            for q in range(int(d/1.6)): put(splash(),a+.4+q*1.6,.25)
        if n=='window': put(boom(.7),a+d*.6,.25)
        if n=='lamp': put(creak(1.2,90),a+.4,.05)
    mu=np.zeros(N,np.float32); bd=[st(n) for n,_,_ in SEC]+[TOT]
    for q,(n,nm,off) in enumerate(SEC):
        a,b=int(bd[q]*sr),min(N,int((bd[q+1]+2)*sr)); subprocess.run(f"ffmpeg -loglevel error -y -stream_loop 2 -ss {off} -i /home/claude/musica/{nm}.mp3 -t {(b-a)/sr} -ac 1 -ar {sr} /tmp/m.wav",shell=True,check=True); _,u=wavfile.read("/tmp/m.wav"); u=u.astype(np.float32)/32768; u=np.pad(u,(0,max(0,b-a-len(u))))[:b-a]; u*=.062/np.sqrt((u**2).mean()); u*=np.minimum(1,np.arange(len(u))/(1.6*sr))*np.minimum(1,(len(u)-np.arange(len(u)))/(2.2*sr)); mu[a:b]+=u
    env=cs(np.abs(v)); on=np.clip((env-.004)/.006,0,1); k2=int(.5*sr); on=np.maximum.reduce([on,np.roll(on,int(.2*sr))])
    rv=np.sqrt((v[np.abs(v)>.01]**2).mean()); act=env>.008
    bed=m*(1-.62*on)+mu*(1-.55*on); R=lambda y:np.sqrt((y**2).mean()+1e-12); vd=20*np.log10(R(v[act]))
    q=10**((vd-15-20*np.log10(R(bed[act])))/20); bed*=q; pk=vd-7; lv=np.sqrt(cs(bed**2)+1e-12); lim=10**(pk/20); bed*=np.minimum(1,(lim/np.maximum(lv,1e-9))**.7)
    x=v+bed; print('voz',round(vd,1),'fundo sob a voz',round(20*np.log10(R(bed[act])),1),'fundo sozinho',round(20*np.log10(R(bed[~act])),1)); x/=np.abs(x).max()/.95; wavfile.write(out,sr,(x*32767).astype(np.int16))
if __name__=="__main__":
    if sys.argv[1]=="audio": audio()
    elif sys.argv[1]=="prev":
        ts=[float(x) for x in sys.argv[2:]]; c=Image.new("RGB",(480*4,270*((len(ts)+3)//4)))
        for i,t in enumerate(ts): c.paste(Image.fromarray(frame(t)).resize((480,270)),(i%4*480,i//4*270))
        c.save("prev.jpg",quality=88)
    else:
        k=int(sys.argv[2]); a,b=int(TOT*F*k/2),int(TOT*F*(k+1)/2); p=subprocess.Popen(f"ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p v{k}.mp4".split(),stdin=subprocess.PIPE)
        for q in range(a,b): p.stdin.write(frame(q/F).tobytes())
        p.stdin.close(); p.wait()
