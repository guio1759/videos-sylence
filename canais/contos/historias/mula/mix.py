# MIXAGEM — tudo amarrado ao tempo.json (mesmos instantes das tomadas do filme.js)
import json,sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/videos-sylence/toolkit/common'); from som_terror import Terror
SR=44100; J=json.load(open('/home/claude/mula/tempo.json')); G=J['segs']; TOT=J['total']; N=int(TOT*SR)+SR
s=lambda k:G[k][0]; e=lambda k:G[k][1]
def w(k,p,n=1):
    for x in J['words'][k]:
        if x[0]==p:
            n-=1
            if n==0: return x[1]
    raise SystemExit(f'palavra {p} em {k}')
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).copy()
tt=lambda d:np.arange(int(d*SR))/SR
def band(n,lo,hi,seed):
    x=np.random.default_rng(seed).normal(0,1,n); X=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); X*=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**4)); x=np.fft.irfft(X,n); return (x/(np.abs(x).max()+1e-9)).astype(np.float32)
def filt(x,lo,hi): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(f/hi)**8)*(1-1/(1+(f/max(lo,1))**6)); return np.fft.irfft(X,len(x)).astype(np.float32)
def sala(x,dur=1.8,mix=.35,seed=5,hi=4200):  # reverberação (igreja/rua)
    n=int(dur*SR); ir=np.random.default_rng(seed).normal(0,1,n)*np.exp(-np.arange(n)/SR*(6.9/dur)); ir[:int(.012*SR)]=0; ir=filt(ir.astype(np.float32),150,hi); ir/=np.sqrt((ir**2).sum()); L=len(x)+n; m=1<<(L-1).bit_length(); y=np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:L]; o=np.zeros(L,np.float32); o[:len(x)]=x; return (o*(1-mix*.4)+y.astype(np.float32)*mix).astype(np.float32)
def pitch(x,k): i=np.arange(0,len(x)-1,k); return np.interp(i,np.arange(len(x)),x).astype(np.float32)
B=np.zeros(N,np.float32)
def add(x,t,g=1.,fi=0,fo=0,bus=None):
    b=B if bus is None else bus; x=x*g
    if fi: k=min(len(x),int(fi*SR)); x[:k]*=np.linspace(0,1,k)
    if fo: k=min(len(x),int(fo*SR)); x[-k:]*=np.linspace(1,0,k)
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    f=min(N,i+len(x))
    if f>i: b[i:f]+=x[:f-i]
