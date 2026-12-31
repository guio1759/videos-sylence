# MIXAGEM — tudo amarrado ao tempo.json (mesmos instantes das tomadas do filme.js)
import re,json,sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/w/videos-sylence/toolkit/common'); from som_terror import Terror
SR=44100; MODO=sys.argv[1] if len(sys.argv)>1 else 'filme'; J=json.load(open('/home/claude/saco/'+('tempo_m.json' if MODO=='longo' else 'tempo.json'))); DD=J.get('D',0.); G=J['segs']; TOT=J['total']; N=int(TOT*SR)+SR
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
S='/home/claude/w/videos-sylence/assets/sfx/'; S2='/home/claude/w/videos-sylence/contos/2026-12/sfx/'
# ---------- timbres próprios
r=np.random.default_rng(3)
def apito(d,f0=2850,seed=1,g=.5):
    t=tt(d); tr=np.sin(2*np.pi*(27+3*np.sin(2*np.pi*1.7*t))*t); f=f0*(1+.022*tr+.01*np.sin(2*np.pi*5*t))*(1-.05*np.exp(-t*30)); ph=2*np.pi*np.cumsum(f)/SR; x=(np.sin(ph)+.22*np.sin(2*ph)+.07*np.sin(3*ph))*(.62+.38*tr); x+=band(len(t),2200,6500,seed)*.22; en=np.minimum(1,t/.018)*np.minimum(1,(d-t)/.05); return (x*en*g).astype(np.float32)
def abafa(x,hi=1500): return sala(filt(np.tanh(x*1.4),300,hi)*3.2,.5,.25,8,1500)
def longe(x,mix=.55): return sala(filt(x,400,4200),2.2,mix,9,3800)
def frase(n,seed):  # sopros de criança: durações variadas
    q=np.random.default_rng(seed); o=[]
    for i in range(n): o+=[apito(q.uniform(.22,.62),2850*q.uniform(.985,1.02),seed+i),np.zeros(int(q.uniform(.07,.16)*SR),np.float32)]
    return np.concatenate(o)
def passo(seed,duro=1): t=tt(.18); return ((band(len(t),70,520,seed)*np.exp(-t*36)+band(len(t),1200,5200,seed+1)*np.exp(-t*70)*.3*duro)*.8).astype(np.float32)
PAS=[passo(60+i) for i in range(6)]; BOTA=[(passo(90+i,.5)*1.2+np.pad(passo(97+i,.3)*.5,(int(.05*SR),0))[:int(.18*SR)]).astype(np.float32) for i in range(6)]
def pano(d,seed): t=tt(d); return (band(len(t),700,4200,seed)*np.sin(np.pi*np.clip(t/d,0,1))**2*.5).astype(np.float32)
def raspa(d,seed,vel=1.6): # saco pesado arrastando na calçada
    t=tt(d); m=.28+.72*np.clip(np.sin(2*np.pi*vel*t+.5*np.sin(t*2.1)),0,1)**1.5; g_=band(len(t),140,900,seed)*.8+band(len(t),1200,4800,seed+1)*.30*(.4+.6*m); return (g_*m*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.2)).astype(np.float32)
