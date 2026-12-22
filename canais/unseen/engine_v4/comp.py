import subprocess,os,sys,math,json,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from voz import f as VF
F=24;W,H=1920,1080;TL=json.load(open(os.environ.get('TLF','tl.json')));S=TL['shots'];TOT=TL['total'];FR='fr'
ft=lambda s:ImageFont.truetype("fell.ttf",s)
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
SEP=((14,12,11),(236,228,214))
ph=ImageOps.colorize(Image.open("crash2.jpg").convert("L").resize((1920,1288),Image.LANCZOS),*SEP)
pt=Image.open("nils.jpg").convert("L"); pt=ImageOps.colorize(pt.resize((int(pt.width*1.9),int(pt.height*1.9)),Image.LANCZOS),*SEP)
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
LG='TLF' not in os.environ; V1=TL['voice'][1]['at']; PEND=S[1]['b']
def photo(t):
    z=1.10-.10*sm(0,PEND-.4,t); im=ph.copy(); a=1-sm(PEND-.7,PEND-.05,t)
    if t>V1: d=ImageDraw.Draw(im); hand(d,604,862,46,82,sm(V1+3.2,V1+3.6,t),1); hand(d,1163,980,46,88,sm(V1+4.1,V1+4.5,t),4)
    if t>V1 and a<1: im=Image.blend(ph,im,a)
    w,h=W/z,H/z; cx,cy=960-120*(z-1)*4,748; return im.transform((W,H),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC)
