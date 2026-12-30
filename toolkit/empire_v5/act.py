"""Empire Math v5 — motor vetorial em Skia (30/12/2026): tudo desenhado e animado, sem slide. g = lapis; atores reutilizaveis."""
import skia, math, random, functools
from contextlib import contextmanager
FD='/home/claude/em5/fonts/'; FA='/home/claude/videos-sylence/assets/fonts/'
TF={'b':FD+'ITBlack.ttf','m':FD+'ITBold.ttf','r':FD+'ITMed.ttf','h':FA+'Caveat-Bold.ttf','d':FA+'v3/DelaGothicOne-Regular.ttf','mono':'/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf','s':'/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'}
_tf={k:skia.Typeface.MakeFromFile(v) for k,v in TF.items()}
@functools.lru_cache(4000)
def FT(k,s): f=skia.Font(_tf[k],s); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ez(u): u=cl(u); return u*u*(3-2*u)
def eo(u): u=cl(u); return 1-(1-u)**3
def ob(u,s=1.7):
    u=cl(u)-1; return u*u*((s+1)*u+s)+1
def bnc(u):
    u=cl(u)
    if u<1/2.75: return 7.5625*u*u
    if u<2/2.75: u-=1.5/2.75; return 7.5625*u*u+.75
    if u<2.5/2.75: u-=2.25/2.75; return 7.5625*u*u+.9375
    u-=2.625/2.75; return 7.5625*u*u+.984375
