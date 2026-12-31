"""Lightoller film: sounds that the CC0 library does not have, synthesised with numpy/scipy (plus crowds made of our own TTS voices).
Same meaning of levels as build_lib.py: one-shots peak -6 dBFS, beds -26 dBFS rms, seamless loops, mono 48 kHz.   python3 build_lib_l.py [name ..]"""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,sosfilt,fftconvolve,lfilter,resample_poly
sys.path[:0]=['/home/claude/filme/audio']; SR=48000; O='/home/claude/filme/audio/lib/'; ONLY=sys.argv[1:]
def F(x,lo=None,hi=None,o=2):
    if lo: x=sosfiltfilt(butter(o,lo,'high',fs=SR,output='sos'),x)
    if hi: x=sosfiltfilt(butter(o,hi,'low',fs=SR,output='sos'),x)
    return x
R=np.random.default_rng
def nz(T,s): return R(s).standard_normal(int(T*SR))
def slow(T,f,s,lo=0.,hi=1.):
    """smooth random curve lo..hi with changes at about f Hz"""
    k=max(4,int(T*f)+3); p=R(s).random(k); t=np.linspace(0,k-1,int(T*SR)); i=np.minimum(t.astype(int),k-2); u=t-i; u=u*u*(3-2*u); return lo+(hi-lo)*(p[i]*(1-u)+p[i+1]*u)
def n1(x): return x/(np.abs(x).max()+1e-9)
def at(T,*p):
    y=np.zeros(int(T*SR))
    for t,x in p:
        i=int(t*SR); e=min(len(y),i+len(x)); 
        if e>i>=0: y[i:e]+=x[:e-i]
    return y