def loop(x,t0,t1,g,f=.6,bus=None): L=int((t1-t0)*SR); add(np.tile(x,L//len(x)+2)[:L].copy(),t0,g,f,f,bus)
S='/home/claude/videos-sylence/assets/sfx/'; S2='/home/claude/videos-sylence/contos/2026-12/sfx/'
# ---------- timbres próprios
r=np.random.default_rng(3)
def fogo(d,seed=45):
    x=band(int(d*SR),50,700,seed)*.45; q=np.random.default_rng(seed)
    for i in q.integers(0,len(x)-1300,int(24*d)): m=q.integers(120,1200); x[i:i+m]+=band(m,900,7000,int(i))*np.exp(-np.arange(m)/m*7)*q.uniform(.15,.9)
    return (x*(.8+.2*np.sin(tt(d)[:len(x)]*2*np.pi*.7))).astype(np.float32)
FOGO=fogo(9); FOGO=np.concatenate([FOGO[:-int(.5*SR)][int(.5*SR):],FOGO[-int(.5*SR):]*np.linspace(1,0,int(.5*SR))+FOGO[:int(.5*SR)]*np.linspace(0,1,int(.5*SR))]).astype(np.float32)
gl=rd('/tmp/cav/gallop_01.wav'); pk=[.07,.18,.28,.39,.68,.78,.88,.99,1.31,1.39,1.51,1.59]; CASCO=[]
for p in pk: c=gl[int((p-.035)*SR):int((p+.085)*SR)].copy(); c[-900:]*=np.linspace(1,0,900); c[:120]*=np.linspace(0,1,120); t=tt(len(c)/SR)[:len(c)]; c=c/np.abs(c).max()+.55*np.sin(2*np.pi*(95-160*t)*t)*np.exp(-t*34); CASCO.append(sala(c.astype(np.float32),.35,.22,7,3000)*.8)
def casco(t,g,i): add(CASCO[i%len(CASCO)].copy(),t-.035,g)
def sino(d=6.5,f0=196): t=tt(d); x=sum(a*np.sin(2*np.pi*f0*k*t+i)*np.exp(-t*q) for i,(k,a,q) in enumerate(((.5,.55,.45),(1,.9,.6),(1.19,.5,.9),(1.5,.45,1.1),(2,.6,1.0),(2.52,.25,1.7),(3.01,.22,2.2),(4.1,.14,3.2)))); return sala((x*np.minimum(1,t/.004)*.3+band(len(t),800,5000,9)*np.exp(-t*60)*.15).astype(np.float32),2.5,.4)
def vidro(): t=tt(.16); return (sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in ((2150,.5,28),(3480,.35,34),(5230,.2,46)))).astype(np.float32)
def passo(seed,duro=1): t=tt(.18); return ((band(len(t),70,520,seed)*np.exp(-t*36)+band(len(t),1200,5200,seed+1)*np.exp(-t*70)*.3*duro)*.8).astype(np.float32)
PAS=[passo(60+i) for i in range(6)]
def pano(d,seed): t=tt(d); return (band(len(t),700,4200,seed)*np.sin(np.pi*np.clip(t/d,0,1))**2*.5).astype(np.float32)
def explode(): t=tt(3.2); return np.tanh((np.sin(2*np.pi*(70*np.exp(-t*3)+28)*t)*np.exp(-t*1.6)*1.4+band(len(t),60,2600,77)*np.exp(-t*2.4))*1.3).astype(np.float32)*.8
def vup(d,seed=88): t=tt(d); return (band(len(t),200,2600,seed)*(t/d)**2.2).astype(np.float32)
# ---------- ambientes
gr=rd(S2+'noite_grilos.wav'); ve=rd(S2+'vento.wav'); noite=[(0,s('JUMP')+1.9),(s('RESP1'),w('b1','toda')),(w('m2','voce')-.1,w('m2','ela',2)-.1),(s('RESP2'),w('c1','o')),(s('PASSA')-.2,s('c4')+3),(s('CHORO'),s('c5')),(s('VAI'),s('e1')),(s('RESP3'),s('g1')),(s('g2'),w('g2','o')),(s('RUA'),s('FITA')),(s('i1'),s('ECO_r0')),(s('i3b'),s('j2')),(s('k1'),s('k2c')),(s('k3'),w('k3','a',3)),(s('k4'),s('FIM')),(s('w1'),TOT)]
for a,b in noite: loop(gr,a,b,.030); loop(ve,a,b,.055)
loop(ve,s('g3'),s('d5'),.10); loop(gr,w('b1','toda'),s('c2'),.010); loop(gr,s('g1'),s('g2'),.014)
def drone(t0,t1,g,f=49): L=int((t1-t0)*SR); t=np.arange(L)/SR; add(((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t+.3)+.3*np.sin(2*np.pi*f*2.02*t))*(.7+.3*np.sin(2*np.pi*.13*t))/1.8).astype(np.float32),t0,g,1.5,1.2)
for a,b,g,f in ((0,s('JUMP')+1,.05,46),(s('b1'),s('c5'),.035,49),(s('e3'),s('f1'),.05,46),(s('f2'),s('RESP3'),.045,44),(s('g1'),s('d5'),.05,46),(s('CASCOS'),s('FITA'),.055,44),(s('k1'),s('k2c'),.05,46),(s('k4'),s('FIM'),.055,44)): drone(a,b,g,f)
# ---------- fogo da mula: (t0,t1,ganho)
W2=s('i2')+1.2
for a,b,g in ((0,2.5,.20),(2.5,s('o3'),.05),(s('o3'),s('JUMP'),.13),(s('JUMP'),s('JUMP')+1.95,.34),(s('TITULO'),s('a1'),.22),(s('c2')+2,s('PASSA'),.05),(s('PASSA'),s('c3'),.16),(s('c3'),w('c4','e'),.14),(w('c4','e'),s('CHORO'),.05),(s('CHORO'),s('c5'),.11),(s('VAI'),s('VAI')+2,.12),(s('CABECA'),s('f1')-.05,.34),(w('g4','acendeu'),s('d5'),.24),(s('d5'),s('RELINCHO'),.10),(s('RELINCHO'),s('CORRE'),.17),(s('CORRE'),s('h2'),.22),(s('h2'),s('CASCOS'),.06),(s('CASCOS'),s('FITA')+.1,.13),(s('FITA')+1.7,s('i2'),.20),(s('i2'),w('i3a','davi'),.24),(w('i3a','davi'),s('ECO_r0'),.08),(s('i3b'),s('ROSA'),.08),(s('ROSA'),s('ROSA')+1.6,.18),(s('ROSA')+1.6,s('PUXA'),.07),(s('PUXA'),s('SOLTA'),.26),(s('PORTA')+.9,s('SINO')+2.6,.20),(w('k5','cabeca')-.35,s('JUMP2'),.24),(s('JUMP2'),s('JUMP2')+2.2,.40),(s('w1'),TOT,.05)): loop(FOGO,a,b,g*1.5,.25)
# ---------- cascos sincronizados com a fase da animação
OFF=[.36,.50,.0,.12]; FQ=1.98; n=0
def galope(a,b,T0,g,gf=None):
    global n
    for i,o in enumerate(OFF):
        k=np.ceil((a-T0)*FQ+o)
        while True:
            t=T0+(k-o)/FQ; k+=1
            if t>=b: break
            casco(t,g*(gf(t) if gf else 1)*(1 if i<2 else .85),n); n+=1