def lp(a,b,u): return a+(b-a)*u
def mx(a,b,u): return tuple(int(lp(x,y,cl(u))) for x,y in zip(a,b))
def C(c,a=1.): return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(255*cl(a*(c[3]/255 if len(c)>3 else 1))))
RED=(222,38,45);DRED=(150,18,28);CREAM=(255,244,224);INK=(28,24,34);TEAL=(12,70,82);MINT=(120,214,186);GOLD=(255,190,50);WHITE=(255,255,255)
STEEL=(196,204,214);DST=(110,120,136);NAVY=(14,20,46);GREEN=(46,150,92);BLUE=(36,92,190);SKIN=[(244,200,164),(140,90,62),(224,172,130),(92,58,42)]
class G:
    def __init__(s,cv,W,H): s.c=cv;s.W=W;s.H=H
    def p(s,col,a=1.,st=0,sh=None,blur=0):
        p=skia.Paint(AntiAlias=True,Color=C(col,a))
        if st: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
        if sh: p.setShader(sh)
        if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
        return p
    @contextmanager
    def at(s,x=0,y=0,rot=0,sc=1,sy=None):
        s.c.save();s.c.translate(x,y)
        if rot: s.c.rotate(rot)
        if sc!=1 or sy is not None: s.c.scale(max(sc,1e-4),max(sc if sy is None else sy,1e-4))
        yield; s.c.restore()
    @contextmanager
    def al(s,a):
        if a>=.995: yield;return
        s.c.saveLayerAlpha(None,int(255*cl(a))); yield; s.c.restore()
    @contextmanager
    def clip(s,path):
        s.c.save(); s.c.clipPath(path,True); yield; s.c.restore()
    def rect(s,x,y,w,h,col,r=0,a=1.,st=0,blur=0):
        rr=skia.Rect.MakeXYWH(x,y,w,h); p=s.p(col,a,st,blur=blur)
        s.c.drawRoundRect(rr,r,r,p) if r else s.c.drawRect(rr,p)
    def circ(s,x,y,r,col,a=1.,st=0,blur=0): s.c.drawCircle(x,y,max(r,.01),s.p(col,a,st,blur=blur))
    def oval(s,x,y,w,h,col,a=1.,st=0,blur=0): s.c.drawOval(skia.Rect.MakeXYWH(x,y,w,h),s.p(col,a,st,blur=blur))
    def path(s,pts,close=True):
        q=skia.Path(); q.moveTo(*pts[0]); [q.lineTo(*k) for k in pts[1:]]
        if close: q.close()
        return q
    def poly(s,pts,col,a=1.,st=0,close=True,blur=0): s.c.drawPath(s.path(pts,close),s.p(col,a,st,blur=blur))
    def line(s,x0,y0,x1,y1,col,w=6,a=1.): s.c.drawLine(x0,y0,x1,y1,s.p(col,a,w))
    def curve(s,pts,col,w=6,a=1.,u=1.):
        if u<=0: return
        q=skia.Path();q.moveTo(*pts[0])
        if len(pts)==3:q.quadTo(*pts[1],*pts[2])
        elif len(pts)==4:q.cubicTo(*pts[1],*pts[2],*pts[3])
        else:[q.lineTo(*k) for k in pts[1:]]
        if u<1:
            m=skia.PathMeasure(q,False); d=skia.Path(); m.getSegment(0,m.getLength()*cl(u),d,True); q=d
        s.c.drawPath(q,s.p(col,a,w))
    def grad(s,x,y,w,h,c0,c1,r=0,horiz=False,a=1.,mid=None):
        cs=[C(c0,a)]+([C(mid,a)] if mid else [])+[C(c1,a)]
        sh=skia.GradientShader.MakeLinear([skia.Point(x,y),skia.Point(x+w,y) if horiz else skia.Point(x,y+h)],cs)
        rr=skia.Rect.MakeXYWH(x,y,w,h);p=s.p(c0,1,sh=sh); s.c.drawRoundRect(rr,r,r,p)
    def glow(s,x,y,r,col,a=.5):
        s.c.drawCircle(x,y,r,s.p(col,1,sh=skia.GradientShader.MakeRadial(skia.Point(x,y),r,[C(col,a),C(col,0)])))
    def tw(s,t,size,f='b'): return FT(f,size).measureText(t)
    def text(s,t,x,y,size,col=INK,f='b',an='m',st=0,sc=INK,a=1.,maxw=None,sh=0):
        """y = centro das maiusculas"""
        if maxw:
            w=s.tw(t,size,f)
            if w>maxw: size=size*maxw/w
        ft=FT(f,round(size,1)); w=ft.measureText(t); x0=x-w/2 if an=='m' else (x-w if an=='r' else x); y0=y+size*(.36 if f!='h' else .25)
        if sh: s.c.drawString(t,x0+sh,y0+sh,ft,s.p((0,0,0),.35*a))
        if st: p=s.p(sc,a,st*2); s.c.drawString(t,x0,y0,ft,p)
        s.c.drawString(t,x0,y0,ft,s.p(col,a)); return w
    def hand(s,t,x,y,size,col=RED,u=1.,an='l',a=1.):
        n=int(len(t)*cl(u)); w=s.tw(t,size,'h'); x0=x if an=='l' else (x-w/2 if an=='m' else x-w)
        if n: s.text(t[:n],x0,y,size,col,'h','l',a=a)
    def arrow(s,pts,col=RED,w=9,u=1.,hd=30):
        s.curve(pts,col,w,u=u)
        if u>=.95:
            (xa,ya),(xb,yb)=pts[-2],pts[-1]; an=math.atan2(yb-ya,xb-xa)
            for d in (2.5,-2.5): s.line(xb,yb,xb+hd*math.cos(an+d),yb+hd*math.sin(an+d),col,w)
    def img(s,im,x,y,w,h,src=None):
        q=skia.SamplingOptions(skia.CubicResampler.Mitchell()); s.c.drawImageRect(im,src or skia.Rect.MakeWH(im.width(),im.height()),skia.Rect.MakeXYWH(x,y,w,h),q,skia.Paint(AntiAlias=True))
@functools.lru_cache(40)
def cached(fn,W,H,*a):
    sf=skia.Surface(W,H); fn(G(sf.getCanvas(),W,H),*a); return sf.makeImageSnapshot()
def bg(g,fn,*a): g.c.drawImage(cached(fn,g.W,g.H,*a),0,0)
@functools.lru_cache(20)
def photo(k): return skia.Image.open(f'/home/claude/em5/fotos/{k}.jpg')