def env(T,*pts): t=np.arange(int(T*SR))/SR; return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def shot(n,x,a=.003,b=.08,pk=-6):
    x=x-x.mean(); i=min(len(x)//2,int(a*SR)); j=min(len(x)//2,int(b*SR)); x=x.copy(); x[:i]*=np.linspace(0,1,i); x[-j:]*=np.cos(np.linspace(0,np.pi/2,j))**2; sf.write(O+n+'.wav',n1(x)*10**(pk/20),SR,'PCM_24'); print(n,round(len(x)/SR,2),flush=True)
def bed(n,x,xf=1.5,rms=-26):
    f=int(xf*SR); h=x[-f:]*np.cos(np.linspace(0,np.pi/2,f)); x=x[:-f].copy(); x[:f]=x[:f]*np.sin(np.linspace(0,np.pi/2,f))+h; x=x-x.mean(); x*=10**(rms/20)/np.sqrt((x**2).mean()); sf.write(O+n+'.wav',np.tanh(x/.7)*.7,SR,'PCM_24'); print(n,'bed',round(len(x)/SR,1),flush=True)
def bubbles(T,rate,s,f0=(260,1500),lp=2600,dens=None):
    """Minnaert bubbles: short rising sine chirps, big ones low and loud"""
    r=R(s); y=np.zeros(int(T*SR)+SR); 
    for t in np.sort(r.random(int(T*rate)))*T:
        if dens is not None and r.random()>np.interp(t,*dens): continue
        f=f0[0]*(f0[1]/f0[0])**(r.random()**.8); d=.012+7/f; m=int(d*5*SR); u=np.arange(m)/SR; y[int(t*SR):int(t*SR)+m]+=(300/f)**.8*(.3+.7*r.random())*np.sin(2*np.pi*(f*u+f*.9*u*u/d/2*.25))*np.exp(-u/d)*np.minimum(1,u/.002)
    return F(y[:int(T*SR)],120,lp)
def creak(T,f0,f1,s,modes=(140,310,470,820,1240,1900),q=26):
    """stick-slip of steel plates: irregular impulses through metal modes"""
    r=R(s); n=int(T*SR); y=np.zeros(n); t=0
    while t<T:
        f=f0+(f1-f0)*t/T; y[int(t*SR)]=r.uniform(.4,1); t+=(1/f)*r.uniform(.72,1.35)
    z=0
    for k,m in enumerate(modes): m*=r.uniform(.94,1.06); w=2*np.pi*m/SR; p=np.exp(-np.pi*m/q/SR); z=z+lfilter([1-p],[1,-2*p*np.cos(w),p*p],y)*(1/(1+.55*k))
    return n1(z)*slow(T,2.2,s+1,.25,1)*np.sin(np.linspace(0,np.pi,n))**.5
def splash(T,s,size=1.):
    n=nz(T,s); t=np.arange(len(n))/SR; hi=F(n,900,8000)*np.exp(-t*4.2/size)*.6; mid=F(n,180,1500)*np.exp(-t*2.6/size); lo=F(nz(T,s+1),35,200)*np.exp(-t*3.2/size)*1.6; a=np.minimum(1,t/(.02*size)); dr=bubbles(T,38,s+2,(500,2600),5000)*np.exp(-t*1.4/size)*.25; return (n1(hi)*.7+n1(mid)+n1(lo)*.9)*a+dr
def engine(T,rpm,s,load=1.,muffle=2200):
    """four-stroke six cylinder marine diesel of 72 hp, heavy slow thump with an uneven cylinder, wood hull resonance and wet exhaust"""
    r=R(s); n=int(T*SR); y=np.zeros(n+SR); ex=np.zeros(n+SR); f=rpm/60*3/1.; cyl=np.array([1,.82,.95,.7,1.02,.86]); t=0;k=0
    u=np.arange(int(.12*SR))/SR; th=np.sin(2*np.pi*(62*u+1.2*np.exp(-u*60)))*np.exp(-u*34); kn=F(r.standard_normal(len(u)),900,3800)*np.exp(-u*190); bu=F(r.standard_normal(len(u)),90,520)*np.exp(-u*26)
    while t<T:
        i=int(t*SR); g=cyl[k%6]*r.uniform(.9,1.1); y[i:i+len(u)]+=g*(th+.10*load*n1(kn)); ex[i:i+len(u)]+=g*n1(bu)*.35; t+=1/f*r.uniform(.985,1.015); k+=1
    y=(y+ex)[:n]; b=0
    for m,q in((88,7),(132,9),(210,9)): w=2*np.pi*m/SR; p=np.exp(-np.pi*m/q/SR); b=b+lfilter([1-p],[1,-2*p*np.cos(w),p*p],y)
    return F(n1(y)+.8*n1(b),38,muffle)*slow(T,.4,s+3,.88,1.)
def plane(T,tc,v=125.,h=24.,side=14.,rpm=2500,s=0,hi=5200):
    """V12 fighter flying a straight line; tc = time when the sound of the closest point is heard. Doppler, distance and air absorption from geometry"""
    c=340.; n=int(T*SR); to=np.arange(n)/SR; te=np.linspace(-14,14,28*200); d=np.sqrt((v*te)**2+h*h+side*side); ar=te+d/c; k=np.argmin(d); src=np.interp(to-tc+ar[k],ar,te); D=np.sqrt((v*src)**2+h*h+side*side)
    r=R(s); ff=rpm/60*6; ph=2*np.pi*np.cumsum(np.gradient(src,1/SR)*(1+.004*slow(T,3,s,-1,1)))/SR; y=0
    for m,a in((.5,.5),(1,1),(1.5,.35),(2,.75),(3,.55),(4,.4),(5,.3),(6,.22),(8,.14)): y=y+a*np.sin(ff*m*ph+r.uniform(0,6.28))
    bl=rpm*.65/60*3
    for m,a in((1,1.1),(2,.8),(3,.5),(4,.35)): y=y+a*np.sin(bl*m*ph+r.uniform(0,6.28))
    y=np.tanh(y*.55); air=F(r.standard_normal(n),250,4500); g=(28/D)**1.15; near=np.clip(90/D,0,1)**1.3; bright=F(y,900,hi)*near*1.3+F(y,60,900)*np.clip(260/D,0,1)**.35
    return (bright+air*.5*near)*g
def guns(T,rate,s,far=160):
    r=R(s); y=np.zeros(int(T*SR)+4*SR); t=0
    while t<T:
        d=r.uniform(1.6,3.2); u=np.arange(int(d*SR))/SR; b=F(r.standard_normal(len(u)),24,r.uniform(.6,1.2)*far)*np.exp(-u*r.uniform(1.6,3))*np.minimum(1,u/.03); b+=.5*np.sin(2*np.pi*(38*u-6*u*u))*np.exp(-u*3.2); i=int(t*SR); y[i:i+len(u)]+=n1(b)*r.uniform(.25,1)**1.5; t+=r.exponential(1/rate)
    return y[:int(T*SR)]
def whistle(T,s,f=2850):
    t=np.arange(int(T*SR))/SR; tr=1+.035*np.sign(np.sin(2*np.pi*34*t))*.7+.012*slow(T,8,s,-1,1); e=np.minimum(1,t/.05)*np.minimum(1,(T-t)/.07)*(.72+.28*np.sin(2*np.pi*34*t+1)); p=2*np.pi*np.cumsum(f*tr*(1-.05*np.exp(-t*18)))/SR; return (np.sin(p)+.25*np.sin(2*p)+.12*F(nz(T,s),1800,6500))*e
def takes():
    from tts import say; import concurrent.futures as cf
    G='en-GB:'; V=[G+v for v in 'Algieba Alnilam Charon Enceladus Fenrir Iapetus Orus Puck Sadachbia Sadaltager Umbriel Zubenelgenubi'.split()]
    J=['There it is, lads! Look at that!','Ramsgate! We made it! We made it!','Hurrah! Hurrah!','Home! Look, it\'s home!']; Q=['Stand back there, please. Steady with that rope. Lower away together.','Mind your step, madam. This way. Quickly now, quickly.','Has anybody seen my brother? I can\'t find him anywhere.','Budge up, mate. Room for one more. Mind my foot.']
    f=lambda a:say(*a); 
    with cf.ThreadPoolExecutor(3) as ex: j=list(ex.map(f,[(J[(k+m)%4],v,1.1,9) for k,v in enumerate(V) for m in(0,1,2)])); q=list(ex.map(f,[(Q[(k+m)%4],v,1.0,9) for k,v in enumerate(V+[G+'Kore',G+'Gacrux']) for m in(0,1)]))
    return [sf.read(p)[0] for p in j],[sf.read(p)[0] for p in q]
def walla(T,src,layers,s,lo,hi,rev=True,wet=.6,tail=1.2,swell=None):
    r=R(s); y=np.zeros(int(T*SR)+12*SR)
    for k in range(layers):
        i=int(r.uniform(0,.8)*SR) if swell else int(r.uniform(-3,0)*SR+3*SR)
        while i<T*SR:
            x=src[r.integers(len(src))]; x=x[::-1] if rev and r.random()<.6 else x; x=resample_poly(x,100,int(100*r.uniform(.9,1.12))); g=r.uniform(.3,1); y[i:i+len(x)]+=(x*g)[:len(y)-i]; i+=len(x)+int(r.uniform(.1,1.6)*SR)
    y=F(y[:int((T)*SR)],lo,hi); m=int(tail*SR); h=F(R(s+5).standard_normal(m),lo,hi)*np.exp(-6*np.arange(m)/m); y=y/np.sqrt((y**2).mean()); w=fftconvolve(y,h)[:len(y)]; w/=np.sqrt((w**2).mean()); y=y*(1-wet)+w*wet
    return y*(np.interp(np.arange(len(y))/SR,*swell) if swell else 1)
JOBS={}
def job(f): JOBS[f.__name__]=f; return f
@job
def beds():
    T=32; w=nz(T,1); br=F(np.cumsum(w),22,130); br/=br.std(); hiss=F(nz(T,2),140,620); bed('deep_rumble',br*slow(T,.35,3,.55,1)+.16*hiss/hiss.std()*slow(T,.5,4,.3,1))
    bed('bubble_stream',bubbles(24,16,5,(240,1500),2400)*slow(24,.6,6,.15,1))
    x=F(nz(24,7),90,850); y=F(nz(24,8),30,120); bed('shaft_suck',x/x.std()*slow(24,3,9,.55,1)+.9*y/y.std()*slow(24,.8,10,.5,1))
    x=F(nz(24,11),700,6000,1); bed('steam_far',F(x,300,2600)*slow(24,.5,12,.5,1))
    bed('engine_idle',engine(22,255,13,.7)); bed('engine_run',engine(22,410,14,1.)); bed('engine_flat',engine(22,520,15,1.3,2800)); bed('engine_below',engine(22,300,16,.4,420))
    bed('guns_far',guns(40,.42,17,170)+.06*F(np.cumsum(nz(40,18)),22,70)/50)
    t=np.arange(int(24*SR))/SR; hum=sum(a*np.sin(2*np.pi*f*t+f) for f,a in((49.7,.9),(99.4,1),(149.2,.35),(198.9,.4),(297,.15))); fan=F(nz(24,19),120,900); bed('destroyer_hum',hum*slow(24,.4,20,.8,1)+.9*fan/fan.std())
    x=F(nz(26,21),60,420); y=F(nz(26,22),700,5200); bed('fire_boat',x/x.std()*slow(26,3.5,23,.4,1)+.28*y/y.std()*slow(26,6,24,.1,1)**2+1.2*n1(at(26,*[(q,F(nz(.03,int(q*99)),900,7000)*np.exp(-np.arange(int(.03*SR))/SR*160)) for q in np.sort(R(25).random(170))*25.5]))*2)
    x=F(nz(24,26),180,1500); y=F(nz(24,27),1500,7000); bed('wake',x/x.std()*slow(24,.9,28,.5,1)+.35*y/y.std()*slow(24,1.7,29,.2,1)+.5*n1(bubbles(24,20,30,(400,2200),5000)))
    x=F(nz(20,31),70,700); bed('air_sea',x/x.std()*slow(20,.35,32,.5,1))
@job
def room():
    x=F(np.cumsum(nz(27,201)),45,260); y=F(nz(27,202),200,1800,1); z=F(nz(27,203),1500,6500,1); bed('room_tone',x/x.std()*slow(27,.3,204,.8,1)+.5*y/y.std()+.14*z/z.std())
@job
def steel():
    shot('steel_creak1',creak(2.8,34,19,40)+.4*creak(2.8,11,7,41,(70,112,190,260)),a=.2,b=.7); shot('steel_creak2',creak(3.6,17,31,42,(95,205,330,560,900)),a=.3,b=.8)
    x=creak(6,9,15,43,(48,77,118,190,310),34); shot('steel_groan',x+.5*F(nz(6,44),28,90)*np.sin(np.linspace(0,np.pi,6*SR))/3,a=.8,b=2.)
    w=creak(1.1,46,28,45,(620,1130,1710,2600,3400),60); shot('wire_strain',w,a=.03,b=.3); shot('plank_creak',creak(1.5,30,17,46,(180,330,520,760),12),a=.1,b=.4); shot('plank_creak2',creak(2.2,16,26,47,(150,290,450,700),12),a=.2,b=.6)
@job
def water():
    shot('splash_big',splash(4.5,50,1.7),b=1.5); shot('splash_mid',splash(2.2,53,.9),b=.7); shot('slap_wet',splash(.7,56,.25),b=.3)
    T=3.; p=splash(T,58,1.); p=np.concatenate([p[:int(.35*SR)],F(p,30,380)[int(.35*SR):]]); u=bubbles(T,60,59,(200,1300),2000,([0,.3,.6,3],[0,.2,1,.25])); shot('dive_under',n1(p)+.9*n1(u),b=1.)
    T=4.6; e=env(T,(0,0),(1.7,.35),(2.15,1),(2.9,.75),(4.6,0)); rum=F(np.cumsum(nz(T,60)),24,140); rum/=rum.std(); mid=F(nz(T,61),120,1300); mid/=mid.std(); b=bubbles(T,170,62,(170,1500),2600,([0,1.6,2.1,4.6],[.05,.3,1,.35])); shot('air_blast',(rum+.7*mid*env(T,(0,0),(1.9,.1),(2.15,1),(4.6,.2)))*e*.35+n1(b)*1.1*e,a=.3,b=1.2)
    T=1.6; s=splash(T,63,.7); shot('surface_break',s+.5*n1(bubbles(T,50,64,(500,2600),6000)),b=.5)
    T=7.; e=env(T,(0,0),(1.6,1),(3.2,.8),(7,0)); x=F(np.cumsum(nz(T,65)),22,160); x/=x.std(); y=F(nz(T,66),160,1100); y/=y.std(); shot('ship_down',x*e+.5*y*e**1.5+.8*n1(bubbles(T,60,67,(140,700),1400))*env(T,(0,0),(2.5,.6),(4,1),(7,.1)),a=.6,b=3.)
    T=3.4; e=env(T,(0,0),(.9,.7),(1.4,1),(2.2,.6),(3.4,0)); y=F(nz(T,68),200,3800); shot('heel_water',y*e*slow(T,7,69,.6,1)+.4*n1(bubbles(T,60,70,(350,2000),4500))*e,a=.2,b=.9)
    T=2.2; e=env(T,(0,0),(.7,1),(2.2,0)); y=F(nz(T,71),160,1500); shot('swell_pass',y*e**1.5,a=.3,b=.8)
@job
def funnel():
    T=5.2; w=F(nz(T,80),60,500)*env(T,(0,0),(1.4,.2),(2.55,1),(2.7,.2),(5.2,0)); y=at(T,(0,.55*creak(2.4,22,55,81,(90,160,270,430,700,1100))),(.25,.3*n1(at(.8,(0,n1(F(nz(.05,82),500,5000))),(.22,n1(F(nz(.05,83),500,5000))*.8),(.41,n1(F(nz(.05,84),300,4000))*.9))))); y+=at(T,(2.55,1.25*n1(splash(2.6,85,1.9)))); shot('funnel_fall',y+.5*n1(w),a=.1,b=1.4)
@job
def planes():
    shot('plane_pass',plane(9.5,5.6,s=90),a=1.4,b=1.6); shot('plane_pass2',plane(8,4.4,v=135,h=30,side=22,rpm=2650,s=91),a=1.0,b=1.6); x=plane(7,1.2,v=95,h=160,side=260,s=92,hi=1800); shot('plane_away',F(x,60,900),a=.8,b=3.); shot('plane_far',F(plane(8,9.,v=60,h=300,side=300,s=93),70,700),a=2.5,b=1.5)
    r=R(94); b=[]; t=.02
    while t<1.05:
        u=np.arange(int(.16*SR))/SR; k=F(r.standard_normal(len(u)),300,5200)*np.exp(-u*95)+1.2*F(r.standard_normal(len(u)),60,420)*np.exp(-u*42); b.append((t,n1(k)*r.uniform(.75,1))); t+=r.uniform(.048,.058)
    m=at(2.2,*b); e=np.zeros(int(.9*SR)); e[[int(.11*SR),int(.27*SR),int(.52*SR)]]=[.3,.18,.09]; m=m+F(fftconvolve(m,e)[:len(m)],80,1100); shot('mg_burst',np.tanh(1.6*m),b=.6)
    b=[]
    for k,t in enumerate(np.linspace(.0,1.25,24)+r.uniform(-.012,.012,24)+.03):
        u=np.arange(int(.22*SR))/SR; z=n1(F(r.standard_normal(len(u)),1400,7500))*np.exp(-u*120)*.8; f=r.uniform(260,900); p=np.sin(2*np.pi*(f*u+900*u*u))*np.exp(-u*32)*np.minimum(1,u/.012)*.32; w=F(r.standard_normal(len(u)),300,2600); b.append((t,(z+p+n1(w)*np.exp(-u*22)*.45)*(.55+.45*np.sin(np.pi*(k+1)/25))))
    shot('bullets_water',at(1.9,*b),b=.4)
@job
def things():
    shot('officer_whistle',at(3.4,(0,whistle(.55,100)*.85),(.85,whistle(.6,101)),(1.75,whistle(1.25,102))),b=.1)
    def ring(T):
        n=int(T*SR); y=np.zeros(n+SR); u=np.arange(SR)/SR; k=0
        for t in np.arange(0,T,.0235):
            f=(1210,1530)[k%2]; k+=1; y[int(t*SR):int(t*SR)+SR]+=sum(a*np.sin(2*np.pi*f*m*u)*np.exp(-u*d) for m,a,d in((1,1,9),(2.71,.5,14),(5.1,.25,24)))+.3*F(R(k).standard_normal(SR),2000,8000)*np.exp(-u*400)
        return y
    shot('telephone',at(4.6,(0,ring(.4)),(.6,ring(.4)),(3.0,ring(.4)),(3.6,ring(.4)))[:int(4.5*SR)],b=.3); shot('telephone_one',at(1.9,(0,ring(.4)),(.6,ring(.4))),b=.7)
    u=np.arange(int(.09*SR))/SR; ck=lambda s,f:n1(np.sin(2*np.pi*f*u)*np.exp(-u*70)+.6*F(R(s).standard_normal(len(u)),500,4500)*np.exp(-u*120)); r=R(110); t=0; b=[]
    while t<1.25: b.append((t,ck(int(t*1e4),r.uniform(240,330))*r.uniform(.5,1))); t+=.052+.05*(t/1.25)**2
    shot('wheel_spin',at(1.6,*b)+.35*at(1.6,(0,n1(creak(1.4,60,30,111,(240,410,690),10)))),b=.2)
    x=F(nz(.75,112),1200,8000)*env(.75,(0,0),(.03,1),(.16,.35),(.3,.7),(.75,0)); shot('match',x,b=.3)
    x=[(t,.6*ck(int(t*1000),f)) for t,f in((0,900),(.05,1300),(.42,700),(.47,1150))]; shot('helmet_knock',at(.9,(0,sum(np.sin(2*np.pi*f*np.arange(int(.5*SR))/SR)*np.exp(-np.arange(int(.5*SR))/SR*d) for f,d in((830,16),(1460,20),(2350,30)))),(.31,.5*sum(np.sin(2*np.pi*f*np.arange(int(.5*SR))/SR)*np.exp(-np.arange(int(.5*SR))/SR*d) for f,d in((910,18),(1610,24),(2600,34))))),b=.2)
    b=[(t,a*n1(F(R(int(t*100)+7).standard_normal(int(.09*SR)),70,900)*np.exp(-np.arange(int(.09*SR))/SR*45))) for t,a in((0,1),(.07,.7),(.13,.9),(.2,.6),(.24,1),(.33,.5),(.41,.8),(.55,.4))]; shot('bodies_down',at(1.1,*b),b=.3)
@job
def crowds():
    J,Q=takes(); bed('voices_deck',walla(26,Q,16,120,180,1300,True,.75,1.6)); bed('voices_cabin',walla(24,Q,14,121,140,1700,True,.45,.35)); x=walla(6.5,J,34,122,220,4200,False,.35,.8,([0,.5,1.3,3.4,6.5],[0,.55,1,.8,0])); shot('men_cheer',x,a=.1,b=2.); bed('voices_quay',walla(24,Q,12,123,200,2400,True,.5,.7))
for k,f in JOBS.items():
    if not ONLY or k in ONLY: f()
