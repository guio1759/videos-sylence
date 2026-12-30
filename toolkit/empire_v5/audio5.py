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
FX={'hook':[('This',0,'whoosh_1',0),('This',0,'tambor_impacto',.35)],'gap':[('who',0,'whoosh_boom',-.2)],'lineup':[('Inflation',0,'camera_click',.2),('aluminum',0,'camera_click',.2),('company',0,'camera_click',.2),('company',1,'camera_click',.2)],
'wall':[('seventy',0,'ding',.8)],'line1':[('one',0,'whoosh_grave',-.1),('line',0,'ding',.1)],
'balloon':[('five',0,'pop_1',-.1)],'race':[('sixty-six',0,'riser',-.6),('sixty-six',0,'ding',.5)],'split':[('dollar',0,'swish_1',-.1),('That',0,'tambor_impacto',.2)],'year':[('hundred',0,'ding',-.2)],'chart':[('early',0,'pop_1',0),('January',0,'tambor_impacto',.4)],'brand':[('Five',0,'pop_1',0),('Nine',0,'ding',0)],
'stamp1':[('half',0,'carimbo',0)],'stamp2':[('accomplice',0,'carimbo',0)],'stamp3':[('some',0,'carimbo',0),('But',0,'whoosh_grave',0)],
'canpress':[('Aluminum',0,'porta_chute',0),('tariffs',0,'pop_1',0),('forty-three',0,'ding',.6)],'dissect':[('much',0,'swish_1',0)],'books':[('opened',0,'swish_1',0),('not',0,'tambor_impacto',0)],'map':[('Fourteen',0,'pop_1',0),('Two',0,'ding',0)],'doc':[('Input',0,'digitando',.3),('twenty',0,'swish_1',0)],
'dollar12':[('twelve',0,'swish_1',0),('nickel',0,'ding',0)],'scale':[('hundred',0,'pop_1',0),('two',0,'tambor_impacto',.2),('eighty',0,'carimbo',-.2)],'truckrun':[('seventeen',0,'pop_1',0)],'dollarflow':[('Sixty',0,'pop_1',0),('Twenty-seven',0,'swish_1',0),('thirteen',0,'ding',.3)],
'then4':[('less',0,'swish_1',0),('three',0,'carimbo',-.3),('fifty',0,'pop_1',0)],'concentrate':[('water',0,'lorota_bolha',0),('sweetener',0,'pop_1',0),('bubbles',0,'lorota_bolha',0)],'vsprofit':[('thirteen',0,'pop_1',0),('twenty-nine',0,'ding',.3),('billion',0,'swish_1',0)],
'stairs':[('twelve',0,'pop_1',0),('eight',0,'swish_1',0),('ten',0,'pop_1',0),('five',0,'swish_1',0),('forty',0,'tambor_impacto',-.2)],'flatline':[('zero',0,'coracao_batida',0),('Same',0,'whoosh_grave',0),('forty',0,'ding',.6)],'mic':[('right',0,'tambor_impacto',0)],'mic2':[('But',0,'riser',0)],
'nickel':[('1959',0,'ding',.1),('wars',0,'pop_1',-.4),('Depression',0,'pop_1',-.3),('rival',0,'pop_1',-.3)],'lawyers':[('dollar',0,'swish_1',-.3),('never',0,'carimbo',0),('economist',0,'pop_1',0)],'forever':[('Forever',0,'carimbo',0)],'nogain':[('dime',0,'pop_1',0),('nothing',0,'tambor_impacto',-.2),('sell',0,'swish_1',0)],
'adphoto':[('Signs',0,'pop_1',0),('trays',0,'swish_1',0),('whole',0,'pop_1',.1)],'vending':[('rewritten',0,'carimbo',.2),('vending',0,'whoosh_1',-.2),('nickel',1,'ding',-.1)],'ike':[('coin',0,'ding',-.1),('Treasury',0,'carimbo',.2)],'blank':[('empty',0,'swish_1',0),('nothing',0,'carimbo',0)],
'newdeal':[('frozen',0,'glitch_1',.4),('charges',0,'pop_1',0),('sells',0,'swish_1',0),('size',0,'pop_1',0)],'lever':[('nothing',0,'carimbo',0),('new',0,'whoosh_1',-.2),('share',0,'ding',0),('hidden',0,'swish_1',0)],'minican':[('twelve',0,'pop_1',0),('ten',0,'swish_1',0),('seventy-five',0,'tambor_impacto',-.2)],
'buyfive':[('buy',0,'pop_1',.1),('three',0,'swish_1',.2),('still',0,'ding',0)],'pepsi':[('five',0,'pop_1',0),('three',0,'swish_1',0),('day',0,'tambor_impacto',.3)],'verdict':[('half',0,'carimbo',0),('store',0,'whoosh_grave',-.6)],'lesson':[('who',0,'tambor_impacto',0),('Today',0,'ding',.3)],'ask':[('price',0,'pop_1',0)]}
def mixdown(voice,mus,fx,out,I=-14):
    m=voice*.95+mus+fx; m/=max(1,np.abs(m).max()/.95); sf.write(out+'.raw.wav',m,SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {out}.raw.wav -af loudnorm=I={I}:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false -ar 48000 {out}",shell=True,check=True)
def fxs(tl,D,FX):
    for i,s in enumerate(tl):
        if i and s['sc'].startswith('chap'): D.add('whoosh_grave',s['t0'],prio=2)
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
            m=m[:L]; m=m/(np.sqrt((m**2).mean())+1e-9); f=int(1.6*SR); m[:f]*=np.linspace(0,1,f); m[-f:]*=np.linspace(1,0,f); e=min(N,i+L); mu[i:e]+=m[:e-i]
    D=Diretor(v,tot,longo=True); mu=D.musica(mu,-21); fxs(tl,D,FX); fx=D.render(); print(D.relatorio()); print('MISS',rend.MISS); mixdown(v,mu,fx,'out/mix.wav')
    subprocess.run("ffmpeg -hide_banner -i out/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2",shell=True)
