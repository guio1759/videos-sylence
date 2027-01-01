"""python3 rend.py sheet cena1,cena2 [n]|times t1 t2 ..|video A B out|info"""
import sys,json,re,subprocess,math,os
import skia,numpy as np
import roteiro as RT, act
from act import *
FPS=30; OUT='/home/claude/em5/out'; TD=.42
nz=lambda w: re.sub(r'[^a-z0-9]','',w.lower())
MISS=set()
def mkA(words,t0,name):
    def A(w,n=0,df=None):
        ks=[x['t0']-t0 for x in words if nz(x['w'])==nz(w)]
        if n<len(ks): return ks[n]
        if df is None: MISS.add((name,w,n)); return 99
        return df
    return A
def load(caps,cenas,out=OUT,endt=9.,lead=.14):
    tl=[];off=0;ch=[]
    for c in caps:
        sj=json.load(open(f'{out}/{c[0]}/segs.json')); last=c is caps[-1]; ch.append((c[0],off,sj['total'],c[2],c[3]))
        cur=None
        for sg in sj['segs']:
            if cur is None or cur['sc']!=sg['sc']:
                cur={'sc':sg['sc'],'t0':off+(sg['t0']-lead if cur else 0),'w':[],'c':c[0]}; tl.append(cur)
            cur['w']+=[{'w':w['w'],'t0':w['t0']+off,'t1':w['t1']+off} for w in sg['words']]; cur['last']=off+sg['t1']
        off+=sj['total']
    if endt: tl.append({'sc':'end','t0':off+.1,'w':[],'c':caps[-1][0],'last':off}); off+=endt
    for i,s in enumerate(tl):
        s['t1']=tl[i+1]['t0'] if i<len(tl)-1 else off; s['fn']=getattr(cenas,'s_'+s['sc'],None) or blank(s['sc']); s['A']=mkA(s['w'],s['t0'],s['sc'])
    return tl,off,ch
def blank(n):
    def f(g,t,d,A): g.rect(0,0,g.W,g.H,(60,60,70)); g.text('TODO '+n,g.W/2,g.H/2,80,WHITE)
    return f
TRK=['zoom','whip','circle','push','iris','whipl','zoom','drop']
def tr_of(tl,i):
    a,b=tl[i-1]['sc'],tl[i]['sc']
    if b.startswith('stop'): return 'train'
    if b in ('killer','ruler'): return 'zoom'
    return TRK[(i*5+3)%8]
def sf_(tl,i): return .25 if tr_of(tl,i)=='train' else 0
def td(tl,i): return .9 if tr_of(tl,i)=='train' else TD
def snap(sf,g,s,tt):
    g.c.save(); g.c.clear(skia.ColorBLACK); t=max(0,tt-s['t0']); s['fn'](g,min(t,s['t1']-s['t0']+.8),s['t1']-s['t0'],s['A']); g.c.restore(); return sf.makeImageSnapshot()