# ================= atores =================
def can(g,x,y,h,col=RED,rot=0,label='COLA',sx=1.,open_=False,face=None,t=0,sh=True):
    """lata generica (desenho proprio, sem marca). x,y = centro da base"""
    w=h*.54
    if sh: g.oval(x-w*.62,y-h*.045,w*1.24,h*.1,(0,0,0),.22)
    with g.at(x,y,rot,1):
        g.c.scale(sx,1); dk=mx(col,(0,0,0),.45); lt=mx(col,WHITE,.35)
        g.grad(-w*.42,-h*.06,w*.84,h*.06,DST,STEEL,h*.02,True)
        g.grad(-w/2,-h*.92,w,h*.88,dk,dk,h*.05,True,mid=lt)
        g.grad(-w/2,-h*.92,w*.55,h*.88,dk,col,h*.05,True); g.grad(-w*.05,-h*.92,w*.55,h*.88,col,dk,h*.05,True)
        q=skia.Path(); q.moveTo(-w/2,-h*.36);q.cubicTo(-w*.2,-h*.56,w*.15,-h*.16,w/2,-h*.38);q.lineTo(w/2,-h*.28);q.cubicTo(w*.15,-h*.06,-w*.2,-h*.46,-w/2,-h*.26);q.close(); g.c.drawPath(q,g.p(CREAM,.95))
        g.poly([(-w/2,-h*.9),(-w*.4,-h*.975),(w*.4,-h*.975),(w/2,-h*.9)],STEEL); g.oval(-w*.4,-h*1.0,w*.8,h*.055,(226,232,238)); g.oval(-w*.33,-h*.99,w*.66,h*.035,DST)
        if label and not face: g.text(label,0,-h*.62,h*.17,CREAM,'d',maxw=w*.84)
        g.rect(-w*.36,-h*.86,w*.07,h*.74,WHITE,w*.03,.35)
        if face: eyes(g,0,-h*.66,h*.075,face,t)
def eyes(g,x,y,r,mood,t):
    bl=.12 if (t%3.7)<.12 else 1
    look=math.sin(t*.9)*r*.35
    for k in (-1,1):
        with g.at(x+k*r*1.35,y,0,1,bl):
            g.circ(0,0,r,WHITE); g.circ(look,r*.1,r*.5,INK)
        if mood=='shifty': g.line(x+k*r*.4,y-r*1.0,x+k*r*2.3,y-r*1.45,INK,r*.38)
        if mood=='worry': g.line(x+k*r*.5,y-r*1.7,x+k*r*2.2,y-r*1.15,INK,r*.32)
    if mood=='shifty': g.curve([(x-r*.9,y+r*2.0),(x+r*.2,y+r*2.1),(x+r*1.1,y+r*1.6)],INK,r*.32)
    elif mood=='worry': g.curve([(x-r*.9,y+r*2.3),(x,y+r*1.6),(x+r*.9,y+r*2.3)],INK,r*.32)
    else: g.curve([(x-r*.9,y+r*1.7),(x,y+r*2.5),(x+r*.9,y+r*1.7)],INK,r*.32)
def pack(g,x,y,w,col=RED,rot=0,n='12',a=1.):
    """caixa de 12 latas; x,y = centro da base"""
    h=w*.5; d=w*.16; dk=mx(col,(0,0,0),.35)
    g.oval(x-w*.55,y-h*.06,w*1.2,h*.16,(0,0,0),.22)
    with g.at(x,y,rot):
        g.poly([(w/2,0),(w/2+d,-d*.6),(w/2+d,-h-d*.6),(w/2,-h)],dk); g.poly([(-w/2,-h),(-w/2+d,-h-d*.6),(w/2+d,-h-d*.6),(w/2,-h)],mx(col,WHITE,.25))
        g.rect(-w*.1+d/2,-h-d*.42,w*.2,d*.22,dk,d*.1)
        g.grad(-w/2,-h,w,h,col,mx(col,(0,0,0),.18))
        q=skia.Path();q.moveTo(-w/2,-h*.34);q.cubicTo(-w*.2,-h*.62,w*.2,-h*.02,w/2,-h*.34);q.lineTo(w/2,-h*.16);q.cubicTo(w*.2,h*.02,-w*.2,-h*.42,-w/2,-h*.14);q.close();g.c.drawPath(q,g.p(CREAM))
        g.text('COLA',-w*.13,-h*.66,h*.3,CREAM,'d'); g.circ(w*.32,-h*.7,h*.21,GOLD); g.text(n,w*.32,-h*.7,h*.24,INK)
