"""som do longo: voz + trilha suave por capitulo + efeitos pelo diretor_som"""
import sys,json,re,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/videos-sylence/toolkit/common')
import rend,roteiro as RT,cenas2
from diretor_som import Diretor
SR=44100
def ld(p,ss=0):
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(ss),'-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).copy()
def find(n):
    import glob,os
    k=re.sub(r'[\W_]','',n.lower())
    for f in glob.glob('/home/claude/musica/*.mp3')+glob.glob('/home/claude/videos-sylence/assets/musicas/*.mp3'):
        if re.sub(r'[\W_]','',os.path.basename(f)[:-4].lower())==k: return f
    raise SystemExit('sem musica '+n)
# som com motivo: (palavra,n,efeito,desloc)
FX={'hook':[('Last',0,'swish_1',-.1),('six',0,'tambor_impacto',-.25)],'lights':[('disappearing',0,'whoosh_grave',-.3),('seven',0,'swish_1',-.2),('two',0,'carimbo',-.3)],'profit':[('company',0,'whoosh_1',-.2),('six',0,'ding',.1),('How',0,'tambor_impacto',-.1)],'board':[('invented',0,'pop_1',-.2),('paid',0,'pop_1',-.3),('killed',0,'whoosh_grave',-.4),('strange',0,'ding',-.3)],
'loan':[('college',0,'pop_1',0),('nuclear',0,'pop_1',0),('thousand',0,'ding',0)],'seven':[('three',0,'swish_1',-.2),('seven',0,'ding',0)],'second':[('failing',0,'whoosh_grave',0),('opened',0,'porta_chute',0),('one',1,'pop_1',0)],'goal':[('thirty-two',0,'pop_1',0),('sixteen',0,'ding',0),('franchising',0,'whoosh_1',-.1)],'cut':[('eight',0,'pop_1',0),('Not',0,'carimbo',.4),('terrible',0,'whoosh_grave',0),('cents',0,'ding',0)],
'cheap':[('open',0,'porta_chute',-.4),('hundred',0,'pop_1',0),('million',0,'tambor_impacto',0)],'agents':[('agents',0,'pop_1',-.3),('match',0,'swish_1',0),("McDonald's",0,'carimbo',.3),('third',0,'swish_1',0)],'block':[('no',0,'carimbo',0),('new',0,'porta_chute',0),('take',0,'whoosh_1',0)],'mathhq':[('ten',0,'pop_1',0),('eight',0,'ding',0),('second',0,'porta_chute',0),('seven',0,'swish_1',0),('six',0,'pop_1',0),('forty',0,'ding',0),('lost',0,'tambor_impacto',.2)],'passmc':[('thirty-four',0,'ding',0),('secret',0,'whoosh_grave',0),('hospital',0,'pop_1',0)],
'frankel':[('two',0,'pop_1',0),('sag',0,'whoosh_grave',-.2)],'sign5':[('five',0,'swish_1',-.2),('buck',0,'pop_1',0),('round',0,'ding',.3)],'queue':[('door',0,'swish_1',0),('two',0,'pop_1',0),('money',0,'ding',0)],'vote':[('down',0,'carimbo',-.1),('changes',0,'ding',.2)],'jingle':[('2008',0,'whoosh_1',0),('Five',0,'pop_1',0),('foot',0,'swish_1',0)],'boom':[('falling',0,'whoosh_grave',0),('billion',0,'tambor_impacto',-.2),('top',0,'ding',.3)],'works':[('seventeen',0,'pop_1',0),('door',0,'swish_1',-.3),('crowd',0,'tambor_impacto',-.1)],
'miller':[('three',0,'pop_1',0),('footlong',0,'swish_1',-.4)],'slices':[('two',0,'carimbo',-.2),('people',0,'pop_1',0),('rent',0,'pop_1',0),('over',0,'tambor_impacto',-.1),('less',0,'ding',0),('fifty',0,'swish_1',0)],'hands':[('sell',0,'swish_1',0)],'topcut':[('Eight',0,'carimbo',-.2),('Another',0,'swish_1',0),('lost',0,'whoosh_grave',0)],'scale':[('hundred',1,'pop_1',0),('forty-eight',0,'pop_1',0),('Now',0,'whoosh_1',-.2),('fifty',2,'swish_1',0),('eighty',0,'ding',0)],
'revolt':[('faded',0,'whoosh_grave',0),('back',0,'pop_1',0),('petition',0,'digitando',-.4),('unprofitable',0,'tambor_impacto',0)],'dies':[('decide',0,'swish_1',0),('Two',0,'pop_1',0),('weeks',0,'porta_chute',-.2)],'killer':[('who',0,'whoosh_grave',-.2),('people',0,'tambor_impacto',-.5),('not',0,'swish_1',0)],
'crowd':[('split',0,'whoosh_1',0),('new',0,'porta_chute',0),('killed',0,'carimbo',.5)],'avg':[('four',0,'pop_1',0),('2019',0,'swish_1',0)],'turn':[('closed',0,'whoosh_grave',0)],'fall':[('three',0,'pop_1',0),('eight',0,'swish_1',0),('eight',1,'tambor_impacto',-.2)],'versus':[('thirty-two',0,'pop_1',0),('million',0,'ding',0),('four',1,'swish_1',0),('three',0,'tambor_impacto',-.2)],
'roark':[('buying',0,'carimbo',-.05),('nine',0,'ding',0)],'machine':[('shrank',0,'swish_1',0),('six',0,'ding',.3),('How',0,'whoosh_grave',0),('rent',0,'pop_1',0),('crew',0,'pop_1',0),('royalties',1,'swish_1',0),('rebates',0,'whoosh_1',-.3),('triple',0,'tambor_impacto',0)],'fair':[('fifteen',0,'pop_1',0),('dropped',0,'whoosh_grave',0),('seven',0,'tambor_impacto',0),('five',0,'porta_chute',.1),('fewer',0,'ding',-.2)],'ruler':[('seven',0,'ding',.1),('twelve',0,'pop_1',-.2),('over',0,'swish_1',-.3)],'menu':[('Fifteen',0,'pop_1',0),('nonprofit',0,'swish_1',-.2),('survived',0,'ding',0),('foot',0,'tambor_impacto',-.6)],
'lesson':[('Ask',1,'whoosh_1',-.2),("can't",0,'tambor_impacto',-.1)],'ask':[('price',0,'pop_1',0),('city',0,'pop_1',0)]}
def mixdown(voice,mus,fx,out,I=-14):
    voice=voice+np.random.default_rng(1).normal(0,.0006,len(voice)).astype(np.float32)
    m=voice*.95+mus+fx; m/=max(1,np.abs(m).max()/.95); sf.write(out+'.raw.wav',m,SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {out}.raw.wav -af loudnorm=I={I}:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false -ar 48000 {out}",shell=True,check=True)
def fxs(tl,D,FX):
    for i,s in enumerate(tl):
        if i and s['sc'].startswith('stop'): D.add('whoosh_grave',s['t0']-.1,prio=2)
        elif i: D.add(('whoosh_2','whoosh_1','whoosh_3','swipe_rapido')[i%4],s['t0']-.1)
        for w,n,e,o in FX.get(s['sc'],[]):
            a=s['A'](w,n,None)
            if a<90: D.add(e,s['t0']+a+o,prio=1)
if __name__=='__main__':
    tl,tot,ch=rend.load(RT.CAPS,cenas2); N=int(tot*SR); v=np.zeros(N,np.float32); mu=np.zeros(N,np.float32)
    for c,off,d,tr,mo in ch:
        a=ld(f'out/{c}/narr.wav'); i=int(off*SR); v[i:i+len(a)]+=a[:N-i]
        if tr:
            L=int((d+(9 if c=='c6' else 0)+1.6)*SR); m=ld(find(tr),mo)
            while len(m)<L: m=np.concatenate([m,m])
            m=m[:L]; m=m/(np.sqrt((m**2).mean())+1e-9); f=int(1.6*SR); m[:f]*=np.linspace(0,1,f); e=min(N,i+L); m=m[:e-i]; m[-f:]*=np.linspace(1,0,f); mu[i:e]+=m
    D=Diretor(v,tot,longo=True); mu=D.musica(mu,-21); fxs(tl,D,FX); fx=D.render(); print(D.relatorio()); print('MISS',rend.MISS); mixdown(v,mu,fx,'out/mix.wav')
    subprocess.run("ffmpeg -hide_banner -i out/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2",shell=True)