def zcasco(a,b,z,vc,g,gf=None):  # passo: fase = z(t)/vc
    global n
    ts=np.arange(a,b,.004); f=np.array([z(t) for t in ts])/vc
    for o in OFF:
        q=np.floor(f+o); 
        for j in np.where(np.diff(q)!=0)[0]: casco(ts[j],g*(gf(ts[j]) if gf else 1),n); n+=1
cl=lambda x:max(0.,min(1.,x))
galope(0,2.5,0,.30,lambda t:.5+.5*t/2.5); galope(2.5,s('o3')-.25,0,.05,lambda t:.4+t/10)
a0=s('o3')-.25; zcasco(a0,a0+2.6,lambda t:(6.2-1.27)*(1-(1-cl((t-a0)/2.6))**2),1.55,.34)
T0=s('PASSA')-.25; galope(s('COPO')-1,s('PASSA')-.25,0,.05,lambda t:.3+.8*cl((t-s('COPO')+1)/8)); galope(T0,s('c3')-.1,T0,.42,lambda t:np.exp(-((t-T0-1.8)/.95)**2)+.10)
p2=w('c3','parou')+.2; A=s('c3'); z1=8.6*(p2-A)*.52; zcasco(A,p2,lambda t:z1*(1-(1-cl((t-A)/(p2-A)))**2),4.3,.26); p3=w('c3','voltou'); zcasco(p3,p3+2,lambda t:(2+z1-3.6)*cl((t-p3)/2),1.5,.22)
T0=s('VAI')+.2; galope(T0,s('VAI')+2.7,T0,.36,lambda t:np.exp(-(t-T0)*1.0)+.05)
T0=s('RELINCHO')+1.75; galope(T0,s('h1')-.1,T0,.42); galope(s('h1')-.1,s('CORRE')-.1,0,.30); galope(s('CORRE')-.1,s('h2')-.1,0,.36,lambda t:.7+.3*cl((t-s('CORRE'))/5)); galope(s('h2')-.1,s('CASCOS')-.1,0,.13,lambda t:.4+.6*cl((t-s('h2'))/7))
a0=s('CASCOS'); zcasco(a0-.1,a0+3.9,lambda t:(9.5-1.27)*(1-(1-cl((t-a0)/3.9))**1.7),2.1,.42,lambda t:.45+.55*cl((t-a0)/3))
a0=s('i3a'); b0=w('i3a','davi')+4; zcasco(a0,w('i3a','davi')-.25,lambda t:(1.27+4.2)*cl((t-a0)/(b0-a0)),1.5,.30)
# ---------- passos de gente (contatos do ciclo de andar)
def passos(a,b,vel,h,g,corre=0,f0=0,T=None):
    pc=2*(.17+.13*corre)/(.60-.22*corre)*h; T=a if T is None else T; k=int(np.ceil(((a-T)*vel/pc+f0)*2)); 
    while True:
        t=T+((k/2)-f0)*pc/vel; k+=1
        if t>=b: break
        if t>=a: add(PAS[k%6].copy(),t,g*(.85+.15*((k*7)%3)))
