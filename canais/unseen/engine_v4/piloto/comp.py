import subprocess,os,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageChops
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
F=24;W,H=1920,1080;TOT=77.0;A0,B0,C0,D0,N0,T0=14.2,29.1,43.2,65.3,70.4,74.2
fd="/home/claude/videos-sylence/assets/fonts/";serif="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
def ft(p,s): return ImageFont.truetype(p,s)
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
ph=Image.open("crash2.jpg").convert("L").resize((1920,1288),Image.LANCZOS); ph=ImageOps.colorize(ph,(14,12,11),(236,228,214))
pt=Image.open("nils.jpg").convert("L"); pt=ImageOps.colorize(pt.resize((int(pt.width*1.9),int(pt.height*1.9)),Image.LANCZOS),(14,12,11),(232,222,206))
yy,xx=np.mgrid[0:H,0:W]; vg=(1-.24*np.clip(((xx/W-.5)**2*3.0+(yy/H-.5)**2*3.0),0,1)**1.3)[...,None].astype(np.float32)
rng=np.random.default_rng(1); G=[np.array(Image.fromarray(np.clip(128+rng.normal(0,30,(H//2,W//2)),0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR)).astype(np.float32)[...,None]-128 for _ in range(8)]
cache={}
def fr(s,t):
    k=(s,int(t*12+1e-6))
    if cache.get('k')!=k: cache['k']=k; cache['v']=Image.open(f"fr/{s}{k[1]:04d}.jpg").convert("RGB")
    return cache['v']
def hand(d,cx,cy,rx,ry,u,sd):
    n=int(60*u); p=[(cx+math.cos(-1.9+k/60*6.9)*(rx+3*math.sin(k*.35+sd))*(1+.04*k/60),cy+math.sin(-1.9+k/60*6.9)*(ry+3*math.cos(k*.3+sd))) for k in range(n+1)]
    if n>1: d.line(p,fill=(196,38,30),width=8,joint="curve")
def label(im,txt,a,xy=(100,H-150),f=None):
    if a<=0: return im
    l=Image.new("RGBA",(W,H),(0,0,0,0)); f=f or ft(serif,46); d=ImageDraw.Draw(l); d.text(xy,txt,font=f,fill=(0,0,0,int(255*a)),stroke_width=7,stroke_fill=(0,0,0,int(235*a))); l=l.filter(ImageFilter.GaussianBlur(9)); d=ImageDraw.Draw(l); d.text(xy,txt,font=f,fill=(245,238,224,int(255*a)))
    return Image.alpha_composite(im.convert("RGBA"),l).convert("RGB")
def photo(t):
    z=1.10-.10*sm(0,13.6,t); im=ph.copy()
    if t>8.4:
        d=ImageDraw.Draw(im); hand(d,604,862,46,82,sm(9.95,10.4,t),1); hand(d,1163,980,46,88,sm(11.1,11.55,t),4)
    a=1-sm(13.4,14.1,t)
    if 8.4<t and a<1: im=Image.blend(ph,im,a)
    w,h=W/z,H/z; cx,cy=960-120*(z-1)*4,748; return im.transform((W,H),Image.EXTENT,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),Image.BICUBIC)
def bw(im,k): # k=1 pb
    g=ImageOps.colorize(im.convert("L"),(14,12,11),(236,228,214)); return Image.blend(im,g,k)
def frame(t):
    if t<A0: im=label(photo(t),"White Sea of ice, July 14, 1897" if 0 else "The Arctic Ocean, July 1897",sm(1.0,1.8,t)*(1-sm(7.4,8.2,t)))
    elif t<B0:
        u=t-A0; im=fr('A',u)
        if u<2.6: im=bw(im,1-sm(.9,2.6,u))
        if u<1.0: im=Image.blend(photo(t),im,sm(0,1.0,u))
        im=label(im,"Nils Strindberg, 24",sm(19.6,20.2,t)*(1-sm(21.6,22.1,t)),(1150,H-190))
        if 25.66<t<25.8: im=Image.blend(im,Image.new("RGB",(W,H),(255,255,255)),.75)
    elif t<C0: im=fr('B',t-B0)
    elif t<D0:
        u=t-C0; im=fr('C',u); a=sm(11.6,12.2,u)*(1-sm(17.6,18.3,u))
        if a>0: y=1897+int(33*sm(12.2,17.0,u)); im=label(im,str(y),a,(W/2-150,150),ft(serif,120))
        im=label(im,"White Island, October 1897",sm(1.2,1.9,u)*(1-sm(6,6.8,u)))
    elif t<N0: im=label(fr('D',t-D0),"Stockholm, 1930",sm(.4,1,t-D0)*(1-sm(4,4.6,t-D0)))
    elif t<T0:
        u=t-N0; im=fr('A',min(16.9,15.2+u)); a=sm(1.3,2.4,u)
        if a>0:
            b=Image.new("RGB",(W,H),(9,8,8)); z=1+.03*u; q=pt.resize((int(pt.width*z*.86),int(pt.height*z*.86))); b.paste(q,((W-q.width)//2,-40)); im=Image.blend(bw(im,a),b,a)
    else:
        u=t-T0; im=Image.new("RGB",(W,H),(7,7,8)); d=ImageDraw.Draw(im); a=sm(.1,.8,u)*(1-sm(2.4,2.8,u)); c=tuple(int(v*a+7*(1-a)) for v in(240,232,216)); d.text((W/2,H/2-10),"THE UNSEEN STORY",font=ft(serif,74),fill=c,anchor="mm")
    k=int(t*12); x=np.asarray(im).astype(np.float32); x=x*vg+G[k%8]*.13
    b=min(sm(0,.35,t),1 if t<43.2-.35 or t>43.6 else abs(t-43.2)/.38); return np.clip(x*b,0,255).astype(np.uint8)
def audio():
    sr=44100;N=int(TOT*sr);v=np.zeros(N,np.float32);st=[.5,8.4,17.2,24.9,29.8,38.3,44.0,55.9,61.4,65.9]
    for i,s in enumerate(st):
        _,x=wavfile.read(f"vo/{i}.wav"); x=x.astype(np.float32)/32768; a=int(s*sr); v[a:a+len(x)]+=x[:N-a]
    r=np.random.default_rng(3); w=r.normal(0,1,N).astype(np.float32); lo=sosfilt(butter(2,[120,620],'band',fs=sr,output='sos'),w); hi=sosfilt(butter(2,[700,1500],'band',fs=sr,output='sos'),w); T=np.arange(N)/sr
    g=.55+.45*np.sin(T*.9)*np.sin(T*.37+1); e=np.interp(T,[0,13.8,15.5,29,43,44,54,60,62,65.2,65.6,70.4,70.8,73,75],[.15,.2,1,1,.8,1.5,1.7,1.7,.8,.5,.05,.05,.9,.2,0]); m=(lo*g*.09+hi*g**3*.03)*e
    def put(x,t,k):
        a=int(t*sr); n=min(len(x),N-a); m[a:a+n]+=x[:n]*k
    def crunch():
        n=int(.17*sr); x=r.normal(0,1,n)*np.exp(-np.arange(n)/sr*22)*(r.random(n)>.55); return sosfilt(butter(2,[500,3800],'band',fs=sr,output='sos'),x)
    for i in range(16):
        for d in(0,.21,.4): put(crunch(),B0+.42+i*.849+d*.9,.23 if i>0 or d else .1)
    def sfx(n):
        import subprocess as S; S.run(f"ffmpeg -loglevel error -y -i /home/claude/videos-sylence/assets/sfx/{n}.wav -ac 1 -ar {sr} /tmp/x.wav",shell=True); _,x=wavfile.read("/tmp/x.wav"); return x.astype(np.float32)/32768
    put(sfx("obturador"),25.62,.9); 
    n=int(3*sr); boom=np.sin(2*np.pi*np.cumsum(np.linspace(62,34,n))/sr)*np.exp(-np.arange(n)/sr*1.5); put(boom,18.6,.34); put(boom,55.2,.4); put(boom,70.4,.3)
    cr=np.sin(2*np.pi*np.cumsum(180+60*np.sin(np.linspace(0,30,int(.9*sr))))/sr)*r.normal(0,1,int(.9*sr))*np.hanning(int(.9*sr)); put(cr,62.75,.10)
    for i in range(9): dn=int(.12*sr); put(np.sin(2*np.pi*r.uniform(500,1100)*np.arange(dn)/sr)*np.exp(-np.arange(dn)/sr*40),65.7+i*.5+r.random()*.2,.05)
    for t in(9.95,11.1): n=int(.4*sr); x=sosfilt(butter(2,[2500,7000],'band',fs=sr,output='sos'),r.normal(0,1,n))*np.hanning(n); put(x,t,.12)
    subprocess.run(f"ffmpeg -loglevel error -y -i /home/claude/musica/Ossuary_5_-_Rest.mp3 -t {TOT} -ac 1 -ar {sr} /tmp/m.wav",shell=True,check=True); _,u=wavfile.read("/tmp/m.wav"); u=u.astype(np.float32)/32768; u=np.pad(u,(0,max(0,N-len(u))))[:N]; u*=.075/np.sqrt((u**2).mean())
    u*=np.interp(T,[0,2,55.4,56.5,61,65,70.4,75,77],[0,1,1,.35,.3,.9,1.5,1.3,0]); env=np.convolve(np.abs(v),np.ones(8820)/8820,'same'); u*=np.where(env>.01,.55,1)
    x=v+m+u; x/=np.abs(x).max()/.95; wavfile.write("mix.wav",sr,(x*32767).astype(np.int16))
if __name__=="__main__":
    import sys
    if sys.argv[1]=="audio": audio()
    elif sys.argv[1]=="prev":
        ts=[float(x) for x in sys.argv[2:]]; c=Image.new("RGB",(640*3,360*((len(ts)+2)//3)))
        for i,t in enumerate(ts): c.paste(Image.fromarray(frame(t)).resize((640,360)),(i%3*640,i//3*360))
        c.save("prev.jpg",quality=88)
    else:
        a,b=[int(TOT*F*int(sys.argv[2])/2),int(TOT*F*(int(sys.argv[2])+1)/2)]
        p=subprocess.Popen(f"ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p v{sys.argv[2]}.mp4".split(),stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(frame(k/F).tobytes())
        p.stdin.close(); p.wait()