bw=lambda im,k:Image.blend(im,ImageOps.colorize(im.convert("L"),*SEP),k)
CR=["Photographs: Nils Strindberg, Gösta Florman, Alexis Machuron, G. V. E. Swedenborg, Holger Ellgaard, Tekniska museet, Grenna Museum","Map: Johan Elisson.  Wikimedia Commons (public domain, CC0, CC BY 2.0, CC BY-SA 3.0 and 4.0)","Music: Kevin MacLeod (incompetech.com), CC BY 4.0:  "+"  ·  ".join(["Ether Vox","Thinking Music","Constance","Prelude and Action","Healing"]),"Night Vigil  ·  Despair and Triumph  ·  Oppressive Gloom  ·  Ossuary 5 - Rest","Sources: Svalbard Museum; History.com; Damn Interesting; Historic Mysteries; On This Date in Photography; Wikipedia","Scenes are illustrative miniatures.  Narration: AI voice."]
def shot(i,t):
    s=S[i];n=s['n'];u=t-s['a'];d=s['b']-s['a']
    if n=='PHOTO': return photo(t)
    if n=='PHOTO2':
        z=1+.10*sm(0,d,u); w,h=W/z,H/z; cx,cy=960-120*(z-1),748; im=ph.transform((W,H),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC); return im
    if n=='PORTRAIT':
        b=Image.new("RGB",(W,H),(9,8,8)); z=.86*(1+.02*u); q=pt.resize((int(pt.width*z),int(pt.height*z)),Image.BICUBIC); b.paste(q,((W-q.width)//2,-40)); a=sm(0,1.1,u); return Image.blend(bw(fr(i-1,99),a),b,a)
    if n=='END':
        im=Image.new("RGB",(W,H),(10,9,9)); a=sm(.2,.9,u); im=label(im,"The cold, the stove, or the bear?",a,(W/2,H*.36),104,"mm"); im=label(im,"Tell me in the comments",sm(1.2,1.9,u),(W/2,H*.47),56,"mm"); im=label(im,"THE UNSEEN STORY",sm(3.2,4,u),(W/2,H*.60),50,"mm")
        dd=ImageDraw.Draw(im); v=int(165*sm(4,5,u))+10
        for k,l in enumerate(CR): dd.text((W/2,H*.74+k*36),l,font=ft(27),fill=(v,v-4,v-12),anchor="mm")
        return im
    im=fr(i,u)
    if n=='reveal':
        if u<2.2: im=bw(im,1-sm(.7,2.2,u))
        if u<.9: im=Image.blend(photo(t),im,sm(0,.9,u))
    return im
def frame(t):
    i=next((k for k,s in enumerate(S) if t<s['b']-1e-6),len(S)-1); s=S[i]; im=shot(i,t); u=t-s['a']; d=s['b']-s['a']
    if i and u<.42 and s['n'] not in('reveal','PHOTO','PORTRAIT') and s.get('x'): im=Image.blend(shot(i-1,s['a']-.02),im,sm(0,.42,u))
    lb=s['lb']
    if lb=='TITLE': im=label(im,"The Man Behind the Camera",sm(.5,1.3,u)*(1-sm(d-.8,d-.2,u)),(W/2,H*.80),128,"mm",13)
    elif s['n']=='PORTRAIT': im=label(im,'Nils Strindberg\n1872 – 1897',sm(1.4,2.1,u),(262,H*.5),60,'mm')
    elif lb:
        r=lb.endswith('|R'); q=lb[:-2] if r else lb; a=sm(4.4 if r else .7,5.1 if r else 1.3,u)*(1-sm(min(d-.6,8 if r else 5.2),min(d-.1,8.6 if r else 5.8),u)); im=label(im,q,a,(W-96,H-92) if r else None,anchor="rs" if r else "ls")
    x=np.asarray(im).astype(np.float32)*vg+G[int(t*12)%8]; x*=sm(0,.35,t)*(1-sm(TOT-1,TOT-.1,t)); return np.clip(x,0,255).astype(np.uint8)
for k in range(1,len(S)):
    S[k]['x']= S[k]['n'] in('title','ship','empty','wait','gone','bratvaag','p_crash2','hut','land','p_funeral','oldanna','p_lovers','silver','PHOTO2','END','buried','cold','bear','build')
SEC=[('PHOTO','Ether_Vox',0),('title','Thinking_Music',0),('gas','Constance',0),('windturn','Prelude_and_Action',0),('p_launch','Healing',0),('bratvaag','Night_Vigil',0),('devs','Despair_and_Triumph',0),('hut','Oppressive_Gloom',0),('p_funeral','Ossuary_5_-_Rest',0)]
def st(n,after=0): return next(s['a'] for s in S if s['n']==n and s['a']>=after)
def audio(out="mix.wav"):
    sr=44100;N=int(TOT*sr);v=np.zeros(N,np.float32)
    for q in TL['voice']:
        if q['t']: _,x=wavfile.read(VF(q['t'])); x=x.astype(np.float32)/32768; a=int(q['at']*sr); x=x[max(0,-a):]; a=max(0,a); x=x[:N-a]; v[a:a+len(x)]+=x
    r=np.random.default_rng(3); w=r.normal(0,1,N).astype(np.float32); bp=lambda a,b,x:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x).astype(np.float32); T=np.arange(N)/sr
    lo=bp(120,620,w);hi=bp(700,1500,w);sea=bp(200,2400,w);g=.55+.45*np.sin(T*.9)*np.sin(T*.37+1);sg=(.5+.5*np.sin(T*1.15))**2
    WIND=dict(PHOTO=.15,reveal=1,title=1,drift=.9,drag=1,build=.6,wrongflag=1.1,windturn=1.3,ask=.5,lift=1.2,lose=1.3,high=1.5,empty=1.3,landing30=.8,prow=.8,hook=.7,camp30=.9,cairn=1.1,open=.5,bounce=1.5,lookout=1,nothing=1.4,load=.8,pull=.9,treadmill=.8,back=.8,turn=.9,write=.9,birthday=.6,hut=.8,split=.9,land=1.4,lampout=1.5,props=.8,bear=1.3,cold=1.9,buried=1.5,ship=.6,bratvaag=.6,pigeon=.7,silver=.3,grave3=.4,final=.9,gas=.4,quit=.6,newman=.6,leak=.4,dip=1)
    SEA=dict(ship=.8,bratvaag=1.1,pigeon=.7,dip=1.4,build=.6,treadmill=.7,back=.6,hut=.5,split=1.2,lift=.4,landing30=.4)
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
    for o in((3.2,4.1) if LG else ()): put(paper(),V1+o,.3)
    for i,s in enumerate(S):
        n,a,b=s['n'],s['a'],s['b'];d=b-a
        if n.startswith('p_'): put(paper(),a+.12,.55)
        if n=='deal':
            for q in range(9): put(paper(),a+q*d*.085+.1,.6)
        if n in('pull','treadmill','back','turn','land','quit','landing30'):
            t0=a+.3
            while t0<b-.1:
                for o in((0,.2,.42) if n not in('quit',) else (0,)): put(crunch(),t0+o,.17)
                t0+=.849
            if n in('pull','treadmill','back','turn'): put(creak(min(d,3),120),a+.5,.045)
        if n=='newman':
            for q in range(4): put(crunch(),a+.3+q*.85,.2)
        if n=='reveal': put(boom(),a+2.4,.34)
        if n=='final': put(sfx('obturador'),a+d*.62,.8)
        if n=='matches':
            for q in range(47): t0=.35+q*(d*.36/30) if q<30 else d*.55+(q-30)*(d*.36/30); put(tick(r.uniform(1100,1500)),a+t0+.1,.16)
        if n=='seam': put(bp(3000,9000,r.normal(0,1,int(d*sr)))*np.hanning(int(d*sr)),a,.05)
        if n=='gas': put(bp(2200,7000,r.normal(0,1,int(d*sr)))*np.hanning(int(d*sr)),a,.06)
        if n in('wrongflag','windturn','lift'):
            for q in range(int(d/.45)): put(bp(150,900,r.normal(0,1,int(.16*sr)))*np.hanning(int(.16*sr)),a+q*.45+r.random()*.15,.16)
        if n=='lift': put(creak(.8,150),a+.35,.14); put(boom(1.2),a+.5,.3)
        if n=='dip': put(splash(),a+d*.5,.34); put(boom(),a+d*.5,.3)
        if n=='lose': put(creak(.5,240),a+d*.33,.16); put(boom(1.3),a+d*.52,.3); put(creak(.4,200),a+d*.36,.1)
        if n=='bounce':
            q=math.pi/1.7; t0=a+.02
            while t0<b: put(boom(1.4),t0,.3); put(crunch(),t0,.5); put(creak(.5,210),t0+.1,.09); t0+=q
        if n=='pigeon':
            for q in range(9): put(bp(300,1500,r.normal(0,1,int(.09*sr)))*np.hanning(int(.09*sr)),a+q*.18,.22)
            put(boom(1.8),a+d*.62,.55); put(bp(200,3000,r.normal(0,1,int(.5*sr)))*np.exp(-np.arange(int(.5*sr))/sr*14),a+d*.62,.4)
        if n in('wait','gone','oldanna'):
            for q in range(int(d)): put(tick(1500 if q%2 else 1900),a+q+.2,.11)
        if n in('bath','devs'):
            for q in range(int(d*1.6)): put(drop(),a+q*.6+r.random()*.25,.055)
        if n=='open': put(creak(.9),a+d*.35,.13)
        if n in('hook','p_crash2','buried','cairn'): put(boom(),a+.2,.26)
        if n=='split': put(boom(1.1),a+d*.2,.55); [put(crunch(),a+d*.2+q*.09,.55*math.exp(-q*.12)) for q in range(16)]; put(splash(),a+d*.42,.3); put(creak(1.6,90),a+d*.24,.2)
        if n=='bear':
            for q in range(int(d/1.05)): put(boom(1.7)[:int(.4*sr)],a+.4+q*1.05,.16); put(crunch(),a+.4+q*1.05,.3)
        if n=='lampout': put(bp(300,2000,r.normal(0,1,int(.5*sr)))*np.hanning(int(.5*sr)),a+d*.6,.2)
        if n=='silver': put(boom(1.2),a+d*.75,.2)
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