def tag(g,x,y,s,size=90,rot=0,col=GOLD,tc=INK,sc=1.,sub=None):
    w=g.tw(s,size,'d')+size*1.1; h=size*1.5
    with g.at(x,y,rot,sc):
        pts=[(-w/2-h*.35,0),(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
        g.poly([(a+8,b+10) for a,b in pts],(0,0,0),.28); g.poly(pts,col); g.circ(-w/2-h*.06,0,h*.09,INK); g.text(s,size*.12,-size*.0,size,tc,'d')
        if sub: g.text(sub,0,h*.72,size*.34,WHITE,'m',st=4)
def coin(g,x,y,r,s='5¢',spin=1.,col=STEEL,a=1.):
    with g.at(x,y,0,1):
        g.c.scale(max(abs(spin),.06),1); dk=mx(col,(0,0,0),.4)
        g.circ(r*.05,r*.06,r,dk,a); g.circ(0,0,r,col,a); g.circ(0,0,r*.86,dk,a,r*.05); g.circ(-r*.3,-r*.35,r*.35,WHITE,.28*a)
        if spin>.25: g.text(s,0,0,r*(.85 if len(s)<3 else (.66 if len(s)<4 else .56)),dk,'d',a=a)
def bill(g,x,y,w,rot=0,s='$1',a=1.):
    h=w*.44
    with g.at(x,y,rot):
        g.rect(-w/2+5,-h/2+7,w,h,(0,0,0),w*.02,.25*a); g.rect(-w/2,-h/2,w,h,(150,196,150),w*.02,a); g.rect(-w/2+w*.04,-h/2+w*.04,w*.92,h-w*.08,(70,120,80),w*.015,a,w*.012)
        g.circ(0,0,h*.3,(190,220,186),a); g.circ(0,0,h*.3,(70,120,80),a,w*.012); g.text(s,0,0,h*.36,(50,96,60),'d',a=a)
        for k in (-1,1): g.text('1',k*w*.38,0,h*.3,(70,120,80),'d',a=a)
def truck(g,x,y,w,t=0,col=RED,v=1.,label='COLA CO.'):
    """x,y = chao, frente para a direita"""
    h=w*.36; b=math.sin(t*22)*w*.003*v
    g.oval(x-w*.55,y-w*.02,w*1.1,w*.05,(0,0,0),.28)
    with g.at(x,y+b):
        g.grad(-w*.5,-h*1.18,w*.7,h*.98,mx(col,WHITE,.12),mx(col,(0,0,0),.15),w*.012); g.rect(-w*.5,-h*.3,w*.7,h*.1,CREAM)
        g.text(label,-w*.15,-h*.76,h*.3,CREAM,'d',maxw=w*.6)
        g.poly([(w*.22,-h*.2),(w*.22,-h*.92),(w*.38,-h*.92),(w*.47,-h*.55),(w*.5,-h*.5),(w*.5,-h*.2)],CREAM); g.poly([(w*.27,-h*.55),(w*.27,-h*.84),(w*.36,-h*.84),(w*.43,-h*.55)],(130,190,214))
        g.rect(w*.47,-h*.42,w*.03,h*.09,GOLD); g.rect(-w*.5,-h*.22,w,h*.07,INK)
        for wx in (-w*.36,-w*.24,w*.34):
            g.circ(wx,-h*.13,h*.15,INK)
            with g.at(wx,-h*.13,(t*400*v)%360): g.circ(0,0,h*.075,STEEL); g.line(-h*.06,0,h*.06,0,DST,h*.02)
def barrel(g,x,y,h,t=0,label='SECRET',sub='RECIPE',face=None,col=(60,40,70)):
    w=h*.72; g.oval(x-w*.6,y-h*.05,w*1.2,h*.12,(0,0,0),.25)
    with g.at(x,y):
        dk=mx(col,(0,0,0),.45); g.grad(-w/2,-h*.94,w,h*.92,dk,dk,h*.05,True,mid=mx(col,WHITE,.28)); g.oval(-w/2,-h,w,h*.14,mx(col,WHITE,.35)); g.oval(-w*.42,-h*.98,w*.84,h*.1,dk)
        for k in (.16,.8): g.rect(-w*.52,-h*k,w*1.04,h*.045,GOLD,4)
        if face: eyes(g,0,-h*.62,h*.07,face,t); g.rect(-w*.38,-h*.36,w*.76,h*.16,CREAM,6); g.text(label,0,-h*.28,h*.09,INK,'d',maxw=w*.68)
        else: g.rect(-w*.4,-h*.62,w*.8,h*.34,CREAM,8); g.text(label,0,-h*.52,h*.1,INK,'d',maxw=w*.7); g.text(sub,0,-h*.38,h*.1,RED,'d',maxw=w*.7)
def balloon(g,x,y,r,t=0,label='INFLATION',face=None,col=(120,90,210)):
    b=math.sin(t*1.6)*r*.05
    g.curve([(x,y+r*1.2+b),(x+math.sin(t*2)*r*.3,y+r*1.7),(x,y+r*2.3)],INK,r*.03)
    with g.at(x,y+b):
        g.oval(-r,-r*1.12,r*2,r*2.3,col); g.poly([(-r*.12,r*1.28),(r*.12,r*1.28),(0,r*1.1)],mx(col,(0,0,0),.3)); g.oval(-r*.62,-r*.8,r*.42,r*.6,WHITE,.35)
        if face: eyes(g,0,-r*.25,r*.17,face,t); g.text(label,0,r*.62,r*.26,WHITE,'d',maxw=r*1.6)
        else: g.text(label,0,r*.05,r*.32,WHITE,'d',maxw=r*1.75)
def person(g,x,y,h,body=BLUE,skin=0,hair=(50,34,28),hat=None,la=25,ra=-25,t=0,walk=0,legs=INK,tie=None,face=True,sil=None,flip=1):
    """boneco chapado; y = chao; la/ra = angulo do braco (0 = pendurado, 90 = horizontal, 170 = pra cima)"""
    sk=sil or SKIN[skin]; body=sil or body; legs=sil or legs; hair=sil or hair; br=math.sin(t*2.1+x)*h*.004
    with g.at(x,y):
        g.c.scale(flip,1)
        if not sil: g.oval(-h*.17,-h*.015,h*.34,h*.035,(0,0,0),.25)
        for k in (-1,1):
            s=math.sin(t*9+(k>0)*math.pi)*h*.09*walk; g.line(k*h*.05,-h*.42,k*h*.055+s,-h*.02,legs,h*.075); g.line(k*h*.055+s,-h*.018,k*h*.055+s+h*.04,-h*.018,mx(legs,(0,0,0),.4),h*.04)
        def arm(k,ang,front):
            a=math.radians(90-ang); sx,sy=k*h*.115,-h*.72+br; ex,ey=sx+k*math.cos(a)*h*.15,sy+math.sin(a)*h*.15; a2=math.radians(90-ang*1.12); hx,hy=ex+k*math.cos(a2)*h*.15,ey+math.sin(a2)*h*.15
            g.curve([(sx,sy),(ex,ey),(hx,hy)] ,mx(body,(0,0,0),.18),h*.066); g.circ(hx,hy,h*.034,sk)
        arm(-1,la,0)
        g.rect(-h*.135,-h*.79+br,h*.27,h*.42,body,h*.07)
        if tie: g.poly([(-h*.05,-h*.79+br),(h*.05,-h*.79+br),(0,-h*.66+br)],WHITE); g.poly([(-h*.014,-h*.75+br),(h*.014,-h*.75+br),(h*.022,-h*.56+br),(0,-h*.53+br),(-h*.022,-h*.56+br)],tie)
        arm(1,ra if ra>=0 else -ra,1)
        hy=-h*.89+br; g.rect(-h*.03,hy+h*.05,h*.06,h*.08,mx(sk,(0,0,0),.12)); g.circ(0,hy,h*.085,sk)
        if hat!='fedora': 
            q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(-h*.09,hy-h*.095,h*.18,h*.17),175,190); q.close(); g.c.drawPath(q,g.p(hair))
        if hat=='fedora': g.oval(-h*.14,hy-h*.075,h*.28,h*.045,hair); g.rect(-h*.082,hy-h*.15,h*.164,h*.1,hair,h*.03); g.rect(-h*.082,hy-h*.08,h*.164,h*.022,sil or RED)
        if hat=='cap': g.rect(-h*.085,hy-h*.1,h*.17,h*.07,sil or RED,h*.03); g.rect(0,hy-h*.05,h*.14,h*.022,sil or DRED,h*.01)
        if face and not sil:
            bl=.15 if ((t+x*.01)%3.3)<.12 else 1
            for k in (-1,1): g.oval(k*h*.032+h*.008-h*.009,hy-h*.008-h*.011*bl,h*.018,h*.022*bl,INK)
            g.curve([(-h*.022,hy+h*.035),(h*.008,hy+h*.05),(h*.036,hy+h*.033)],INK,h*.008)
def stamp(g,x,y,s,size,u,col=RED,rot=-9):
    if u<=0: return
    sc=lp(2.4,1,eo(u)); w=g.tw(s,size,'d')
    with g.at(x,y,rot,sc),g.al(cl(u*2)):
        g.rect(-w/2-size*.35,-size*.75,w+size*.7,size*1.5,CREAM,size*.18,.92); g.rect(-w/2-size*.35,-size*.75,w+size*.7,size*1.5,col,size*.18,1,size*.1); g.text(s,0,0,size,col,'d')
def pill(g,x,y,s,size,col=RED,tc=WHITE,a=1.,an='m',f='b'):
    w=g.tw(s,size,f)+size*1.1; x0=x-w/2 if an=='m' else (x if an=='l' else x-w)
    g.rect(x0+5,y-size*.8+7,w,size*1.6,(0,0,0),size*.4,.25*a); g.rect(x0,y-size*.8,w,size*1.6,col,size*.4,a); g.text(s,x0+w/2,y,size,tc,f,a=a); return w
def machine(g,x,y,h,t=0,slot='5¢ ONLY',col=RED):
    w=h*.46; g.oval(x-w*.6,y-h*.03,w*1.2,h*.07,(0,0,0),.3)
    g.grad(x-w/2,y-h,w,h*.97,mx(col,WHITE,.15),mx(col,(0,0,0),.25),h*.06); g.rect(x-w*.42,y-h*.93,w*.84,h*.2,CREAM,h*.03); g.text('COLA',x,y-h*.83,h*.1,RED,'d',maxw=w*.7)
    g.rect(x-w*.36,y-h*.66,w*.42,h*.42,(30,34,46),h*.02)
    for k in range(3): g.rect(x-w*.31+k*w*.125,y-h*.6,w*.08,h*.3,(70,40,30),h*.015); g.rect(x-w*.29+k*w*.125,y-h*.63,w*.04,h*.05,(70,40,30))
    g.rect(x+w*.14,y-h*.62,w*.28,h*.13,STEEL,8); g.rect(x+w*.265,y-h*.6,w*.025,h*.08,INK); g.text(slot,x+w*.28,y-h*.44,h*.036,CREAM,'b',maxw=w*.32); g.rect(x-w*.3,y-h*.17,w*.6,h*.1,(30,34,46),h*.02)
def paper(g,x,y,w,h,rot=0,col=(252,247,234)):
    g.c.save(); g.c.translate(x,y); g.c.rotate(rot); g.rect(-w/2+14,-h/2+18,w,h,(0,0,0),6,.3); g.rect(-w/2,-h/2,w,h,col,6); g.c.restore()
def lines(g,x,y,w,n,gap,col=(170,160,146),seed=1,h=10):
    r=random.Random(seed)
    for k in range(n): g.rect(x,y+k*gap,w*r.uniform(.7,1),h,col,h/2)
def rays(g,x,y,col,a,t,n=16,R=2400):
    for k in range(n):
        an=t*.12+k*2*math.pi/n; d=math.pi/n*.5; g.poly([(x,y),(x+R*math.cos(an-d),y+R*math.sin(an-d)),(x+R*math.cos(an+d),y+R*math.sin(an+d))],col,a)
@functools.lru_cache(4)
def grain(W,H,k):
    import numpy as np; r=np.random.default_rng(k); n=r.integers(0,255,(H//2,W//2),dtype=np.uint8); z=np.zeros((H//2,W//2,4),np.uint8); z[...,:3]=n[...,None]; z[...,3]=255; return skia.Image.fromarray(z)
@functools.lru_cache(4)
def overlay(W,H):
    """grao fixo + vinheta numa imagem so (srcOver): 10x mais rapido que softlight e comprime bem"""
    import numpy as np
    r=np.random.default_rng(1); n=np.repeat(np.repeat(r.normal(0,1,((H+1)//2,(W+1)//2)),2,0),2,1)[:H,:W]; yy,xx=np.mgrid[0:H,0:W]; d=np.hypot(xx-W/2,yy-H/2)/(max(W,H)*.75); v=np.clip((d-.55)/.45,0,1)*.38
    ga=np.clip(np.abs(n)*.012,0,.05); a=v+ga*(1-v); z=np.zeros((H,W,4),np.uint8); z[...,3]=(a*255).astype(np.uint8); w=np.where(n>0,ga*(1-v)/np.maximum(a,1e-6),0); z[...,:3]=(w*255)[...,None].astype(np.uint8)
    return skia.Image.fromarray(z,skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType) if False else skia.Image.fromarray(z)
def finish(g,f): g.c.drawImage(overlay(g.W,g.H),0,0)