def baque(seed,g=1): t=tt(.55); return ((np.sin(2*np.pi*(95*np.exp(-t*9)+48)*t)*np.exp(-t*11)+band(len(t),200,1500,seed)*np.exp(-t*45)*.7)*g).astype(np.float32)
def explode(): t=tt(3.2); return np.tanh((np.sin(2*np.pi*(70*np.exp(-t*3)+28)*t)*np.exp(-t*1.6)*1.4+band(len(t),60,2600,77)*np.exp(-t*2.4))*1.3).astype(np.float32)*.8
def vup(d,seed=88): t=tt(d); return (band(len(t),200,2600,seed)*(t/d)**2.2).astype(np.float32)
def apaga(): t=tt(.5); x=np.sign(np.sin(2*np.pi*120*t))*.25*np.exp(-t*9)*(np.sin(2*np.pi*23*t)>0); return (x+band(len(t),1500,7000,12)*np.exp(-t*60)*.8+np.sin(2*np.pi*70*t)*np.exp(-t*16)*.6).astype(np.float32)
def corda_(d,seed): t=tt(d); return (band(len(t),300,2600,seed)*(.35+.65*(np.sin(2*np.pi*9*t+3*np.sin(t*5))>0))*.5).astype(np.float32)
def geme(d,f=62,seed=4): # bocejo grave do saco abrindo
    t=tt(d); k=f*(1+.5*np.sin(np.pi*t/d))*(1+.02*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(k)/SR; x=sum(np.sin(ph*n+n)/n**.8 for n in range(1,9)); x=filt((x*(.7+.3*np.sin(2*np.pi*31*t))).astype(np.float32),50,900)+band(len(t),200,1400,seed)*.35; return (x/np.abs(x).max()*np.sin(np.pi*np.clip(t/d,0,1))**.6).astype(np.float32)
# ---------- ambientes
gr=rd(S2+'noite_grilos.wav'); ve=rd(S2+'vento.wav'); ca=rd(S2+'cachorro.wav')
G1=w('b6','parou'); G2=w('b6','parou',2)
for a,b,g in ((0,s('GRADE')+.6,.030),(s('TITULO'),s('a1'),.030),(s('a4'),s('a6'),.012),(s('a6'),s('b4'),.007),(w('b4','e'),G1+.12,.034),(s('g4'),s('v1')+1.5,.03),(s('z1'),TOT,.028)): loop(gr,a,b,g,.12 if b==G1+.12 else .5)
for a,b,g in ((0,s('a1'),.05),(G2,s('t1'),.10),(w('c2','tinha'),s('TOC'),.06),(s('h1'),s('b9'),.06),(s('h2'),s('SOMBRA')+2,.06),(w('c6','a',2),s('c8'),.06),(s('CORRE1'),s('ECO_t0'),.085),(s('d2'),s('d6'),.055),(s('FLASH'),s('h5'),.09),(s('h5'),s('ENGOLE')+4.3,.06),(s('f3'),s('g1'),.07),(s('ECO2'),TOT,.075)): loop(ve,a,b,g)
add(ca[:int(3*SR)].copy(),w('b4','e')+.1,.10); add(ca[:int(max(.4,(G2-w('b6','cachorro')+1.2))*SR)].copy(),w('b6','o',2)-1.0,.16,0,.05)
def drone(t0,t1,g,f=49): L=int((t1-t0)*SR); t=np.arange(L)/SR; g=g*.6; add(((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t+.3)+.3*np.sin(2*np.pi*f*2.02*t))*(.7+.3*np.sin(2*np.pi*.13*t))/1.8).astype(np.float32),t0,g,1.5,1.2)
for a,b,g,f in ((0,s('GRADE')+1,.05,46),(s('b6'),s('t1'),.045,46),(s('c1'),s('PUXA'),.05,44),(s('c6'),s('c8'),.035,49),(s('d1b'),s('SEGUE')+1,.05,46),(s('d3'),s('d6'),.045,44),(s('h5'),s('ENGOLE')+4.2,.055,42),(w('g2','mas'),s('g4'),.045,46),(s('ECO2'),s('FINAL')+3,.06,42)): drone(a,b,g,f)
# rua de dia: crianças ao longe não; só passarinho leve de vento
loop(ve,s('a1'),s('a3'),.02)
# ---------- apito do Téo
A=lambda x,t,g=1,**k: add(x,t,g,**k)
A(abafa(apito(.7,2800,2)),.30,1.5); A(abafa(apito(.95,2780,3)),1.35,1.7)
A(frase(1,11),w('a2','teo')+.55,.20); A(frase(3,14),s('a3')+.15,.16); A(frase(2,17),w('a3','apitava'),.10)
for k,(t,q) in enumerate(((w('a3','no')+.12,21),(w('a3','no',2)+.05,25),(w('a3','na')+.42,28))): A(apito(.55,2900,q),t,.30)
A(frase(2,31),s('APITO1')-.2,.36)
A(frase(2,35),w('b1','e')+1.15,.26); A(frase(4,38),s('NOVELA')-.05,.34); A(frase(5,44),s('APITO2')-.05,.40)
A(longe(abafa(apito(.8,2800,50))),w('c7','apito')+.55,.75); A(longe(abafa(apito(.9,2790,51))),s('APITO3')+.15,1.7); A(longe(abafa(apito(.5,2810,52))),s('APITO3')+1.15,1.5)
for t,g in ((s('CORRE1')+.1,.9),(s('CORRE1')+1.0,.9),(w('d1','passou',2)-.55,.7),(w('d1','passou',3)-.6,.75),(s('CORRE2')+.0,.95),(w('d1b','voltou')+.55,1.15),(s('VIRA1')+.4,1.1),(s('VIRA1')+1.1,1.0),(w('d1c','sem',2)-.5,.7),(s('SEGUE')+.3,.8),(e('ECO_t0')+.05,.8),(w('d2','foi'),.45),(s('ESTACAO')+.5,.55)): A(longe(abafa(apito(r.uniform(.45,.9),2800,int(t*10)))),t,g)
A(frase(3,71),s('APITO4')-.02,.36); A(frase(3,77),s('g2')+.1,.18)
# ---------- televisão (som de caixinha)
tv=rd('/home/claude/musica/Private_Reflection.mp3')[int(12*SR):int(60*SR)]; tv=filt(tv/(np.sqrt((tv**2).mean())+1e-9),350,2600)*.055
def tvv(a,b,g): add(tv[:int((b-a)*SR)].copy(),a,g,.1,.06)
tvv(s('a6')-.1,s('b4'),.55); tvv(s('b4'),s('GRITO'),.25)
# ---------- passos, corda, pano
def passos(a,b,vel,h,g,corre=0,T=None,B_=PAS):
    pc=2*(.17+.13*corre)/(.60-.22*corre)*h; T=a if T is None else T; k=int(np.ceil(((a-T)*vel/pc)*2))
    while True:
        t=T+(k/2)*pc/vel; k+=1
        if t>=b: break
        if t>=a: add(B_[k%6].copy(),t,g*(.85+.15*((k*7)%3)))