passos(s('a1')-.1,s('a2')-.2,.85,1.36,.16); passos(w('b1','toda'),w('b1','toda')+2.1,.85,1.6,.16); passos(s('c2')-.2,s('c2')+1.8,1.35,1.36,.14); passos(s('f1'),s('NAVE'),1.0,1.36,.16); passos(s('f3')-.1,w('f3','tinha')-.2,.8,1.36,.14); passos(s('g1b')-.1,s('g1b')+1.3,1.1,1.36,.12); passos(s('g2')-.1,w('g2','o')-.2,1.2,1.6,.14); passos(s('RUA')-.1,s('g3')+2.2,.95,1.36,.10); passos(s('g3')+2.2,w('g3','na')-.2,1.05,1.6,.07); passos(w('g3','na')-.2,w('g3','na')+2.2,1.1,1.6,.12); passos(s('h1')-.1,s('h2')-.1,3.6,1.36,.20,1,T=0); passos(s('h2')-.1,w('h2','jogou')-.1,3.4,1.36,.17,1,T=0); passos(s('i2')+.15,s('i2')+1.85,3.2,1.6,.16,1); passos(s('i4')+.2,s('i4')+3.5,.95,1.36,.12)
passos(w('k4','alguem')-.2,s('JUMP2'),.62,1.8,.24,T=s('k4')); passos(s('k4'),w('k4','alguem')-.2,.62,1.8,.09,T=s('k4'))
# ---------- pontuais próprios
WH=rd('/tmp/cav/zebra_0.wav'); wh=lambda k:sala(pitch(WH,k),1.6,.35)
add(wh(.80),s('JUMP')+.05,.42); add(wh(.86),s('RELINCHO')-.05,.55); add(wh(.72),s('MONTA')+3.65,.48); add(wh(.92),s('EMPINA')+.35,.55); add(wh(.78),s('PUXA')+1.9,.35); add(wh(1.0),s('c3')+1.0,.22)
for q in np.arange(w('c1','o')+1.6,s('COPO')+3.2,.055): a=cl((q-s('c1')-2.4)/4.2); add(vidro(),q+r.uniform(-.01,.01),.13*a*r.uniform(.4,1))
add(sala(passo(90)*1.3,.4,.3),w('h2','jogou')+.55,.5); add(pano(.5,31),w('h2','jogou')+.35,.5)
add(pano(.7,32),w('b2','o')+.05,.55); add(pano(.6,33),w('g2','o')+.7,.4); add(pano(.8,34),w('i3a','davi')+.2,.35); add(pano(.9,35),s('ABRACO')+.4,.4)
add(vup(1.0),w('g4','acendeu')-.75,.35); add(vup(2.8,89),s('MONTA')+.5,.30); add(explode(),s('MONTA')+3.35,.55); add(vup(1.6,90),s('SOLTA')-1.6,.40); add(explode(),s('SOLTA'),.95); add(explode(),s('JUMP')+1.15,.40); add(explode(),w('k5','cabeca')-.2,.45)
for i,t in enumerate((s('RELINCHO')+1.63,W2)): add(explode(),t,.60)
for k in range(3): add(sino(),s('PORTA')+2.7+k*1.75,.34)
add(sino(7,174),s('k2c')-.1,.10); add(sino(6,262),s('a4')-.3,.16)
rs=[w('k2b','e'),w('k2b','sozinho')-.1,w('k2b','sozinho')+.9,w('k2b','por')-.5,w('k2b','por')+.4]
T=Terror(TOT+1)
for i,t in enumerate(rs): T.ev(['metal_tine_1','metal_tine_2'][i%2],t+.33,vol=.75,corta=.8); add(passo(120+i)*1.2,t+.30,.4)
for i in range(3): T.ev('corrente_puxa',s('FREIO')+.35+i*1.0,vol=.55,corta=1.0)
# ---------- biblioteca de terror: cada som é da coisa que aparece
T.ev('batida_grave_1',s('TITULO')+1.05); T.ev('susto_4',s('JUMP')+1.2,vol=.8)
T.ev('swell_stinger',w('o4','abriu'),vol=.7); T.ev('batida_media_2',w('a3','e')-.1,vol=.45); T.ev('metal_tine_2',w('b2','a')+.75,vol=.55); T.ev('metal_tine_1',w('b2','a',2)+.7,vol=.45); T.ev('stab_curto',w('m3','queima'),vol=.45); T.ev('rangido_tenso',s('b3')+.6,vol=.4)
T.ev('tremor_cresce',s('COPO')+3.0,vol=.75); T.ev('batida_media_4',w('c3','parou')+.1,vol=.6); T.ev('coracao_lento',s('c4')+3.2); T.ev('coracao_lento',s('c4')+5.0)
T.ev('porta_fecha',w('e3','toda')+1.55,vol=.8); T.ev('destranca',w('e3','toda')+2.1,vol=.9); T.ev('susto_1',s('CABECA')+.02,vol=.95)
T.ev('batida_grave_3',w('f2','aliviado')+.1,vol=.5); T.ev('batida_media_5',w('f3','fita'),vol=.55); T.ev('porta_range_longo',w('g1','a')+.6,vol=.55); T.ev('macaneta',s('g1b')+1.9,vol=1.0); T.ev('macaneta',s('g1b')+3.1,vol=.9); T.ev('fantasma_sopro',w('g4','lamparina')+1.05,vol=.8)
T.ev('sobe_e_bate_2',s('MONTA')+3.4,vol=.8); T.ev('batida_aguda_2',s('d5')-.05,vol=.45); T.ev('timpano_sobe',s('CORRE')+.1,vol=.7)
for i in range(6): T.ev('coracao_lento',s('CASCOS')+4.2+i*1.45,vol=.8)
T.ev('batida_media_3',w('h5','era'),vol=.7); T.ev('batida_grave_5',w('h6','quem')-.1,vol=.6); T.ev('swell_stinger',w('h7','abriu')+.1,vol=.8); T.ev('batida_media_6',w('h8','fita')-.05,vol=.8); T.ev('susto_3',w('i1','e')+.1,vol=.8)
T.ev('fera_ruge_1',s('EMPINA')+.95,quem='a mula empinando',vol=.6); T.ev('fera_2',s('i3a')+.8,quem='a mula arrastando a mãe',vol=.45); T.ev('demonio_rosna',s('PUXA')+.8,quem='a maldição saindo da mula',vol=.45,corta=3.4)
T.ev('fantasma_coro',s('SOLTA')+1.2,vol=.5); T.ev('batida_grave_2',w('k1','o',2)+.2,vol=.7); T.ev('batida_media_2',w('k2','anselmo'),vol=.6); T.ev('riser_suspense',e('p4')+.1,vol=.6); T.ev('porta_bate',s('PORTA')+.32,vol=1.6); T.ev('batida_grave_4',s('PORTA')+.34,vol=1.1); T.ev('fantasma_espirito',s('PORTA')+1.0,vol=.6)
T.ev('susto_6',s('JUMP2')+.28,vol=1.0); T.ev('gongo',s('FIM')+.1,vol=.5)
B+=T.render()[:N] if len(T.render())>=N else np.pad(T.render(),(0,N-len(T.render()))); print(T.relatorio()[:200] if T.relatorio() else '')
# choro que sai da mula (é a Rosa lá dentro): voz humana filtrada, com eco
from som_terror import load
ch=load('choro_fraco'); ch=ch if len(ch)<3*SR else ch[:3*SR]
def chora(t0,t1,g):
    t=t0; i=0
    while t<t1: x=pitch(np.array(ch),[.94,1.0,.90][i%3]); add(sala(filt(x,250,2400),1.6,.5),t,g*[1,.8,.95][i%3]); t+=len(x)/SR+.35; i+=1