class R:
    def __init__(s,tl,W,H,hud=None):
        s.tl=tl;s.W=W;s.H=H;s.sf=[skia.Surface(W,H) for _ in range(3)];s.g=[G(x.getCanvas(),W,H) for x in s.sf];s.hud=hud
    def frame(s,tt,f):
        tl=s.tl; j=max(i for i,x in enumerate(tl) if x['t0']<=tt+1e-6) if tt>=tl[0]['t0'] else 0
        g=s.g[2]; W,H=s.W,s.H; k=None
        if j>0 and tt-tl[j]['t0']-sf_(tl,j)<td(tl,j)/2: k=j
        elif j<len(tl)-1 and tl[j+1]['t0']+sf_(tl,j+1)-tt<td(tl,j+1)/2: k=j+1
        if k is None: 
            g.c.save();g.c.clear(skia.ColorBLACK); x=tl[j]; x['fn'](g,max(0,tt-x['t0']),x['t1']-x['t0'],x['A']); g.c.restore()
        else:
            T_=td(tl,k); u=(tt-tl[k]['t0']-sf_(tl,k)+T_/2)/T_; e=ez(u); A=snap(s.sf[0],s.g[0],tl[k-1],tt); B=snap(s.sf[1],s.g[1],tl[k],tt); kd=tr_of(tl,k); c=g.c; c.save(); c.clear(skia.ColorBLACK)
            def dr(im,x=0,y=0,sc=1,a=1,bl=(0,0)):
                p=skia.Paint(Alphaf=cl(a),AntiAlias=True)
                if max(bl)>1: p.setImageFilter(skia.ImageFilters.Blur(bl[0],bl[1],skia.TileMode.kClamp))
                c.save(); c.translate(W/2+x,H/2+y); c.scale(sc,sc); c.translate(-W/2,-H/2); c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear),p); c.restore()
            m=math.sin(math.pi*cl(u))
            if kd=='zoom': dr(A,sc=1+1.6*e**1.5); dr(B,sc=1.3-.3*e,a=cl((e-.2)/.55))
            elif kd in('whip','whipl'): q=1 if kd=='whip' else -1; dr(A,-q*W*e,bl=(40*m,0)); dr(B,q*W*(1-e),bl=(40*m,0))
            elif kd=='push': dr(A,0,-H*e,bl=(0,26*m)); dr(B,0,H*(1-e),bl=(0,26*m))
            elif kd=='train':
                import sub as SB; L=W*1.25; X=lp(-L*.55,W+L*.55,u*.5+e*.5); dr(A); c.save(); c.clipRect(skia.Rect.MakeWH(max(0,X),H)); dr(B); c.restore()
                hh=H*1.12; g.rect(X-L*.5,0,L,H,(20,30,34),40,.0)
                SB.sub(g,X,H*.56,L,hh*.80,sh=False,seed=4)
                for q in range(6): g.rect(X-L*.40+q*L*.138,H*.10,L*.10,H*.17,(40,54,70),26); g.grad(X-L*.40+q*L*.138+8,H*.10+8,L*.10-16,H*.17-16,(255,240,180),(255,214,120),20)
            elif kd=='drop': dr(A,sc=1-.12*e); g.rect(0,0,W,H,(0,0,0),0,.5*e); dr(B,0,-H*(1-bnc(u)))
            else:
                dr(A); r=math.hypot(W,H)/2*e; q=skia.Path(); q.addCircle(W/2,H/2,r); c.save(); c.clipPath(q,True); dr(B,sc=1.15-.15*e); c.restore(); g.circ(W/2,H/2,r,GOLD if kd=='circle' else CREAM,1,16*(1-e)+1)
            c.restore()
        if s.hud: s.hud(g,tt,tl[j])
        finish(g,f)
        return s.sf[2]
def video(rr,a,b,outp,crf=17):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{rr.W}x{rr.H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-threads','1',outp],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(rr.frame(f/FPS,f).makeImageSnapshot().tobytes()) if False else p.stdin.write(np.asarray(rr.frame(f/FPS,f).makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)).tobytes())
    p.stdin.close();p.wait()
def sheet(rr,ts,outp,cols=4,w=480):
    from PIL import Image; ims=[]
    for t in ts:
        a=rr.frame(t,int(t*30)).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); im=Image.fromarray(a[...,:3]); im.thumbnail((w,w*2)); ims.append(im)
    h=ims[0].height; c=Image.new('RGB',(w*cols if rr.W>rr.H else ims[0].width*cols,h*((len(ims)+cols-1)//cols)))
    for k,im in enumerate(ims): c.paste(im,((k%cols)*im.width,(k//cols)*h))
    c.save(outp,quality=85)
def hud(g,tt,s):
    """pista do caso: quanto do $2.72 falta explicar"""
    sc=s['sc']; 
    if s['c'] in('c2','c3','c4') and not sc.startswith(('chap','stamp','mic','doc')): 
        pass
if __name__=='__main__':
    import cenas2
    CP=[c for c in RT.CAPS if os.path.exists(f'{OUT}/{c[0]}/segs.json') and (not os.environ.get('CAPS') or c[0] in os.environ['CAPS'].split(','))]
    tl,tot,ch=load(CP,cenas2); rr=R(tl,1920,1080)
    m=sys.argv[1]
    if m=='info': print(tot); [print(f"{s['t0']:.1f}",s['sc'],round(s['t1']-s['t0'],1)) for s in tl]
    if m=='sheet':
        ns=sys.argv[2].split(','); n=int(sys.argv[3]) if len(sys.argv)>3 else 4; ts=[]
        for s in tl:
            if s['sc'] in ns: ts+=[s['t0']+.25+(s['t1']-s['t0']-.5)*k/(n-1) for k in range(n)]
        sheet(rr,ts,os.environ.get('SHEET','/home/claude/em5/sheet.jpg'),cols=n)
    if m=='times': sheet(rr,[float(x) for x in sys.argv[2:]],os.environ.get('SHEET','/home/claude/em5/sheet.jpg'),cols=int(os.environ.get('COLS',4)))
    if m=='video': video(rr,int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    if MISS: print('MISS',MISS)