def velho_(a,b,vel,g,ra): passos(a,b,vel,1.84,g,0,a,BOTA); add(raspa(b-a,int(a*7)%900,vel*1.5),a,ra)
velho_(0,s('o2')-.2,.5,.22,.36); velho_(s('o3')-.2,w('o3','ele',2),.75,.12,.16); velho_(s('TITULO')+.3,s('a1')-.2,.35,.16,.20)
velho_(w('c2','tinha')-.15,s('ARRASTA'),.72,.16,.26); velho_(s('ARRASTA'),s('ARRASTA')+1.75,.72,.24,.42); add(filt(raspa(1.5,31),80,900),s('ARRASTA')+1.8,.45); add(filt(baque(33),50,600),s('ARRASTA')+3.25,.6)
velho_(w('c7','abafado'),s('APITO3')+1.4,.8,.05,.08); velho_(s('VIRA1'),w('d1c','como')-.2,.62,.12,.24); velho_(s('SEGUE'),s('SEGUE')+1.5,.62,.08,.15); velho_(s('FLASH')-.2,s('h5')-.15,.5,.10,.18); velho_(s('d6b')-.1,w('d6b','era')-.2,.75,.14,.22); velho_(s('z1')+.3,TOT-.4,.28,.06,.10)
amarT=lambda a,b,f0: [add(PAS[int(k)%6].copy(),(k+.82-f0)/1.15,.20) for k in range(int(a*1.15+f0),int(b*1.15+f0)) if a<(k+.82-f0)/1.15<b]
amarT(s('a1'),s('a2')-.2,.0); passos(s('a2')-.1,s('a2')+2.3,.9,1.44,.10); passos(w('a5','toda')-.3,s('a6')-.2,1.0,1.62,.12); passos(s('b4')-.1,s('b4')+1.5,1.5,1.44,.14); passos(s('c4')-.1,s('c4')+1.35,1.9,1.44,.18)
for a,b,c in ((s('CORRE1')-.1,s('d1')-.1,1),(s('d1')-.1,s('CORRE2'),1),(s('CORRE2'),s('CORRE2')+.9,.6)): passos(a,b,3.0 if c==1 else 2,1.44,.22,c,T=DD)
passos(s('SEGUE')-.1,s('ECO_t0')-.1,.9,1.44,.08); passos(s('d2')-.1,w('d2','onde')-.2,.8,1.44,.12); passos(s('ESTACAO'),s('d3')-.2,.5,1.44,.09); passos(s('MAOS')-.1,s('MAOS')+1.2,.6,1.44,.10); passos(s('e2')-.1,s('e2')+1.0,2.7,1.44,.26,1); passos(s('f1'),s('f1')+3,.42,1.2,.08); passos(s('f2'),s('f2')+3,.32,1.1,.09); passos(w('f4','e'),s('g1')-.6,.55,1.84,.12,0,None,BOTA)
add(sala(passo(90)*1.3,.4,.3),s('c9')+1.35,.55); add(pano(.6,33),s('c9')+.35,.4)
for t,g in ((w('c5','segurou'),.35),(s('MONTINHO')+.6,.30),(s('MONTINHO')+1.1,.30),(s('PUXA'),.9),(s('d3')+4,.25),(s('MAOS')+.3,.35),(s('MAOS')+1.1,.35),(s('b15')+.1,.35),(s('m1')+.2,.10)): add(pano(.55,int(t*3)),t,g)
for k in ('uma','duas','dez'): add(pano(.4,int(w('d4',k)*5)),w('d4',k)-.18,.65); add(filt(baque(41),60,500),w('d4',k)-.05,.22)
for i in range(6): add(pano(.3,300+i),w('d4','dez')+.12*i,.45)
add(corda_(3.5,51),s('d5')+1.4,.22,.2,.3); add(corda_(1.2,52),s('CORDA'),.35,.1,.2); add(corda_(1.3,53),s('e1')+.3,.3,.1,.1); add(corda_(2.6,54),w('e1','e'),.42,.2,.1); add(corda_(.5,55),s('COBRA')+.05,.6); add(pano(.25,57),s('COBRA')+.5,.9); add(baque(58),s('COBRA')+.62,.5)
for t in (s('ARRASTAO')-.1,s('ARRASTAO')+.9,s('ARRASTAO')+1.9,s('ARRASTAO')+2.8): add(corda_(.7,int(t)),t,.45,.05,.2); add(raspa(.8,int(t)+7,2.2),t,.30)
# ---------- cena inserida: o velho bate na frente, o saco entra pela janela do quarto (filmada no fim do tempo.json, entra depois do c6)
X0=s('EXTRA')
if MODO=='longo':
    for q in (.30,.75,1.20): add(sala(baque(61,1.0),.5,.25),X0-.03+q,.85)
    add(pano(1.0,701),X0+2.30,.45); add(raspa(1.1,702,2.2),X0+2.55,.32); add(filt(baque(703),40,520),X0+3.72,.95); add(pano(.5,704),X0+3.72,.55); add(corda_(1.0,705),X0+4.2,.30,.1,.2); add(geme(1.1,60,11),X0+4.2,.30)