chora(w('c4','coisa'),s('c5')+1.2,.34); chora(e('h3')-1.1,s('m5')-.2,.36); chora(s('i4')+.6,s('i4')+4,.16)
# whoosh nos cortes de ação
for i,t in enumerate((2.5,s('a1'),w('a3','a',3)-.15,w('m2','voce')-.1,s('PASSA')-.25,s('g2')-.15,s('CORRE')-.1,s('FITA')+.15,s('ECO_r0')-.1,s('j2')-.1,s('j3')-.1)): add(rd(S+f'whoosh_{i%3+1}.wav'),t-.12,.16)
# ---------- voz: ambiente por lugar
v=rd('/home/claude/mula/voz.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]; V=v.copy()
def molha(k,dur,mix):
    i,j=int((s(k)-.03)*SR),int((e(k)+.06)*SR); y=sala(v[i:j],dur,mix); V[i:j]=0; f=min(N,i+len(y)); V[i:f]+=y[:f-i]
molha('p1',2.4,.42)
for k in ('d4','p2','p2b'): molha(k,1.6,.22)
for k in ('m5','m6','d6','p4','d5'): molha(k,1.5,.24)
for k in ('d1','d2','d3','m1','m2','m3','m4','r0'): molha(k,.35,.10)
ec=rd('/home/claude/mula/eco.wav'); ec=np.pad(ec,(0,max(0,N-len(ec))))[:N]; ec=sala(filt(ec,180,3600),2.6,.65)[:N]; V+=ec*.95
# ---------- música só nas janelas
M=np.zeros(N,np.float32); usadas=[]
def mus(nome,a,b,off,g,fi=1.2,fo=1.5):
    x=rd(f'/home/claude/musica/{nome}.mp3')[int(off*SR):]; L=int((b-a)*SR); x=np.resize(x,L).copy(); x=x/(np.sqrt((x**2).mean())+1e-9)*.055*g; add(x,a,1,fi,fo,M); usadas.append(nome.replace('_',' '))
mus('Gathering_Darkness',s('JUMP')+1.0,s('a1')+1,0,1.1,.3,2); mus('Healing',s('a1')+.5,s('a3')+.5,0,.55); mus('Heartbreaking',s('a3')+.3,s('R0B')+.6,0,.75,1.5,1.5); mus('Penumbra',s('a5')-.5,s('d1'),0,.6,2,2); mus('Penumbra',s('m2'),s('c1')+1,30,.6,2,2); mus('Unseen_Horrors',s('COPO'),s('c4')+4.0,0,.95,2,1.5)
mus('Apprehension',s('e2'),s('CABECA')-.12,0,.85,2,.1); mus('Ossuary_1_-_A_Beginning',s('f2'),s('RESP3')+1,0,.8,2,2); mus('Long_Note_Three',s('g1'),s('MONTA')+.5,0,.8,2,1); mus('Rites',s('MONTA')+.3,s('d5'),0,.9,1.5,.8)
mus('Night_of_Chaos',s('RELINCHO')+1.4,w('h2','unha'),0,1.05,.3,1.2); mus('Heartbreaking',s('FITA')+.1,s('FITA')+1.8,14,.8,.2,.2); mus('Night_of_Chaos',s('EMPINA')-.1,w('i3a','davi')+.2,40,1.05,.3,1.6); mus('Despair_and_Triumph',s('i4'),s('SOLTA')+.1,0,.85,1.5,.2); mus('Dreams_Become_Real',s('SOLTA')+1.5,s('j2')+.5,0,.9,2,1.5)
mus('Penumbra',s('j2'),s('k1')+1,60,.75,1.5,1.5); mus('Unseen_Horrors',s('FREIO'),s('PORTA')+.3,45,.95,1.2,.1); mus('Healing',w('k3','a',3)-.5,s('MESA')+1.8,20,.7,1.5,1.5); mus('Long_Note_Four',s('k4'),s('JUMP2')+.1,0,.85,1.5,.2); mus('Gathering_Darkness',s('w1'),TOT,30,.8,1.5,2.5)
# ---------- mistura: voz na frente
env=np.sqrt(np.convolve(V**2,np.ones(4410)/4410,'same')); d=np.convolve(np.where(env>.012,.42,1.).astype(np.float32),np.ones(9000)/9000,'same'); db=np.convolve(np.where(env>.012,.62,1.).astype(np.float32),np.ones(7000)/7000,'same')
bg=M*d+B*db; rm=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); q=np.ones(N,np.float32)
for k,(a,b) in G.items():
    if k in J['words']:
        i,j=int(a*SR),int(b*SR); f=10-(rm(V[i:j])-rm(bg[i:j]))
        if f>0: q[i:j]=10**(-min(f,14)/20)
