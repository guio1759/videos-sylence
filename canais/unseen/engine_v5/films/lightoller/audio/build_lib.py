"""Cuts the CC0 field recordings (FSD50K/Freesound, licence checked per clip) into the film's library, lib/*.wav (48 kHz float->24 bit).
Every item: high-pass, short fades, level set so that lib files share a meaning: one-shots peak -6 dBFS, loops/beds -26 dBFS rms."""
import os,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly
from math import gcd
SR=48000; C='/home/claude/work/fsd/clips/'; O='/home/claude/filme/audio/lib/'; os.makedirs(O,exist_ok=True)
D=json.load(open('/home/claude/work/fsd/cc0.json')); CRED={}
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sosfiltfilt(butter(o,lo,'high',fs=SR,output='sos'),x)
    if hi: x=sosfiltfilt(butter(o,hi,'low',fs=SR,output='sos'),x)
    return x
def clip(i,a=0,b=None,lo=60,hi=None,pitch=1.0):
    """pitch<1 lowers and slows (tape style)"""
    x,sr=sf.read(C+f'{i}.wav'); x=x if x.ndim==1 else x.mean(1); x=x[int(a*sr):int(b*sr) if b else None]; g=gcd(int(sr*pitch),SR); x=resample_poly(x,SR//g,int(sr*pitch)//g); return filt(x-x.mean(),lo,hi)
def fade(x,a=.005,b=.03):
    x=x.copy(); n=min(len(x)//2,int(a*SR)); m=min(len(x)//2,int(b*SR)); x[:n]*=np.sin(np.linspace(0,np.pi/2,n))**2; x[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2; return x
def shot(n,x,src,pk=-6,a=.004,b=.04,note=''): x=fade(x,a,b); x=x/np.abs(x).max()*10**(pk/20); sf.write(O+n+'.wav',x,SR,'PCM_24'); CRED[n]=(src,note)
def level(x,tc=1.2,amt=.6):
    e=np.sqrt(np.maximum(1e-10,sosfiltfilt(butter(1,1/tc,'low',fs=SR,output='sos'),x**2))); return x*(np.median(e)/e)**amt
def bed(n,parts,dur,src,xf=2.5,rms=-26,seed=1,lv=.6,note=''):
    """long seamless bed: pieces of several recordings, random start, equal-power crossfades, tail folded on the head"""
    r=np.random.default_rng(seed); T=int(dur*SR); F=int(xf*SR); y=np.zeros(T+F); p=0; k=0; order=list(r.permutation(len(parts)))
    parts=[level(q,amt=lv) if lv else q for q in parts]; parts=[q/np.sqrt((q**2).mean()) for q in parts]
    while p<T:
        q=parts[order[k%len(parts)]]; k+=1
        if k%len(parts)==0: r.shuffle(order)
        f=min(F,len(q)//3); L=len(q); w=np.ones(L); w[:f]=np.sin(np.linspace(0,np.pi/2,f)); w[-f:]=np.cos(np.linspace(0,np.pi/2,f)); e=min(L,len(y)-p); y[p:p+e]+=(q*w)[:e]; p+=L-f
    h=y[T:T+F]*np.cos(np.linspace(0,np.pi/2,F)); y=y[:T]; y[:F]=y[:F]*np.sin(np.linspace(0,np.pi/2,F))+h; y=y/np.sqrt((y**2).mean())*10**(rms/20); pk=np.abs(y).max()
    if pk>.7: y=np.tanh(y/.7)*.7
    sf.write(O+n+'.wav',y,SR,'PCM_24'); CRED[n]=(src,note)
def tent(x): return filt(x,70,900)*1.0+.18*filt(x,900,3500)      # through canvas
# ---- beds
W=[clip(407028,.3,10.2,70,5000),clip(407025,1,9.4,70,5000),clip(432056,0,None,55,4000),clip(182919,0,None,60,6000),clip(45642,0,None,70,6000),clip(422859,.5,9.5,60,6000),clip(180328,0,7,60,5000)]
S='407028 407025 432056 182919 45642 422859 180328'
bed('wind_out',W,70,S,seed=2); bed('wind_tent',[tent(w) for w in W],70,S,seed=5,note='same winds filtered as heard through canvas')
bed('wind_thin',[filt(clip(407011,.5,8.6),220,5000),filt(clip(407025,1,9.4),220,6000),filt(clip(407021,1.8,6.1),200,6000),filt(clip(182923,.6,4.2),200,7000),filt(clip(29530,.5,11),250,6000)],50,'407011 407025 407021 182923 29530',seed=3)
G=[clip(182904,2.8,6.2,45,9000),clip(182919,1.2,3,45,9000),clip(182923,.8,4.3,45,9000),clip(45642,0,None,45,9000),clip(407028,.3,10,45,9000),clip(29530,.6,5,45,9000),clip(422859,3,7,45,9000)]
bed('gale',G,40,'182904 182919 182923 45642 407028 29530 422859',xf=1.2,seed=7,lv=.35)
bed('wind_howl_in',[clip(256862,2,22,60,4000)],36,'256862',seed=1)
bed('sea_shingle',[clip(333923,0,None,55),clip(391974,1,22,55),clip(388408,1,19.5,55)],70,'333923 391974 388408',seed=4,lv=.45)
bed('sea_far',[filt(clip(333923),70,1400),filt(clip(388408,1,19.5),70,1200),filt(clip(77468),70,1300)],70,'333923 388408 77468',seed=6,lv=.8)
bed('water_lap',[clip(390287,0,None,90,7000),clip(364694,0,None,90,7000),clip(88169,0,5,90,7000)],40,'390287 364694 88169',seed=2,lv=.7)
bed('harbour',[clip(275617,0,None,60),clip(179903,0,4.3,80,7000)],50,'275617 179903',seed=2,lv=.7)
bed('creek_melt',[clip(395417,.2,None,200,9000),clip(215709,.2,None,200,9000)],40,'395417 215709',seed=2)
bed('stove',[clip(325179,0,None,60,9000),clip(317832,0,None,60,9000)],40,'325179 317832',xf=1.2,seed=3,lv=.6)
bed('stove_crackle',[clip(418274,0,None,250),clip(400409,0,12,250),clip(410404,.5,16,250)],50,'418274 400409 410404',xf=1,rms=-34,seed=3,lv=0)
bed('canvas',[clip(280205,.1,None,110,6000)],36,'280205',xf=1.5,seed=2,lv=.5)
bed('shore_birds',[clip(104671,0,None,900,9000),clip(55060,0,None,700,8000)],40,'104671 55060',seed=3,lv=.5)
bed('gulls',[clip(174885,3,22,700,9000)],30,'174885',seed=1,lv=.6)
# ---- one shots
for k,(a,b) in enumerate([(.2,.95),(4.0,4.6),(5.3,5.95),(2.4,3.0)]): shot(f'canvas_flap{k+1}',clip(280205,a,b,85,6000),'280205',a=.03,b=.15)
shot('halyard1',clip(179906,1.0,3.3,180),'179906',b=.2); shot('halyard2',clip(179906,3.9,5.2,180),'179906',b=.2); shot('halyard_cord',clip(181936,.5,3.4,200),'181936',b=.3)
def mixat(*p):
    n=max(int(t*SR)+len(x) for t,x in p); y=np.zeros(n)
    for t,x in p: y[int(t*SR):int(t*SR)+len(x)]+=x
    return y
nz=lambda x:x/np.abs(x).max()
# rifle: real shots; crack softened, long arctic echo comes from the reverb in the mix plus slapbacks here
a=fade(nz(clip(431825,.52,None,50,9000)),.001,.25); b=fade(nz(clip(431822,.29,None,50,7000)),.001,.4); c=fade(nz(clip(404561,.05,2.4,45,6000)),.001,.4)
def far(x,lp): return filt(x,90,lp)
s1=mixat((0,a),(0,.7*c),(0.004,.6*b),(.42,.20*far(b,1600)),(.95,.13*far(b,1100)),(1.7,.08*far(b,800)),(2.6,.045*far(b,600))); s1=np.tanh(1.6*s1)/1.6
shot('rifle_near',s1,'431825 404561 431822',a=.0005,b=.8); s2=mixat((0,.8*far(b,2600)),(0,.35*a),(.5,.22*far(b,1200)),(1.15,.13*far(b,800)),(2.0,.07*far(b,600))); shot('rifle_mid',s2,'431822 431825',a=.0005,b=.8)
shot('ping_can',clip(392070,3.4,4.3,250),'392070',b=.3); shot('splash_puddle',mixat((0,nz(clip(391948))),(.05,.5*nz(clip(212143,0,.9)))),'391948 212143',b=.2)
# bear: large animal breaths lowered
shot('bear_snuffle',filt(clip(353107,.5,2.5,45,5200,pitch=.62),110),'353107',a=.05,b=.25,note='dog sniffing the microphone, slowed to 62%')
shot('bear_snuffle2',clip(233186,.0,3.0,45,5000,pitch=.66),'233186',a=.05,b=.3); shot('bear_exhale',mixat((0,nz(clip(397236,.42,.95,40,5000,pitch=.5))),(.05,.7*nz(clip(233118,.1,.6,40,4000,pitch=.5)))),'397236 233118',a=.06,b=.4,note='horse snort + pig breath at half speed')
# cat
shot('kitten_mew',clip(110010,0,None,350,9000,pitch=1.16),'110010',b=.12); shot('cat_trill',clip(415107,0,None,250),'415107',b=.1); bed('purr',[clip(395918,.3,None,40,4000)],12,'395918',xf=1,seed=1)
# feet
def steps(i,cuts,**k): return [clip(i,a,b,**k) for a,b in cuts]
SN=steps(231852,[(.42,.8),(1.05,1.42),(1.75,2.05),(2.42,2.78),(3.12,3.52),(3.95,4.3),(4.62,4.98),(5.25,5.65)],lo=120,hi=9000)+steps(262699,[(1.05,1.4),(1.7,2.05),(2.4,2.75),(3.0,3.4)],lo=90)
for k,x in enumerate(SN): shot(f'step_snow{k+1}',x,'231852 262699',a=.02,b=.1)
GR=steps(398778,[(.4,.8),(1.1,1.5),(1.65,2.0),(2.25,2.65),(2.8,3.2),(3.4,3.8),(4.0,4.35),(4.55,4.9),(5.2,5.55),(5.8,6.15)],lo=100)
for k,x in enumerate(GR): shot(f'step_shingle{k+1}',x,'398778',a=.02,b=.1)
for k,(a,b) in enumerate([(.08,.45),(1.12,1.6),(2.2,2.65),(3.15,3.6),(4.4,4.9),(5.65,6.1)]): shot(f'step_wood{k+1}',clip(405112,a,b,60),'405112',a=.01,b=.12)
# cloth, fur, body
for k,(a,b) in enumerate([(4.1,5.0),(6.2,7.0),(7.9,8.8),(9.8,10.6)]): shot(f'fur{k+1}',clip(208689,a,b,120,5500),'208689',a=.08,b=.25,note='heavy winter coat')
shot('cloth_grab',clip(264653,.1,.6,60,6000),'264653',b=.15); shot('body_fall',mixat((0,nz(clip(346694,.42,1.1,45,4000))),(.05,.8*nz(clip(405705,0,.6,40,2500)))),'346694 405705',b=.25)
shot('knee_snow',mixat((0,.8*nz(clip(231852,3.12,3.52,100,6000,pitch=.8))),(.02,.5*nz(clip(405705,0,.5,40,1200)))),'231852 405705',a=.02,b=.2); shot('boots_drop',mixat((0,nz(clip(346692,.46,.8,60,5000))),(.16,.6*nz(clip(346695,.6,.9,60,5000)))),'346692 346695',b=.15)
# ice and cold
shot('ice_crack',clip(262635,.12,.75,150),'262635',b=.2); shot('ice_tick',clip(177214,1.0,2.0,150,7000),'177214',b=.2)
r=np.random.default_rng(4)
def boom(T=5,f0=52,seed=0):
    """lake-ice boom: dispersive chirps + slow rumble, heard kilometres away. physical modelling, only used very low"""
    r=np.random.default_rng(seed); t=np.arange(int(T*SR))/SR; x=np.zeros(len(t))
    for d,g in((0,1),(.23,.4),(.61,.25)):
        u=np.maximum(0,t-d); f=f0*(1+5.5*np.exp(-u*14)); x+=g*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*2.2)*(u>0)
    n=filt(r.standard_normal(len(t)),40,240)*np.exp(-t*1.3)*.8; return filt(x*.6+n,40,420)
shot('ice_boom1',boom(5,50,1),'synthesis',a=.03,b=1.5); shot('ice_boom2',boom(5,41,2),'synthesis',a=.05,b=1.5)
cr=clip(265754,8.8,10.2,120,2500,pitch=.5); shot('ice_groan',cr,'265754',a=.2,b=.6,note='old wood at half speed, far away = pack ice under pressure')
# trap, tools, tent
shot('trap_click',mixat((0,nz(clip(67605,0,.2,250))),(.012,.35*nz(clip(164573,.17,.6,300)))),'67605 164573',b=.1)
shot('snow_dig',mixat(*[(t,g*nz(x)) for t,g,x in((0,.8,SN[1]),(.42,1,SN[4]),(.9,.7,SN[7]))]),'231852',a=.03,b=.15); shot('snow_press',nz(clip(231852,3.1,3.55,120,5000,pitch=.75)),'231852',a=.05,b=.15)
shot('saw',clip(319640,.15,4.3,90),'319640',a=.03,b=.05); shot('saw_drop',mixat((0,.8*nz(clip(164573,.18,1.2,200))),(.09,.5*nz(clip(346695,.6,.9,80)))),'164573 346695',b=.3); shot('file_steel',clip(420107,.4,5.6,250,8000),'420107',a=.05,b=.2)
shot('hammer',mixat(*[(t,nz(clip(420054,a,a+.32,80))) for t,a in((0,.1),(.42,1.0),(.8,2.0),(1.25,2.9),(1.62,3.4))]),'420054',b=.2)
shot('rope_pull',clip(265754,5.0,5.9,200,4000),'265754',a=.05,b=.15); shot('knot_tight',mixat((0,.7*nz(clip(208689,6.2,6.8,200,5000))),(.3,.7*nz(clip(265754,2.4,2.8,250,4500)))),'208689 265754',a=.05,b=.1)
# sewing: thread through hide = short friction swell
def thread(seed,T=.42):
    r=np.random.default_rng(seed); n=int(T*SR); t=np.linspace(0,1,n); x=clip(387927,2.0+seed*.7,2.0+seed*.7+T+.02,900,7000)[:n]; g=np.sin(np.pi*t**.7)**1.5; return nz(x)*g*(.75+.25*np.sin(2*np.pi*(26+14*t)*t*T))
for k in range(4): shot(f'thread{k+1}',thread(k),'387927',a=.03,b=.06,note='pencil friction shaped as thread pulled through hide')
# paper, pencil, type
shot('pencil1',clip(387927,8.6,12.2,350,9000),'387927',a=.05,b=.1); shot('pencil2',clip(387927,3.0,5.6,350,9000),'387927',a=.05,b=.1); shot('pencil_ring',clip(426376,0,.33,150,8000),'426376'); shot('pencil_ring2',clip(409788,.8,1.9,300,8000),'409788',a=.05,b=.15)
KEY=[clip(360604,a-.03,a+.2,180) for a in (.42,.75,1.6,2.3,4.1,5.1)]
for k,x in enumerate(KEY): shot(f'type_key{k+1}',x,'360604',a=.004,b=.06)
shot('type_bell',clip(204466,.18,None,300),'204466',b=.5); shot('page_smooth',clip(382654,8.6,9.8,350,8000),'382654',a=.05,b=.2); shot('newsprint',clip(332112,.3,2.2,150,8000),'332112',a=.05,b=.2); shot('newsprint2',clip(40953,1.4,2.6,250,7000),'40953',a=.1,b=.3); shot('paper_fold',clip(40953,2.45,2.85,250,8000),'40953',a=.03,b=.1)
shot('scissors',clip(397609,0,None,300),'397609',b=.08); shot('scissors2',clip(426819,.1,None,300),'426819',b=.08); shot('book_thump',mixat((0,nz(clip(346695,.6,1.1,55,5000))),(.02,.35*nz(clip(382654,6.9,7.4,300,7000)))),'346695 382654',a=.001,b=.2); shot('bible_down',mixat((0,nz(clip(346692,.46,.75,60,2500))),(.02,.2*nz(clip(382654,6.9,7.2,300,6000)))),'346692 382654',a=.003,b=.15)
# tin, water, food
shot('cups_clink',mixat((0,.8*nz(clip(33932,0,.5,350,7000,pitch=1.35))),(.07,.55*nz(clip(164573,.18,.7,400,7000))),(.19,.5*nz(clip(33932,0,.4,350,7000,pitch=1.6)))),'33932 164573',b=.2); shot('spoon_tin',mixat((0,.8*nz(clip(406438,0,.4,300))),(.55,.55*nz(clip(406428,0,.4,300)))),'406438 406428',b=.15); shot('spoon_bowl',clip(406438,0,.5,300,7000),'406438',b=.2)
shot('bead_tin',clip(349277,.09,.42,900),'349277',b=.12); shot('water_cup',clip(413280,1.0,2.7,250,8000),'413280',a=.05,b=.2); shot('water_slosh',clip(165197,10.9,12.6,150,7000),'165197',a=.1,b=.3); shot('egg_crack',clip(250133,.95,1.4,250),'250133',b=.1); shot('drip',clip(389693,0,1.2,250,8000),'389693',b=.3)
sand=filt(np.random.default_rng(9).standard_normal(int(3.2*SR)),900,9000); g=clip(391752,1,4.2,1200,9000)[:len(sand)]; sand=nz(g)*.6+nz(sand[:len(g)]*(0.6+.4*np.abs(filt(np.random.default_rng(3).standard_normal(len(g)),None,18))/.004).clip(0,2))*.5
shot('sand_pour',sand,'391752 + noise',a=.25,b=.7)
shot('shutter',clip(409093,2.72,3.2,250),'409093',b=.12); shot('clock_tick',clip(408741,.4,.75,250),'408741',b=.12); shot('bell_ship_far',clip(353233,.08,None,300,3200),'353233',b=1.2); shot('harness_bells',clip(127552,1.3,4.6,1200,9000),'127552',a=.2,b=1.0)
# whistle: a real 1912 steamship (TSS Earnslaw)
shot('ship_whistle',clip(394221,1.6,4.4,80,7000),'394221',a=.05,b=.4,note='TSS Earnslaw, steamship of 1912'); shot('ship_whistle_long',clip(394221,10.5,13.3,80,7000),'394221',a=.05,b=.4)
# dogs, geese, people
shot('dogs_whine',mixat((0,.8*nz(clip(118967,1.8,3.6,250,6000))),(1.7,.5*nz(clip(208031,2.6,5.2,250,6000)))),'118967 208031',a=.05,b=.3); shot('sled_pass',clip(348247,1.0,10.5,90,8000),'348247',a=.4,b=2.5)
shot('geese',clip(425488,2,13,350,7000),'425488',a=.6,b=2.5)
shot('men_laugh',clip(403058,.3,4.6,150,5000),'403058',a=.15,b=.8); shot('men_chuckle',clip(242232,.3,3.5,150,4500),'242232',a=.15,b=.6); shot('child_cough',clip(395199,0,.75,200),'395199',b=.1); shot('child_cough2',clip(395199,1.0,1.55,200),'395199',b=.1)
shot('child_laugh',clip(434108,1.65,3.1,220,8000),'434108',a=.05,b=.25); shot('knight_cough',clip(407839,8.3,9.6,110,6000,pitch=.95),'407839',a=.02,b=.15)
shot('breath_fast',clip(235586,1.65,5.2,180,8000),'235586',a=.05,b=.2); shot('breath_out',clip(318089,.05,1.3,200,7000),'318089',a=.05,b=.4); shot('breath_in',clip(394732,.35,1.5,250,8000),'394732',a=.06,b=.3); shot('gasp',clip(418396,.7,1.15,220,8000),'418396',a=.03,b=.1); shot('breath_pant',clip(245596,0,4.2,200,7000),'245596',a=.05,b=.3); shot('sigh_long',clip(318086,.8,2.2,200,7000),'318086',a=.05,b=.5); shot('nose_in',clip(219176,1.6,2.7,350,8000),'219176',a=.08,b=.3)
shot('carriage',filt(clip(53488,0,14),110,2600),'53488',a=1.2,b=3)
def whistle(T=5.5):
    """a man whistling an idle phrase: sine with vibrato, breath noise tuned to the note, scoops. original melody"""
    N=[(0,.34,880),(.38,.3,988),(.72,.62,1175),(1.4,.3,988),(1.74,.3,880),(2.08,.75,784),(3.0,.3,880),(3.34,.3,988),(3.68,.3,880),(4.02,.9,659)]; n=int(T*SR); t=np.arange(n)/SR; f=np.zeros(n)+880.; g=np.zeros(n)
    for a,d,h in N:
        i=int(a*SR); j=int((a+d)*SR); u=np.linspace(0,1,j-i); f[i:]=h; f[i:j]=h*(1-.035*np.exp(-u*18)); g[i:j]=np.sin(np.pi*np.minimum(1,u*6)/2)*np.cos(np.pi/2*np.maximum(0,(u-.8)/.2))
    f=sosfiltfilt(butter(1,14,'low',fs=SR,output='sos'),f)*(1+.006*np.sin(2*np.pi*5.3*t)); g=sosfiltfilt(butter(1,25,'low',fs=SR,output='sos'),g).clip(0); ph=2*np.pi*np.cumsum(f)/SR; r=np.random.default_rng(5); jit=filt(r.standard_normal(n),None,30); jit/=np.abs(jit).max(); nn=filt(r.standard_normal(n),None,90); nn/=np.abs(nn).max()
    return g*((1+.15*jit)*np.sin(ph)+.03*np.sin(2*ph)+.35*nn*np.sin(ph+1))+.012*g*filt(r.standard_normal(n),700,5000)
shot('whistle_man',whistle(),'synthesis',a=.02,b=.2)
json.dump(CRED,open(O+'credits.json','w'),indent=1)
with open(O+'CREDITS.md','w') as f:
    f.write("# Library sources\nAll recordings: Creative Commons 0 (public domain), Freesound clips distributed in FSD50K; licence field checked per clip in the dataset metadata.\n\n| lib file | Freesound id, title, uploader | note |\n|---|---|---|\n")
    for n,(s,t) in CRED.items(): f.write(f"| {n} | "+'; '.join(f'{i} "{D[i]["title"]}" ({D[i]["user"]}) CC0' if i in D else i for i in s.replace(' + noise','').split())+f" | {t} |\n")
print(len(CRED),'items')