# janela, porta, batidas
T=Terror(TOT+1)
if MODO=='longo':
    for q in (.30,.75,1.20): T.ev('toque_madeira_2',X0-.03+q,vol=1.3)
    T.ev('madeira_geme',X0+2.3,vol=.45,corta=1.3)
T.ev('porta_range_curto',w('b4','abriu')+.55,vol=.9); T.ev('porta_bate',w('b4','abriu')+1.0,vol=.6); T.ev('porta_bate',s('c1')+.75,vol=1.0); T.ev('destranca',w('c1','trancou')+.12,vol=1.2); T.ev('toque_madeira_1',w('c1','apagou')+.40,vol=1.0)
T.ev('porta_range_longo',s('a4')-.1,vol=.35,corta=2.0); T.ev('porta_fecha',w('a5','toda')+1.35,vol=.7)
for q in (.35,.95,1.55): add(sala(baque(61,1.0),.5,.25),s('TOC')-.05+q,.95); T.ev('toque_madeira_2',s('TOC')-.05+q,vol=1.4)
for i in range(4): add(apaga(),s('POSTES')-.15+1.12*i+.74,.45); add(filt(baque(70+i),40,300),s('POSTES')-.15+1.12*i+.76,.5)
# sustos e batidas: cada som é da coisa que aparece
T.ev('batida_media_2',w('o3','dado'),vol=.6); T.ev('susto_2',s('GRADE')-.1+.95,vol=1.0); T.ev('batida_grave_1',s('TITULO')+.95)
T.ev('batida_media_4',w('b7','tinha')+.1,vol=.6); T.ev('tremor_cresce',s('POSTES')+3.9,vol=.6); T.ev('batida_grave_3',w('t1','quem')-.2,vol=.35)
for q in (w('c2','escutando')+.3,w('c3','e')+.2,w('c3','bem')-.5): T.ev('coracao_lento',q,vol=.9)
T.ev('batida_media_5',w('h1','deu'),vol=.4); T.ev('swell_stinger',s('SOMBRA')+.55,vol=.85); T.ev('madeira_geme',s('MONTINHO')-.6,vol=.5,corta=2.6)
T.ev('susto_5',s('PUXA')+.52,vol=1.0); add(geme(1.7,85,5),s('PUXA')+.45,.42)
T.ev('batida_grave_5',w('c6','vazia')-.1,vol=.5); T.ev('batida_media_6',w('c8','dado')-.1,vol=.45); T.ev('batida_aguda_3',w('d1b','tava')+.1,vol=.55)
T.ev('sino_sombrio',s('d2')+.1,vol=.5,corta=6); T.ev('madeira_geme',s('ESTACAO')+.3,vol=.35,corta=3)
for q in (s('MAOS')+.2,s('b11')+3.4,s('d5')+2.2,s('d5')+4.4): T.ev('coracao_lento',q,vol=.7)
T.ev('batida_media_3',w('d5','pulso'),vol=.55); T.ev('batida_aguda_1',s('CORDA')+1.90,vol=.95)
T.ev('batida_grave_2',w('d6','deu')-.05,vol=.6); T.ev('gongo',w('h5','carrega'),vol=.45); T.ev('batida_media_1',w('d7','entregar'),vol=.5)
T.ev('riser_suspense',s('COBRA')+.55,vol=.6); T.ev('timpano_sobe',s('e2')+2.0,vol=.6)
T.ev('sobe_e_bate_3',s('LEVANTA')+3.2,vol=.8); add(geme(2.6,55,6),s('LEVANTA')+.1,.45); add(geme(3.4,70,7),s('LEVANTA')+2.2,.62); T.ev('monstro_ataca',s('LEVANTA')+3.3,quem='o saco abrindo a boca',vol=.55,corta=2.8)
T.ev('demonio_rosna',s('ARRASTAO')+.1,quem='o saco puxando a Bia',vol=.45,corta=3.6); add(geme(2.2,48,8),w('e3','a',2)-.1,.45); T.ev('criatura_rosna_baixo',s('OLHA')-.1,quem='o saco olhando para ela',vol=.8)
for q in (w('e3','e')+.6,w('e3','e')+2.1,w('e3','e')+3.6): T.ev('coracao_lento',q,vol=.8)
T.ev('batida_grave_4',w('b14','voce')+.05,vol=.75); add(geme(4.6,75,9),w('e5','e'),.40); T.ev('troll_ruge',s('ENGOLE')+.2,quem='o saco se engolindo',vol=.45,corta=3.9); add(vup(3.6,89),s('ENGOLE')+.7,.42)
for i in range(12): add(pano(.45,500+i),s('ENGOLE')+.3*i,.35+.03*i)
Tx=s('ENGOLE')+4.35; add(explode(),Tx-.02,1.0); T.ev('fantasma_coro',Tx+.5,vol=.6)
T.ev('batida_media_2',w('g2','detalhe')-.1,vol=.45); T.ev('batida_aguda_6',w('g3','deu')-.1,vol=.35); T.ev('gongo',s('ECO_h5')+.9,vol=.45)
T.ev('swell_stinger',w('g5','corda'),vol=.7); T.ev('susto_3',s('FINAL')+2.25,vol=1.0); add(geme(1.6,80,10),s('FINAL')+1.7,.5); T.ev('batida_grave_6',s('z1')+.2,vol=.4)
for q in (s('g5')+1.4,s('g5')+3.2,s('g5')+5.0): T.ev('coracao_lento',q,vol=.7)
y=T.render(); B+=y[:N] if len(y)>=N else np.pad(y,(0,N-len(y)))
for i,t in enumerate((s('a1')-.1,s('ECO_t0')-.1,s('d6')-.15,s('FLASH')-.25,s('g1')-.1,w('d1','passou',2)-.1,s('e2')-.15)): add(rd(S+f'whoosh_{i%3+1}.wav'),t-.12,.14)
# ---------- voz: ambiente por lugar
SUF='_m' if MODO=='longo' else ''; v=rd(f'/home/claude/saco/voz{SUF}.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]; V=v.copy()
def molha(k,dur,mix,f=None):
    i,j=int((s(k)-.03)*SR),int((e(k)+.06)*SR); x=v[i:j]; x=filt(x,*f)*1.5 if f else x; y=sala(x,dur,mix); V[i:j]=0; q=min(N,i+len(y)); V[i:q]+=y[:q-i]
molha('b5',2.4,.42); molha('v1',2.6,.45)
for k in ('h1','h2'): molha(k,.9,.22)
for k in ('h3','h4','h5','h6','b11','b12','b13','b14','b15'): molha(k,1.5,.26)
molha('t2',.35,.2,(180,2600))
for k in ('b0','m1','m2','t0','b1b','b2','b3','t1','b8','b9','b10','m3'): molha(k,.35,.10)
ec=rd(f'/home/claude/saco/eco{SUF}.wav'); ec=np.pad(ec,(0,max(0,N-len(ec))))[:N]; i,j=int((s('ECO_h5')-.05)*SR),int((e('ECO_h5')+.1)*SR); h5=ec[i:j].copy(); ec[i:j]=0; ec=sala(filt(ec,180,3600),2.6,.65)[:N]; V+=ec*.95; h5=sala(filt(h5,120,6500),1.6,.30)*1.15; V[i:i+len(h5)]+=h5
# ---------- música só nas janelas
M=np.zeros(N,np.float32); usadas=[]
def mus(nome,a,b,off,g,fi=1.2,fo=1.5):
    x=rd(f'/home/claude/musica/{nome}.mp3')[int(off*SR):]; L=int((b-a)*SR); x=np.resize(x,L).copy(); x=x/(np.sqrt((x**2).mean())+1e-9)*.055*g; add(x,a,1,fi,fo,M); usadas.append(nome.replace('_',' '))
mus('Darkness_Speaks',s('o2'),s('GRADE')+.6,0,.6,2,.1); mus('Darkness_Speaks',s('TITULO'),s('a1')+.6,25,1.0,.3,1.2); mus('Wholesome',s('a1')-.2,s('a4')+.8,0,.62,.8,1.5); mus('Clean_Soul',s('a5'),s('b1')+.5,0,.55,1.5,1.5)
mus('Some_Amount_of_Evil',s('b7')-.5,s('b8')+1,0,.85,2,2); mus('Clenched_Teeth',s('c2'),s('TOC'),0,.8,2,.3); mus('Oppressive_Gloom',s('h1'),e('c5'),0,.8,1.5,.3)
mus('Wounded',s('c7'),s('c9'),0,.7,1.5,.8); mus('Nerves',s('c9'),w('d1b','parou')+.1,0,1.0,.4,.15); mus('Myst_on_the_Moor',s('d1c'),s('d3')+2,0,.75,2,2); mus('Oppressive_Gloom',s('d4'),s('CORDA')+1.7,40,.8,2,.2)
mus('Echoes_of_Time',s('d6')-.3,s('d7'),0,.8,1,1.5); mus('Return_of_Lazarus',s('d7'),s('LEVANTA')+1.5,0,.85,1.5,1.5); mus('Clenched_Teeth',s('LEVANTA')+1,s('e4')+.1,45,1.1,1.5,.2); mus('Clenched_Teeth',s('b13'),s('PAROU')+.1,85,1.1,.3,.1)
mus('Return_of_Lazarus',s('e5')+1.5,s('ENGOLE')+4.3,50,.9,1.5,.1); mus('Eternal_Hope',s('f1')-.6,s('f3')+.5,0,.85,1.5,2); mus('Lost_Frontier',s('f3'),s('g1')+.6,0,.85,1.5,1.5); mus('Wholesome',s('g1'),w('g2','mas'),30,.6,.8,.6)
mus('Darkness_Speaks',s('g3')-.5,s('g5')+1,50,.8,1.5,2); mus('Some_Amount_of_Evil',s('g5'),s('FINAL')+3.5,40,.85,2,.05); mus('Moorland',s('z1'),TOT,0,.8,1.2,2.5)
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
X=X*corta(s('GRADE')+.62,s('GRADE')+.88,.04)*corta(e('c5')+.02,s('PUXA')+.40,.06)*corta(e('e4')+.05,s('b13')-.05,.25)*corta(s('PAROU')+.1,s('e5')-.02,.12)*corta(s('FINAL')+3.55,s('z1')-.02,.03)
sf.write('/home/claude/saco/stemV'+SUF+'.wav',V,SR); sf.write('/home/claude/saco/stemB'+SUF+'.wav',B,SR)
sf.write('/home/claude/saco/mix.wav',np.tanh(X[:int(TOT*SR)]*1.0),SR)
subprocess.run('ffmpeg -nostdin -v error -y -i /home/claude/saco/mix.wav -af "highpass=f=42,equalizer=f=70:t=q:w=1:g=-3,acompressor=threshold=-18dB:ratio=1.7:attack=15:release=220" -ar 48000 /home/claude/saco/mixc.wav',shell=True,check=True)
L_=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run('ffmpeg -nostdin -i /home/claude/saco/mixc.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr)[-1]); print('LUFS antes',L_)
subprocess.run(f'ffmpeg -nostdin -v error -y -i /home/claude/saco/mixc.wav -af "volume={-14.5-L_:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=false" -ar 48000 /home/claude/saco/mixn.wav',shell=True,check=True)
json.dump(sorted(set(usadas)),open('/home/claude/saco/musicas.json','w')); print('ok',sorted(set(usadas)))
# relatório: folga da voz sobre o resto em cada fala
L=[]
for k,(a,b) in G.items():
    if k in J['words'] and not k.startswith('ECO'): i,j=int(a*SR),int(b*SR); L.append((round(rm(V[i:j])-rm(bg[i:j]),1),k))
print('voz-fundo (dB), piores:',sorted(L)[:14])

for k,(a,b) in G.items():
    if k not in J['words'] and k!='END': i,j=int(a*SR),int(b*SR); print(k,'B',round(rm(B[i:j]),0),'M',round(rm(M[i:j]),0),end=' | ')