W_=int(.22*SR); q=np.convolve(np.pad(q,W_,mode='edge'),np.ones(W_)/W_,'same')[W_:-W_].astype(np.float32); bg=bg*q; X=V+bg
# silêncio antes dos sustos e no fim
def corta(t0,t1,g=.02):
    i,j=int(t0*SR),int(t1*SR); m=np.ones(N,np.float32); k=int(.05*SR); m[i:j]=g; m[i-k:i]=np.linspace(1,g,k); m[j:j+k//3]=np.linspace(g,1,k//3); return m
X=X*corta(s('CABECA')-.10,s('CABECA')-.005)*corta(e('i3b')+.0,s('d6')-.01,.10)*corta(e('k5')+.02,s('JUMP2')+.12,.25)*corta(s('FIM')+1.6,s('w1')-.1,.05)
sf.write('/home/claude/mula/stemV.wav',V,SR); sf.write('/home/claude/mula/stemB.wav',B,SR)
sf.write('/home/claude/mula/mix.wav',np.tanh(X[:int(TOT*SR)]*1.0),SR)
subprocess.run('ffmpeg -nostdin -v error -y -i /home/claude/mula/mix.wav -af "highpass=f=35,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=180,loudnorm=I=-14.5:TP=-1.5:LRA=12" -ar 48000 /home/claude/mula/mixn.wav',shell=True,check=True)
json.dump(sorted(set(usadas)),open('/home/claude/mula/musicas.json','w')); print('ok',sorted(set(usadas)))
# relatório: folga da voz sobre o resto em cada fala
L=[]
for k,(a,b) in G.items():
    if k in J['words'] and not k.startswith('ECO'): i,j=int(a*SR),int(b*SR); L.append((round(rm(V[i:j])-rm(bg[i:j]),1),k))
print('voz-fundo (dB), piores:',sorted(L)[:14])
