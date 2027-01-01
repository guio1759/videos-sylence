"""Capitulos 1, 2 e 3 (menos as placas stop*): Bridgeport, a maquina de lojas, a ideia dos cinco dolares"""
from sub import *
W,H=1920,1080
_PAL=[(222,84,70),(60,130,190),(240,170,60),(120,90,170),(70,160,120),(214,120,150),(90,110,140),(180,110,60)]
# ---------- utilidades ----------
def _hp(x,y,h,k,ang):
    """posicao da mao de person(): k=-1 esquerda, 1 direita"""
    a=math.radians(90-ang); b=math.radians(90-ang*1.12); return x+k*h*(.115+.15*math.cos(a)+.15*math.cos(b)), y-h*.72+h*.15*(math.sin(a)+math.sin(b))
def _guy(g,k,x,y,h,t,walk=1,flip=1,**kw):
    r=random.Random(k*7+1); a=dict(body=_PAL[r.randrange(8)],skin=r.randrange(4),hair=[(50,34,28),(28,24,30),(150,96,50),(200,160,90)][r.randrange(4)],la=20,ra=20,t=t+k*.37,walk=walk,flip=flip,legs=[INK,(44,56,92),(80,66,58)][r.randrange(3)]); a.update(kw); person(g,x,y,h,**a)
@functools.lru_cache(24)
def _subim(L):
    w=int(L*2.2); h=int(L*.24*2*1.45); sf=skia.Surface(w,h); q=G(sf.getCanvas(),w,h); sub(q,w/2,h*.6,L*2,sh=False,seed=2); return sf.makeImageSnapshot()
def _ms(g,x,y,L,rot=0,sc=1.,a=1.):
    """sanduiche barato (imagem em cache) para multidoes"""
    im=_subim(int(L)); w=L*1.1; h=w*im.height()/im.width()
    with g.at(x,y,rot,sc): g.c.drawImageRect(im,skia.Rect.MakeWH(im.width(),im.height()),skia.Rect.MakeXYWH(-w/2,-h*.6,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kNone),skia.Paint(AntiAlias=True,Alphaf=cl(a)))
@contextmanager
def _cam(g,cx,cy,z=1.,dx=0,dy=0):
    with g.at(960+dx,540+dy,0,z): g.c.translate(-cx,-cy); yield
def _bub(g,x,y,w,h,tail,u=1.,think=True,col=WHITE):
    """balao de pensamento (nuvem) ou de fala; tail = ponto da cabeca"""
    if u<=0: return
    s=cl(ob(u),.01,1.1); dx,dy=tail[0]-x,tail[1]-y
    if think:
        for k,(f,r) in enumerate(((.98,10),(.87,17),(.74,25))): g.circ(x+dx*f,y+dy*f,r*s,col)
    else: 
        n=math.hypot(dx,dy); nx,ny=-dy/n*34*s,dx/n*34*s; g.poly([(x+dx*.3+nx,y+dy*.3+ny),(x+dx*.3-nx,y+dy*.3-ny),(x+dx*s,y+dy*s)],col)
    with g.at(x,y,0,s):
        if think:
            g.rect(-w*.42,-h*.38,w*.84,h*.76,col,h*.3)
            for a,b,r in ((-.36,-.12,.3),(-.14,-.28,.34),(.14,-.27,.33),(.36,-.1,.31),(.3,.2,.28),(0,.26,.3),(-.3,.2,.28)): g.circ(a*w,b*h,r*h,col)
        else: g.rect(-w/2,-h/2,w,h,col,h*.28)
def _jar(g,x,y,w,h,n,cap,label,col=GOLD,s='$',lc=FOREST,seed=1):
    """pote de vidro com n moedas (cap = quantas cabem); y = base"""
    g.oval(x-w*.6,y-h*.04,w*1.2,h*.1,(0,0,0),.25); g.rect(x-w/2,y-h,w,h,(206,232,240),w*.14,.30); r=random.Random(seed); c=6; rr=w/(c*2)*.94; nr=max(1,cap/c); st=(h*.78-rr*2)/max(1,nr-1)
    for k in range(int(cl(n,0,cap))): g_x=x-w/2+w*.06+rr*.9+(k%c)*(w*.88-rr*1.8)/(c-1)+(rr*.3 if (k//c)%2 else -rr*.1); coin(g,g_x+r.uniform(-2,2),y-rr-5-(k//c)*st,rr,s,1,col)
    g.rect(x-w/2,y-h,w,h,(226,244,250),w*.14,.9,6); g.rect(x-w*.42,y-h*.9,w*.07,h*.7,WHITE,w*.03,.5); g.rect(x-w*.54,y-h*1.03,w*1.08,h*.07,STEEL,8)
    if label: g.rect(x-w*.4,y-h*.46,w*.8,h*.2,CREAM,8); g.text(label,x,y-h*.36,h*.13,lc,'b',maxw=w*.72)
def _strike(g,x0,x1,y,u,w=16,col=RED): 
    if u>0: g.line(x0,y+10,lp(x0,x1,ez(u)),lp(y+10,y-10,ez(u)),col,w)
def _slide(g,u,fa,fb):
    """troca de tempo dentro da cena: A sai pela esquerda, B entra"""
    e=ez(u)
    if e<1:
        with g.at(-W*e,0): fa()
    if e>0:
        with g.at(W*(1-e),0): fb()
def _snow(g,t,n,a=1.,seed=3):
    r=random.Random(seed)
    for k in range(n): v=r.uniform(90,220); x=(r.uniform(0,W)+math.sin(t*1.3+k)*30-t*40)%W; g.circ(x,(r.uniform(0,H)+t*v)%H,r.uniform(3,8),WHITE,a*.9)
def _rain(g,t,n,a=.4,seed=4):
    r=random.Random(seed)
    for k in range(n): v=r.uniform(1300,1900); y=(r.uniform(0,H)+t*v)%(H+100)-50; x=(r.uniform(0,W)-t*v*.18)%W; g.line(x,y,x-9,y+48,(180,206,236),3.5,a)
def _dust(g,x,y,q,w):
    if 0<q<.6:
        for k in range(10): s=-1 if k%2 else 1; g.circ(x+s*(w*.4+q*w*(.5+k*.08)),y-12-(k%3)*16*q*3,(16+k*3)*(1-q/.6),(232,222,204),.7*(1-q/.6))
def _drop(t,t0,D=.55,h=1000):
    """deslocamento y negativo de algo que cai com quique; None se ainda nao caiu"""
    return None if t<t0 else -(1-bnc((t-t0)/D))*h
def _apr(g,x,y,h,skin=2,t=0,**k): apron(g,x,y,h,skin=skin,t=t,**k)
# ---------- fundos ----------
def _b_day(g,a=(126,200,226),b=(236,244,224),y=860,sun=1):
    g.grad(0,0,W,y,a,b); r=random.Random(5)
    if sun: g.glow(1660,150,420,(255,240,170),.8); g.circ(1660,150,80,(255,226,110))
    for x,yy,s in ((260,150,.9),(900,110,.7),(1330,230,.6)): 
        for dx,dy,q in ((-70,10,50),(-20,-16,66),(44,-4,56),(92,16,40)): g.circ(x+dx*s,yy+dy*s,q*s,WHITE,.8)
    for k in range(16):
        hh=r.uniform(150,380); c=mx([(150,190,196),(170,200,190),(190,196,180)][k%3],b,.35); g.rect(k*124-20,y-hh,120,hh,c)
        for i in range(3):
            for j in range(int(hh/52)): g.rect(k*124-2+i*34,y-hh+20+j*50,18,26,mx(c,WHITE,.45),2)
    g.grad(0,y,W,H-y,(202,198,190),(160,156,152)); g.rect(0,y,W,8,(226,222,212)); g.rect(0,y+120,W,H,(82,86,98)); g.rect(0,y+112,W,12,(236,232,222))
    for k in range(9): g.rect(k*240+20,y+170,120,10,SUN,3,.8)
def _b_den(g):
    g.grad(0,0,W,820,(214,170,112),(192,142,90)); 
    for k in range(25): g.rect(k*80,0,3,820,(170,120,74),0,.35)
    g.rect(0,790,W,34,(120,76,48)); g.grad(0,824,W,H-824,(146,94,62),(92,56,42))
    for k in range(-4,14): g.line(k*190+300,824,k*260-120,H,(80,48,36),4,.5)
    g.rect(676,96,648,488,(110,70,44),14); g.rect(696,116,608,448,(38,72,62),6); g.rect(740,584,520,16,(140,92,60),4); g.rect(800,574,60,12,WHITE,4); g.rect(890,574,40,12,SUN,4)
    for k in range(14): g.oval(720+k*40,480-(k%4)*70,130,30,WHITE,.03)
    g.oval(120,900,1680,130,(90,40,40),.45)
def _b_map(g,a=(214,228,190),line=WHITE):
    g.rect(0,0,W,H,a); r=random.Random(6); q=skia.Path(); q.moveTo(-20,250); q.cubicTo(500,120,700,420,1200,260); q.cubicTo(1500,160,1700,300,1960,200); g.c.drawPath(q,g.p((150,200,222),1,70))
    for k in range(9): g.line(k*260-60,0,k*260+r.uniform(-60,60),H,line,16)
    for k in range(6): g.line(0,k*210+40,W,k*210+r.uniform(0,80),line,16)
    for k in range(60): g.rect(r.uniform(0,W),r.uniform(0,H),r.uniform(26,60),r.uniform(22,46),mx(a,(150,140,110),.28),4)
    for k in range(18): g.circ(r.uniform(0,W),r.uniform(0,H),r.uniform(18,40),(150,196,130))
def _b_paper(g):
    g.grad(0,0,W,H,(250,244,226),(236,226,200))
    for k in range(25): g.rect(k*80,0,2,H,(120,150,160),0,.13)
    for k in range(14): g.rect(0,k*80,W,2,(120,150,160),0,.13)
def _b_shopwall(g): 
    b_tiles(g,(232,240,232),(196,208,198),52); g.grad(0,1000,W,80,(120,92,72),(80,60,50)); g.rect(0,994,W,12,(150,116,90))
# ---------- C1 ----------
def _college(g,s=1.):
    with g.at(0,0,0,s):
        g.rect(-100,-10,200,86,(226,206,172)); g.poly([(-118,-10),(0,-74),(118,-10)],(190,90,70)); g.circ(0,-34,13,CREAM); g.rect(-112,74,224,14,(180,160,130))
        for k in range(5): g.rect(-88+k*38,-4,20,78,WHITE,3)
def s_loan(g,t,d,A):
    tc=A('college')-.5; tb=A('friend')-.35; tn=A('nuclear')-.1; tp=A('Peter')-.1; to=A('open')-.1; ts=A('sandwich')-.1; th=A('hands')-.1; tk=A('thousand')-.1
    e=ez((t-tb+.4)/.9)
    with _cam(g,lp(648,960,e),lp(716,540,e),lp(1.5,1,e)):
        bg(g,_b_den)
        # quadro: atomo de giz -> o nucleo vira sanduiche
        u=ez((t-tn)/.9)
        if u>0:
            for k in range(3):
                with g.at(1000,330,k*60+t*12):
                    q=skia.Path(); q.addOval(skia.Rect.MakeXYWH(-215,-72,430,144)); m=skia.PathMeasure(q,False); s=skia.Path(); m.getSegment(0,m.getLength()*u,s,True); g.c.drawPath(s,g.p(WHITE,.75,6)); a=t*3.2+k*2; g.circ(215*math.cos(a),72*math.sin(a),13*u,SUN if t<to else [TOM,LETT,CHE][k])
            if t<to: 
                for k in range(7): an=k*.9; g.circ(1000+20*math.cos(an)*(k>0),330+20*math.sin(an)*(k>0),17*u,(236,120,100) if k%2 else (130,190,230))
            else: _ms(g,1000,350,230,math.sin(t*3)*4,ob((t-to)/.45))
        # Fred
        fx=400; got=t>tk+.1; ang=lp(24,84,ez((t-th+.1)/.35)); ang2=lp(20,150,ez((t-tk-.15)/.3))
        person(g,fx,960,520,(232,120,60),0,(96,58,34),la=max(20,ang2)+math.sin(t*9)*(8 if got else 0),ra=ang if not got else 84,t=t,legs=(60,84,130))
        # sonho: faculdade -> loja
        x,y=lp(860,370,e),lp(560,270,e); s=lp(1.05,.95,e); uu=(t-.75)/.4
        if uu>0:
            _bub(g,x,y,470*s,290*s,(lp(500,430,e),lp(520,455,e)),uu)
            if t<ts:
                with g.at(x,y-20,0,cl(ob(uu),.01,1.1)*1.05): _college(g)
                if t>A('money')-.1: tag(g,x+100*s,y+88*s,'$$$',48,-6+math.sin(t*6)*3,RED,WHITE,ob((t-A('money')+.1)/.3)); 
                if t>A('college')-.1: g.text('COLLEGE',x-104*s,y+92*s,36,INK,'b',a=1)
            else:
                v=ob((t-ts)/.45); 
                with g.at(x,y+112,0,max(v,.01)): shop(g,0,0,270,1,t=t)
        # Buck
        bx=lp(2250,1560,eo((t-tb)/.8)); la=lp(20,86,ez((t-th+.2)/.35)) if t>th-.2 else (lp(20,112,ez((t-tn)/.3)) if t<to+1.2 else 112-92*ez((t-to-1.2)/.3))
        if bx<2200:
            person(g,bx,960,560,(240,242,246),0,(150,146,140),tie=(150,40,50),la=la,ra=20,t=t,walk=1-cl((t-tb)/.8)); hy=960-560*.89
            for k in (-1,1): g.circ(bx+k*19+3,hy-3,15,INK,1,4)
            g.line(bx-2,hy-3,bx+6,hy-3,INK,4)
        # dinheiro mao a mao: dez notas de cem
        if t>th:
            hx0,hy0=_hp(1560,960,560,-1,86); hx1,hy1=_hp(400,960,520,1,84)
            for k in range(10):
                q=ez((t-th-k*.09)/.55)
                if q>0: bill(g,lp(hx0,hx1+34,q),lp(hy0,hy1-10,q)-math.sin(q*math.pi)*110-k*9*q,170,lp(-8,(k%3-1)*5,q),'$100')
        big(g,'$1,000',1000,840,170,SUN,(t-tk)/.4,st=9)
        pill(g,400,1020,'FRED DELUCA, 17',44,INK,a=cl((t-.15)*5))
        if t>tp: pill(g,1560,1020,'PETER BUCK',44,FOREST,a=cl((t-tp)*5))
        if t>tn: pill(g,1560,340,'NUCLEAR PHYSICIST',38,SUN,INK,a=cl((t-tn)*4)*(1-cl((t-to-1.0)*4)))
def s_seven(g,t,d,A):
    tw=A('But')-.1; t3=A('DeLuca')-.1; t4=A('sandwiches')+.25; tm=A('Monday')-.2; t7=A('seven')-.05; w=ez((t-tw)/.7)
    bg(g,_b_day)
    if w>0:
        with g.al(w): bg(g,b_night,False)
        g.grad(0,840,W,240,(214,226,240),(160,178,206),a=w)
    shop(g,1500,900,640,1-.45*w,t=t)
    if w>0: 
        g.rect(1172,900-640*.82-26,656,40*w,WHITE,20); [g.circ(1200+k*66,900-640*.82-6,30*w,WHITE) for k in range(10)]; g.oval(1140,872,760,60*w,WHITE)
    # quadro: 312 sanduichinhos de verdade (26 x 12)
    g.rect(70,226,1060,506,DFOR,22); g.rect(70,226,1060,506,SUN,22,1,6); n=int(312*ez((t-t3)/max(.1,t4-t3))); r=random.Random(3); hrs=[tm+(t7+.12-tm)*k/6 for k in range(7)]; m=sum(t>=x for x in hrs)
    for k in range(312):
        i,j=k%26,k//26; x=100+20+i*39.2; y=270+j*39
        if t<tw:
            if k<n: _ms(g,x,y,36)
            else: g.rect(x-15,y-5,30,9,WHITE,4,.10)
        else:
            q=t-tw-r.random()*.5-(j*.02)
            if q<=0: _ms(g,x,y,36)
            elif q<.9: _ms(g,x+r.uniform(-80,80)*q,y+1500*q*q,36,q*200)
    if t>tw+.8:
        for k in range(7):
            u=ob((t-hrs[k])/.3); x=205+k*132; g.rect(x-56,666,112,10,WHITE,4,.25)
            if u>0: _ms(g,x,646,112,0,u)
        # relogio: uma venda por hora
        cx,cy=600,410; g.circ(cx,cy,124,CREAM); g.circ(cx,cy,124,SUN,1,10); hh=(t-tm)/(max(.1,t7-tm))*6
        for k in range(12): a=k*math.pi/6; g.line(cx+math.cos(a)*98,cy+math.sin(a)*98,cx+math.cos(a)*110,cy+math.sin(a)*110,INK,6)
        hh=max(-1,min(hh,6+(t-t7)*.2)); a=(10+hh)*math.pi/6-math.pi/2; g.line(cx,cy,cx+math.cos(a)*56,cy+math.sin(a)*56,INK,12); a=hh*2*math.pi-math.pi/2; g.line(cx,cy,cx+math.cos(a)*88,cy+math.sin(a)*88,RED,7); g.circ(cx,cy,10,INK)
    if t<tw: 
        pill(g,280,120,'DAY ONE',76,FOREST,SUN,f='bu',a=1); 
        if t>t3: g.text(str(n),1100,140,190,SUN,'bu','r',st=8,sh=6)
    else:
        with g.at(0,-260*(1-ob((t-tw)/.5))): pill(g,430,120,'A WINTER MONDAY',62,INK,WHITE,f='bu')
        if m and t>tm: big(g,str(m),1030,130,210,WHITE,(t-hrs[m-1])/.25,st=8); 
    # fila do primeiro dia / dono sozinho no inverno
    if t<tw+1:
        for k in range(9):
            x=-120+((k*210+t*330)%2000); 
            if t>tw: x-=(t-tw)*2400
            if x<1690: _guy(g,k,x,1010,260,t,1)
        for k in range(5):
            q=((t*1.1+k/5)%1); 
            if t<tw: _ms(g,lp(1700,2050,q),820-math.sin(q*2.4)*330,120,q*160)
    if w>0:
        _apr(g,1250,1010,330,0,t,la=20,ra=26+math.sin(t*2)*6); g.line(1250,1010,1250,1010,INK,1)
        _snow(g,t,90,w)
def s_second(g,t,d,A):
    tf=A('failing')-.4; tq=A('what')-.1; t2=A('opened')-.35; tp=A('people')-.3; tn=A('notice')-.1; th=A('Hold')-.1; tz=A('When')-.2; tr=A('problem')-.1; ta=A('one',1,9.2)-.35; ta2=A('more',1)-.05; ta3=d-.55
    bg(g,b_night); e=ez((t-tz)/.8); z=lp(1,.55,e); imp=[t2+.2,ta+.2,ta2+.2]; sk=sum(math.sin((t-i)*70)*14*math.exp(-(t-i)*8) for i in imp if t>i)
    g.rect(0,900,W,180,(60,62,86)); g.rect(0,900,W,10,(120,122,146)); 
    on=lp(.75,.06,ez((t-tf)/.6)); 
    if t<tf+.9: on*=(.45+.55*(math.sin(t*37)>-.2))
    on=max(on,ez((t-tn-.7)/.6))
    e0=ez((t-t2+.1)/.5); z*=lp(1.42,1,e0)
    with g.at(960,900+sk,0,z):
        g.c.translate(-lp(625,960,e0),-900)
        shop(g,480,900,600,on,t=t)
        if t<tn+1: person(g,150+0,960,330,(232,120,60),0,(96,58,34),la=30,ra=lp(20,150,ez((t-tq)/.3))-130*ez((t-t2)/.3),t=t)
        dy=_drop(t,t2)
        if dy is not None:
            shop(g,1400,900+dy,600,1,t=t,seed=3); _dust(g,1400,900,t-t2-.2,600)
            u=ob((t-tn)/.5)
            if u>0:  # seta de neon no telhado apontando para a primeira
                with g.at(1130,330,0,u):
                    p=.5+.5*math.sin(t*10); pts=[(-300,0),(-190,-95),(-190,-44),(230,-44),(230,44),(-190,44),(-190,95)]
                    g.line(150,40,190,130,STEEL,12); g.line(-0,40,150,130,STEEL,0.1); g.poly(pts,RED); g.poly(pts,mx(SUN,WHITE,p),1,10); g.text('ALSO HERE',14,4,60,WHITE,'bu',maxw=390)
                    for k in range(8): g.circ(-170+k*54,-62,8,mx((120,80,30),(255,244,180),(k+int(t*8))%2)); g.circ(-170+k*54,62,8,mx((255,244,180),(120,80,30),(k+int(t*8))%2))
        for k in range(8):  # gente passa, ve a seta e vai para a primeira
            x=2050-(t-tp-k*.28)*(330)
            if t>tp-.2 and 640<x<2050 : _guy(g,k+20,x,1010,270,t,1,-1)
            elif t>tp and x<=640: 
                x2=max(x,640-(k+1)*4); q=cl((640-x)/200)
                if q<1:
                    with g.al(1-q): _guy(g,k+20,640,lp(1010,930,q),270-40*q,t,1,-1)
        for k,(x,tt) in enumerate(((-400,ta),(2280,ta2))):
            dy=_drop(t,tt,.45)
            if dy is not None: shop(g,x,900+dy,600,1,t=t,seed=k+5); _dust(g,x,900,t-tt-.18,600)
    if tq<t<t2+.35:  # placa FECHADO? nunca chega a ser pendurada
        q=(t-t2)/.35 if t>t2 else 0; u=ob((t-tq)/.4)
        with g.at(1020-q*q*200,570+(1-u)*-500-q*300,math.sin(t*5)*5-q*200):
            g.line(-150,-90,0,-190,STEEL,6); g.line(150,-90,0,-190,STEEL,6); g.rect(-250,-95,500,190,CREAM,18); g.rect(-250,-95,500,190,RED,18,1,12); g.text('CLOSE IT?',0,0,78,RED,'bu',maxw=440)
    if t2<t<tz+.3: big(g,'No. 2',1290,250,110,SUN,(t-t2-.35)/.4,st=6) if t<tn-.1 else None
    if t>tr: big(g,'PROBLEM?',960,190,120,(255,120,96),(t-tr)/.35,st=6); big(g,'ONE MORE SHOP.',960,360,150,SUN,(t-ta-.1)/.35,st=8,maxw=1600)
    elif t>th: g.hand('remember this move',960,150,120,SUN,(t-th)/.7,'m')
def s_goal(g,t,d,A):
    t3=A('thirty-two')-.2; ty=A('ten')-.1; ta=A('After')-.2; t16=A('sixteen'); tf=A('faster')-.5; ts=A('franchising')-.25
    bg(g,_b_paper); u=ez((t+.6)/1.3); y1,y2=440,740; P=[(170+k*104,y1) for k in range(16)]+[(1730-k*104,y2) for k in range(16)]
    q=skia.Path(); q.moveTo(170,y1); q.lineTo(1730,y1); q.cubicTo(1870,y1,1870,y2,1730,y2); q.lineTo(170,y2); m=skia.PathMeasure(q,False); L=m.getLength()
    def seg(f,c,w):
        s=skia.Path(); m.getSegment(0,L*cl(f),s,True); g.c.drawPath(s,g.p(c,1,w))
    # ramais que brotam quando a chave vira
    if t>ts+.15:
        r=random.Random(8); cs=[SUN,BURN,(70,140,200),(150,100,180),(90,180,110)]
        for k in range(26):
            x,y=P[k%16]; s=-1 if k%2 else 1; y=y1 if k<16 else y2; v=eo((t-ts-.15-r.random()*.25)/.55); X=x+r.choice((-1,1))*r.uniform(60,190); Y=y+s*r.uniform(70,125); c=cs[k%5]; pts=[(x,y),(X,Y),(X+(X-x)*1.2,Y),(X+(X-x)*1.2,Y+s*70)]
            q2=skia.Path(); q2.moveTo(*pts[0]); [q2.lineTo(*p) for p in pts[1:]]; m2=skia.PathMeasure(q2,False); s2=skia.Path(); m2.getSegment(0,m2.getLength()*v,s2,True); g.c.drawPath(s2,g.p(WHITE,.9,22)); g.c.drawPath(s2,g.p(c,1,14))
            for f in (.33,.62,.95):
                if v>f: pp,_=m2.getPosTan(m2.getLength()*f); g.circ(pp.x(),pp.y(),14,INK); g.circ(pp.x(),pp.y(),9,WHITE)
    seg(u,WHITE,34); seg(u,(170,176,186),22); f=ez((t-ta)/max(.1,t16-ta)); n=int(f*16+.001) if t>ta else 0; sg=.0 if t<ta else (1560*f)/L
    if t>.5 and t<ta: n=1
    seg(sg,FOREST,24)
    for k,(x,y) in enumerate(P):
        a=ob((t+.3-k*.03)/.3); on=1. if (k<n) else 0.
        if t>ts+.1: on=max(on,cl((t-ts-.1-k*.012)/.15))
        if a>0:
            with g.at(x,y,0,a*(1.25 if on else 1)): station_dot(g,0,0,20,on,SUN if k<16 or t>ts else SUN); 
            if on: _ms(g,x,y+2,34)
    hx=170+1560*f; subtrain(g,hx if t>ta else 170,y1-26,230,t,1 if ta<t<t16 else .2,.6)
    yr=1965+int(8*f+.01) 
    big(g,'GOAL: 32 SHOPS',90+470,120,96,FOREST,(t-t3)/.35,sh=0,maxw=940)
    if t>ty: g.hand('in 10 years',1110,130,100,BURN,(t-ty)/.5)
    if t>ta: pill(g,1700,120,str(yr),86,INK,SUN,f='bu')
    if t>t16-.15 and t<tf+.1: big(g,'16',960-150,590,190,FOREST,(t-t16+.15)/.35,sh=0); g.hand('only half',940,600,120,RED,(t-t16-.05)/.4)
    if t<tf+.25:  # regua dos dez anos: enche ate o oitavo
        a=1-ez((t-tf)/.25); yq=8*f if t>ta else 0; s0=ez((t-t3+.1)/.8)
        with g.al(a):
            g.rect(300,920,1320*s0,30,(206,200,182),15); g.rect(300,920,max(1,132*yq),30,BURN,15)
            for k in range(11):
                if s0>=k/10: g.circ(300+k*132,935,22,INK); g.circ(300+k*132,935,14,BURN if k<=yq and t>ta else CREAM); g.text("'"+str(65+k),300+k*132,995,44,INK,'b')
    if t>tf:
        v=ob((t-tf)/.4); s=ez((t-ts)/.18)
        with g.at(960,930,0,v):
            g.rect(-470,-92,940,190,INK,30); g.rect(-470,-92,940,190,SUN,30,1,8); g.text('FRANCHISE',-440+30,4,92,mx((120,126,150),WHITE,s),'bu','l',maxw=560)
            g.rect(205,-50,220,104,mx((90,94,112),LIME,s),52); g.circ(lp(257,373,s),2,44,WHITE)
        if t>ts+.1: q=t-ts-.1; g.circ(960+315,930,q*2600,SUN,.5*(1-cl(q/.5)),30)
def _b_deal(g): _b_day(g,(130,204,226),(240,244,220),800)
def _cutA(g,t,d,A):
    bg(g,_b_deal); tp=A('pay')-.2; to=A('open')-.1; tr=A('run')-.1; th=A('Headquarters')-.1; tt=A('take')-.1
    X=(250,680,1110); hq(g,1620,800,560,t,'happy' if t>tt else None)
    if t>tt-.2:
        u=ez((t-tt+.2)/.5); mapline(g,[(90,985),(1620,985)],FOREST,26,u); mapline(g,[(1620,985),(1620,810)],FOREST,26,ez((t-tt-.2)/.3))
    for k,x in enumerate(X):
        on=ez((t-to-k*.22)/.25); v=ob((t+.35-k*.14)/.4); 
        with g.at(x,800,0,max(v,.01)): shop(g,0,0,360,on,t=t,seed=k)
        ax=x+75; lk=lp(-240,ax,eo((t+.35-k*.1)/.8)); _apr(g,lk,935,300,k,t,walk=1-cl((t+.35-k*.1)/.8),la=20,ra=88*ez((t-tp)/.25)*(1-ez((t-to-.6)/.3))+20 if t<tr else 60+math.sin(t*8+k)*40,body=_PAL[k*2])
        q=(t-tp-.1-k*.16)/.75
        if 0<q<1: bill(g,lp(ax+110,1620,ez(q)),lp(720,560,ez(q))-math.sin(q*math.pi)*260,150,q*380,'$$$')
        if t>tt:
            for j in range(4):
                f=((t-tt)*.55-j*.25)%1 if (t-tt)*.55>j*.25 else -1
                if f>=0: coin(g,lp(x,1620,f),985,30,'8%' if 0 else '¢',1,GOLD)
        g.circ(x,985,18,INK) if t>tt else None; g.circ(x,985,11,WHITE) if t>tt else None
    if t>tt: big(g,"HQ'S CUT",1620,78,60,SUN,(t-tt)/.3,st=6,maxw=480)
def _cutB(g,t,d,A):
    t8=A('eight')-.1; tn=A('Not')-.1; tx=A('profit')-.2; te=A('Eight',1)-.2; ts=A('sales')-.25; tc=A('If')-.2; tm=A('terrible')-.15; tg=A('got')-.2; tl=A('eight',3)-.15; t0=4.0; P=1.15; C0=850
    te=ts-.1
    bg(g,_b_shopwall); k0=ez((t-tc)/.8)
    g.rect(120,110,330,250,(120,92,72),12); g.grad(136,126,298,218,mx((140,206,230),(40,48,72),k0),mx((226,240,226),(74,84,110),k0)); 
    if k0>0:
        with g.clip(g.path([(136,126),(434,126),(434,344),(136,344)])): _rain(g,t,130,.8*k0)
        if tm<t<tm+.14 or tm+.25<t<tm+.32: g.rect(136,126,298,218,WHITE,0,.9)
    else: g.circ(370,190,34,SUN)
    g.rect(278,110,14,250,(120,92,72)); hq(g,1690,1000,600,t,'happy')
    # esteira e trilho
    g.rect(330,640,640,30,SLATE,15); [g.circ(360+k*83,655,10,STEEL) for k in range(8)]
    g.rect(C0+128,622,1370-C0-90,12,STEEL,6); g.rect(1318,622,12,60,STEEL,6)
    # caixa registradora + dono
    low=t>tm; _apr(g,150,1000,520,2,t,la=20,ra=60+math.sin(t*7)*(14 if not low else 3))
    g.grad(210,720,300,280,(214,74,62),(160,40,44),18); g.poly([(230,720),(260,560),(470,560),(490,720)],(190,54,52)); g.rect(276,580,180,70,(20,40,34),8); g.text('$1.00',366,616,48,LIME,'mono' if 0 else 'b'); [g.rect(270+i*62,740+j*46,46,32,CREAM,6) for i in range(3) for j in range(3)]; g.rect(230,900,260,60,(120,28,34),8); g.rect(330,920,60,14,STEEL,6)
    # potes
    ko=max(0,int((t-t0)/P)); base=24+int((t-t0-P*.7)/P*4) if t<tc else lp(24+int((tc-t0-P*.7)/P*4),0,ez((t-tm+.2)/2.0)); nh=6+max(0,int((t-t0-P*.95)/P*4))
    _jar(g,760,1000,260,290,base,48,'OWNER',GOLD,'$',FOREST if base>=1 else RED,1); _jar(g,1330,1000,230,290,nh,48,'HQ',GOLD,'¢',FOREST,2)
    if t>tm and base>0:  # o pote do dono se esvazia para pagar contas
        for k in range(5): q=((t*1.5+k/5)%1); coin(g,760+lp(0,-170 if k%2 else 170,q),700-math.sin(q*math.pi)*90+q*300,20,'$',math.cos(t*9+k),GOLD)
    if t>tm:
        for k,(s,x) in enumerate((('RENT',560),('FOOD',960),('CREW',560))):
            u=ob((t-tm-.2-k*.35)/.3)
            if u>0:
                with g.at(x,770+(k==2)*110,(-5,5,4)[k],u): g.rect(-72,-40,144,80,CREAM,8); g.rect(-72,-40,144,80,RED,8,1,5); g.text(s,0,0,42,RED,'b')
    if t>tm+1.7:
        q=t-tm-1.7; x=760+math.sin(q*5)*60; y=690-q*24
        with g.at(x,y): f=abs(math.sin(t*22)); g.oval(-26*f,-14,26*f,22,(150,140,130)); g.oval(0,-14,26*f,22,(150,140,130)); g.line(0,-10,0,12,INK,6)
    # notas de $1: passam pela lamina
    bw=300; bh=bw*.44
    for k in range(-2,14):
        q=(t-t0-k*P)/P
        if q<-.1 or q>2.2 or t0+k*P<t0-3: continue
        xc=lp(420,C0-20,ez(q/.55)); yb=568
        if q<.62: bill(g,xc,yb,bw,0,'$1')
        else:
            s=(q-.62)
            yy=yb+max(0,s-.05)**2*2600
            with g.at(xc-s*160,yy,-s*60,1-.5*cl(s*1.8)):
                if yy<800:
                    with g.clip(g.path([(-bw/2-4,-bh),(bw*.42,-bh),(bw*.42,bh),(-bw/2-4,bh)])): bill(g,0,0,bw,0,'$1')
            f=ez(s/.55); sx=lp(xc+bw*.46,1324,f); sy=yb+(max(0,s-.55)**2*3400)
            if s<.9 and sy<760: g.rect(sx-12,sy-bh/2,24,bh,(150,196,150)); g.rect(sx-12,sy-bh/2,24,bh,SUN,0,1,5); coin(g,sx,sy-bh/2-46,42,'8¢',1,SUN)
    q=((t-t0)/P)%1; dn=max(0,1-abs(q-.6)/.09) if t>t0 else 0; g.rect(C0+92,420,12,232,DST); g.rect(C0+122,420,12,232,DST); g.rect(C0+82,400,62,30,INK,6); g.poly([(C0+97,440+dn*110),(C0+129,440+dn*110),(C0+129,500+dn*130),(C0+97,480+dn*130)],STEEL)
    # manchete
    if t<tc+.1:
        if t<tn: big(g,'8%',960,190,250,FOREST,(t-t8)/.35,sh=0)
        else:
            e=ez((t-tn)/.3); big(g,'8%',lp(960,700,e),190,lp(250,200,e),FOREST,1,sh=0)
            if t<te: 
                if t>tn+.1: g.text('OF PROFIT',900,196,96,INK,'bu','l',a=cl((t-tn-.1)*6),maxw=560); _strike(g,885,1465,196,(t-tx)/.25,20)
            else: g.text('OF SALES',900,196,110,(20,120,80) if t>ts else INK,'bu','l',a=cl((t-te)*6),maxw=560); g.curve([(900,276),(1180,262),(1460,276)],SUN,14,1,(t-ts)/.3)
    else:
        if t<tg+.1: 
            with g.at(960,190,math.sin(t*3)*1.5,ob((t-tm)/.4) if t>tm else .01): g.rect(-360,-90,720,180,INK,20); g.text('TERRIBLE MONTH',0,2,74,(255,120,96),'bu',maxw=650)
        else: big(g,'STILL 8¢',960,150,140,FOREST,(t-tg)/.35,sh=0); g.text('OF EVERY $1',960,280,84,INK,'bu',a=ez((t-A('every')+.1)/.2))
def s_cut(g,t,d,A):
    tb=A('For')-.35; _slide(g,(t-tb)/.45,lambda:_cutA(g,t,d,A),lambda:_cutB(g,t,d,A))
# ---------- C2 ----------
def _burger(g,x,y,w,rot=0,face=None,t=0,sc=1.):
    """hamburguer generico (qualquer rival); y = centro"""
    with g.at(x,y,rot,sc):
        g.rect(-w*.46,w*.16,w*.92,w*.2,CRUST,w*.08); g.rect(-w*.5,w*.03,w,w*.15,(110,60,44),w*.06); g.poly([(-w*.48,-w*.02),(w*.48,-w*.02),(w*.3,w*.12),(w*.1,-w*.0),(-w*.12,w*.12),(-w*.3,0)],CHE); g.rect(-w*.5,-w*.07,w,w*.07,LETT,w*.03)
        q=skia.Path(); q.moveTo(-w*.48,-w*.07); q.cubicTo(-w*.48,-w*.5,w*.48,-w*.5,w*.48,-w*.07); q.close(); g.c.drawPath(q,g.p(BREAD)); [g.oval(-w*.28+k*w*.13,-w*.27-(k%2)*w*.05,w*.06,w*.035,CREAM) for k in range(5)]
        if face: eyes(g,0,-w*.2,w*.07,face,t)
def _brick(g,x,y,w,h):
    g.rect(x-w/2+4,y-h+5,w,h,(0,0,0),5,.2); g.rect(x-w/2,y-h,w,h,(126,184,130),5); g.rect(x-w/2,y-h,w,h,(60,116,76),5,1,3); [g.rect(x-w/2+6,y-h+h*f,w-12,2,(60,116,76),0,.5) for f in (.3,.55,.8)]; g.rect(x-w*.12,y-h,w*.24,h,CREAM)
def _scaff(g,x,y,w,h,u,t):
    if u<=0: return
    c=(214,150,70); hh=h*u
    for k in range(4): xx=x-w/2+k*w/3; g.line(xx,y,xx,y-hh,c,9)
    for j in range(int(hh/110)+1): g.line(x-w/2-16,y-j*110,x+w/2+16,y-j*110,(170,110,50),9)
def _rival(g,x,y,w,t):
    """restaurante grande generico de comida rapida"""
    h=w*.62; g.rect(x-w/2,y-h,w,h,(236,214,180),8); g.poly([(x-w*.55,y-h),(x-w*.46,y-h*1.26),(x+w*.46,y-h*1.26),(x+w*.55,y-h)],(150,70,56)); [g.line(x-w*.46+k*w*.115,y-h*1.24,x-w*.52+k*w*.13,y-h*1.02,(120,50,42),4) for k in range(9)]
    for k in range(3): g.grad(x-w*.45+k*w*.2,y-h*.66,w*.17,h*.42,(255,236,170),(255,206,120),5); g.rect(x-w*.45+k*w*.2,y-h*.66,w*.17,h*.42,(90,60,50),5,1,6)
    g.grad(x+w*.2,y-h*.72,w*.24,h*.72,(255,230,160),(250,200,120),4); g.rect(x+w*.2,y-h*.72,w*.24,h*.72,(90,60,50),4,1,7); g.line(x+w*.32,y-h*.72,x+w*.32,y,(90,60,50),6)
    g.rect(x-w*.2,y-h*1.62,w*.4,h*.32,(110,70,130),12); g.text('TACOS',x,y-h*1.46,w*.085,CREAM,'bu',maxw=w*.34); g.line(x-w*.12,y-h*1.3,x-w*.12,y-h*1.24,STEEL,8); g.line(x+w*.12,y-h*1.3,x+w*.12,y-h*1.24,STEEL,8)
def _build(g,x,y,w,h,u,t,fn):
    """predio sobe de baixo para cima dentro do andaime"""
    if u<=0: return
    if u<1: _scaff(g,x,y,w+40,h+40,min(1,u*2.2),t)
    with g.clip(g.path([(x-w,y+4),(x+w,y+4),(x+w,y-h*u),(x-w,y-h*u)])): fn()
    if u<1: g.line(x-w/2-20,y-h*u,x+w/2+20,y-h*u,SUN,6); [ _guy(g,k+3,x+(k-.5)*w*.5,y-h*u,120,t,0,body=(240,130,40),hat='cap',ra=90+math.sin(t*16+k)*50) for k in range(2)]
def _b_site(g): _b_day(g,(255,206,140),(255,240,206),800)
def s_cheap(g,t,d,A):
    t1=A('A')-.35; t98=A('1998')-.1; th=A('hundred')-.15; tt=A('Taco')-.35; tm=A('million')-.1; tk=A('took')-.2
    bg(g,_b_site); g.rect(0,800,W,280,(196,170,136)); g.rect(0,800,W,10,(160,130,98)); r=random.Random(4); [g.oval(r.uniform(0,W),r.uniform(820,1060),30,9,(170,140,106)) for _ in range(40)]
    e=ez((t-tt+.35)/.7); dx=0
    with _cam(g,lp(560,960,e),lp(610,540,e),lp(1.35,1,e)):
        _build(g,390,800,460,400,ez((t-t1)/1.7),t,lambda:shop(g,390,800,460,ez((t-1.6)/.3),t=t))
        for k,s in enumerate(('OVEN','COUNTER','BREAD','CHAIRS')):  # so isso: quatro caixas e a loja esta pronta
            x=-150+(t-2.0-k*.62)*520; q=cl((x-440)/70)
            if x>-200 and q<1:
                with g.al(1-q): _guy(g,k+40,x-75,880-50*q,210,t,1,ra=88,body=(240,130,40),hat='cap'); g.rect(x-20,880-50*q-170,170,110,(200,150,96),6); g.rect(x-20,880-50*q-128,170,14,(170,120,70)); g.text(s,x+65,880-50*q-92,34,INK,'b',maxw=150)
        if t>th:
            y=_drop(t,th,.45,700); _brick(g,730,800+y,150,48); _dust(g,730,800,t-th-.17,150)
        u=(t-th-.05)/.35; 
        if u>0: tag(g,480,910,'~$100,000',78,-2,SUN,INK,ob(u))
        if t>tt-.1: _build(g,1190,800,540,560,ez((t-tt)/1.1),t,lambda:_rival(g,1190,800,540,t))
        for k in range(10):
            y=_drop(t,tk+k*.085,.3,900)
            if y is not None: _brick(g,1660,800-k*48+y,150,48)
        if t>tm: tag(g,1400,910,'~$1 MILLION',96,1,RED,WHITE,ob((t-tm)/.35))
        pill(g,390,1015,'A SUBWAY',44,INK,a=cl((t-.3)*4)*(1 if e>0 else 0)*e); 
        if t>tt+.1: pill(g,1190,1015,'A TACO BELL',44,INK,a=cl((t-tt-.1)*5))
    if t>t98: 
        u=ob((t-t98)/.4)
        with g.at(lp(1480,330,e),lp(330,170,e),lp(4,-3,e),max(u*lp(1.25,.8,e),.01)):
            paper(g,0,0,520,230); g.text('FORTUNE MAGAZINE',0,-66,40,INK,'s',maxw=460); g.rect(-230,-34,460,4,INK); g.text('1998',0,42,120,BURN,'bu')
def _agent(g,x,y,h,t,k=0,**kw):
    a=dict(body=[(60,70,100),(120,60,70),(50,90,80),(90,70,120)][k%4],tie=[SUN,BURN,LIME,CREAM][k%4],skin=k%4,la=22,ra=22,t=t+k); a.update(kw); person(g,x,y,h,**a)
    s=a.get('flip',1); g.rect(x-s*h*.34-h*.07,y-h*.44,h*.16,h*.12,(120,76,46),4); g.rect(x-s*h*.34-h*.03,y-h*.47,h*.08,h*.03,(80,50,30),3,1,3)
def _pinshop(g,x,y,s,u,col=FOREST):
    if u<=0: return
    with g.at(x,y-(1-bnc(u))*260,0,s): g.oval(-22,-6,44,14,(0,0,0),.25*cl(u)); g.poly([(-26,-46),(26,-46),(0,2)],col); g.circ(0,-64,42,col); g.circ(0,-64,33,CREAM); _ms(g,0,-60,54)
def s_agents(g,t,d,A):
    t2=A('two')-.2; tn=A('new')-.4; tq=A('quotas')-.25; tm=A('match')-.2; tr=A('rival')-.1; td=A("McDonald's")-.1; tp=A('trade')-.5; tk=A('agents',1)-.1; th=A('third')-.1; tro=A('royalties')-.1
    def one():
        bg(g,_b_map); r=random.Random(12); P=[(130+i*166+(j%2)*60+r.uniform(-24,24),470+j*170+r.uniform(-22,22)) for j in range(4) for i in range(11)]
        for k,(x,y) in enumerate(P):
            u=(t-tn+.5-((k*17)%44)*.036)/.4
            if k%2: _pinshop(g,x,y,1.15,u)
            else:
                v=ob((t+.2-((k*13)%44)*.05)/.35)
                if v>0: 
                    with g.at(x+math.sin(t*.8+k)*26,y,0,v): _agent(g,0,0,170,t,k,walk=.6,flip=1 if math.cos(t*.8+k)>0 else -1,ra=22+60*cl(u))
        g.rect(300,60,1320,230,INK,34,.94); n=int(220*ez((t-.2)/max(.1,t2+.9-.2))); g.text('~'+str(n),700,176,190,SUN,'bu',maxw=600); g.text('REGIONAL',1010,132,72,WHITE,'bu','l'); g.text('AGENTS',1010,218,72,WHITE,'bu','l')
    def two():
        bg(g,_b_shopwall); g.rect(400,56,1400,900,(120,84,56),24); g.rect(424,80,1352,852,DFOR,12); 
        g.text('QUOTA',1100-250*ez((t-tm-2.3)/.3),160,110,SUN,'bu'); g.rect(1096,250,8,660,WHITE,4,.3); g.text('BIGGEST RIVAL' if t<td else "McDONALD'S",765,286,54,WHITE,'b'); g.text('YOUR SHOPS',1440,286,54,WHITE,'b')
        for k in range(8):
            x0=580+(k%2)*370; y=420+(k//2)*142; u=ob((t-tq-.35-k*.13)/.3)
            if u>0: _burger(g,x0,y,130,0,'happy' if t>td else None,t+k,u*(1+.12*math.exp(-abs(t-td-k*.05)*9)))
            v=(t-tm-.1-k*.27)/.3; X=1260+(k%2)*360
            if u>0: g.rect(X-85,y-50,170,96,WHITE,14,.10); g.rect(X-85,y-50,170,96,WHITE,14,.35,3)
            if v>0: 
                with g.at(X,y+52,0,cl(ob(v),.01,1.2)): shop(g,0,0,146,1,t=t)
        k=int(cl((t-tm-.1)/.27,0,8)); f=k/8; g.rect(1700,340,44,560,WHITE,22,.15); g.rect(1700,340+560*(1-f),44,max(2,560*f),LIME if f>=1 else SUN,22)
        if f>=1: stamp(g,1390,162,'MATCHED',72,(t-tm-2.4)/.25,(40,150,80),-4)
        _agent(g,200,1010,600,t,0,ra=lp(60,115,.5+.5*math.sin(t*3)) if t<td+.6 else 30); a=_hp(200,1010,600,1,lp(60,115,.5+.5*math.sin(t*3))); 
        if t<td+.6: g.line(a[0],a[1],a[0]+110,a[1]-60,(200,160,110),9)
    def three():
        g.grad(0,0,W,H,(16,96,72),(6,40,36)); rays(g,960,560,LIME,.05,t); hq(g,1600,1000,640,t,'happy'); u=ob((t-tp-.35)/.5); q=ez((t-th)/.6); R=250; cx,cy=940,560
        ax=lp(-200,330,eo((t-tk+.9)/.7)); _agent(g,ax,1000,560,t,2,ra=lp(24,88,ez((t-th+.3)/.3)),walk=1-cl((t-tk+.9)/.7)); 
        for k in range(3):
            a0=-30+k*120 if 0 else 120+k*120; am=math.radians(a0+60); ag=(k==0); s=q*(1. if ag else .16); ex,ey=(cx+math.cos(am)*0,cy)
            mxx=lp(cx,cx-230,ez((t-th)/.6)) if ag else lp(cx,cx+70,q); myy=cy
            with g.at(mxx,myy,0,max(u,.01)):
                if t<th-.1: g.c.scale(max(.04,abs(math.cos(min(t-tp,2.2)*math.pi*(1 if t-tp<2 else 1)))) if t-tp<2 else 1,1)
                p=skia.Path(); p.moveTo(0,0); p.arcTo(skia.Rect.MakeXYWH(-R,-R,2*R,2*R),a0,120,False); p.close(); g.c.save(); g.c.translate(10,14); g.c.drawPath(p,g.p((0,0,0),.3)); g.c.restore(); g.c.drawPath(p,g.p(LIME if ag and q>.05 else SUN)); g.c.save(); g.c.clipPath(p,True); g.circ(0,0,R*.9,(176,120,20),1,9); g.circ(0,0,R-5,(176,120,20),1,10); 
                if q<.05: g.text('8%',0,0,190,(150,96,10),'bu')
                g.c.restore()
                if ag and q>.6: g.text('1/3',math.cos(am)*R*.58,math.sin(am)*R*.58,92,DFOR,'bu')
        if q>.6: g.text('2/3',cx+70+R*.38,cy,110,(150,96,10),'bu')
        g.text('ROYALTIES',cx,900,72,WHITE,'bu',a=cl((t-tp-.6)*3)); 
        with g.at(960,130,-1.5,max(.01,ob((t-tp-.4)/.4))): paper(g,0,0,760,140); g.text('REPORTED BY A TRADE PUBLICATION',0,-22,38,INK,'s',maxw=690); lines(g,-330,16,660,2,24,h=9)
        if t>th: pill(g,330,1035,'THE AGENT',44,SUN,INK,a=cl((t-th)*4)); pill(g,1600,1035,'HEADQUARTERS',44,INK,a=cl((t-th)*4))
    if t<tq+.3: _slide(g,(t-tq+.15)/.45,one,two)
    else: _slide(g,(t-tp)/.45,two,three)
def _b_hood(g):
    g.rect(0,0,W,H,(166,206,140)); r=random.Random(14)
    for x in (30,340,650,960,1270,1580,1850):
        for j in range(3):
            y=[-40,150,340][j]; 
            for q in range(2):
                X=x-120+q*140; Y=y+20; c=[(206,96,80),(224,160,90),(130,150,176),(190,120,100)][r.randrange(4)]; g.rect(X,Y,112,92,mx(c,(0,0,0),.25),5); g.rect(X,Y,112,46,c,5); g.rect(X+20,Y+10,18,18,(90,60,50),2); g.circ(X+124,Y+96,16,(90,160,84))
    for x in (185,495,805,1115,1425,1735): g.rect(x-22,0,44,H,(120,124,134)); [g.rect(x-2,k*50,4,26,CREAM,0,.7) for k in range(22)]
    for y in (118,308,): g.rect(0,y-20,W,40,(120,124,134)); [g.rect(k*50,y-2,26,4,CREAM,0,.7) for k in range(39)]
    g.rect(0,520,W,340,(222,214,196)); g.rect(0,860,W,220,(100,104,116)); g.rect(0,852,W,14,(240,236,226)); [g.rect(k*130,976,70,10,SUN,3) for k in range(16)]
def s_block(g,t,d,A):
    tc=A('contract')-.3; tn=A('no')-.15; tt=A('territory')-.1; ta=A('new')-.05; tb=A('blocks')-.35; tk=A('take')-.15; hit=ta+.2; sk=math.sin((t-hit)*70)*12*math.exp(-(t-hit)*8) if t>hit else 0
    e=ez((t-tt-.35)/.7)
    with _cam(g,lp(742,960,e),lp(640,540,e)+sk,lp(1.3,1,e)):
        bg(g,_b_hood); X1,X2=460,1440; dim=ez((t-tk)/.8)
        # territorio que nao existe
        if t<ta:
            u=ez((t-.2)/.9); q=ez((t-tn)/.7); 
            for k in range(28):
                a=k*2*math.pi/28+t*.1; 
                if k/28<u and q<1: 
                    R=350+q*160*((k*7)%5+1)/3; x,y=X1+math.cos(a)*R*1.12,640+math.sin(a)*R*.72+q*q*200
                    with g.at(x,y,math.degrees(math.atan2(math.cos(a)*.72,-math.sin(a)*1.12))+q*200),g.al(1-q): g.rect(-30,-9,60,18,FOREST,9); g.rect(-24,-4,48,8,LIME,4)
        shop(g,X1,860,430,1-.55*dim,t=t)
        dy=_drop(t,ta,.5)
        if dy is not None: shop(g,X2,860+dy,430,1,t=t,seed=3); _dust(g,X2,860,t-ta-.2,430)
        if t>tb: 
            u=ez((t-tb)/.4); g.line(X1+235,440,lp(X1+235,X2-235,u),440,INK,10); g.line(X1+235,410,X1+235,470,INK,10)
            if u>.95: g.line(X2-235,410,X2-235,470,INK,10)
            pill(g,950,440,'A FEW BLOCKS',52,INK,SUN,a=ez((t-tb-.15)/.25))
        # clientes: todos vem da direita rumo a loja 1; depois a nova fica com metade
        V=230; dr=X1+128; dr2=X2+128
        for k in range(26):
            x=2100-((t+4)*V+k*0) + k*150-300; s=2100-x
            x=2250+k*150-(t+7.2)*V
            if x>2050 or x<dr-60: continue
            pas=t-(x-dr2)/-V if x<dr2 else -1    # instante em que passou pela loja nova
            tp_=t-(dr2-x)/V if x<dr2 else 0
            if x<dr2 and tp_>ta+.5 and (k%3!=0):
                q=(dr2-x)/90
                if q<1:
                    with g.al(1-q): _guy(g,k,dr2,lp(1010,880,q),lp(230,200,q),t,1,-1)
                continue
            q=cl((dr-x)/60)
            with g.al(1-q): _guy(g,k,max(x,dr),lp(1010,880,q),230-30*q,t,1,-1)
        if t>ta+.6: pill(g,X2,455,'NEW',52,SUN,INK,a=cl((t-ta-.6)*4))
        lk=ez((t-tk)/.3); _apr(g,170,1010,330,1,t,la=20,ra=lp(24,120,lk),flip=1)
        pill(g,X1-40,470,'YOURS',52,FOREST,a=cl((t-.3)*4)*(1-ez((t-tb)/.2)))
        if t>tk: 
            with g.at(X1,425,0,ob((t-tk)/.35)): g.text('FEWER',0,-4,80,RED,'bu',st=7,sc=WHITE)
        if tc<t<ta+.1:
            u=ob((t-tc)/.4); q=ez((t-ta+.4)/.4)
            with g.at(1030+q*900,560-0*u,4+q*30,max(u,.01)*.95):
                paper(g,0,0,440,520); g.text('CONTRACT',0,-200,56,INK,'s'); g.rect(-180,-160,360,5,INK); lines(g,-180,-130,360,3,34,h=12); g.text('PROTECTED',0,0,46,INK,'b'); g.text('TERRITORY:',0,52,46,INK,'b'); stamp(g,0,158,'NONE',76,(t-tn)/.22)
def s_mathhq(g,t,d,A):
    t10=A('ten')-.1; th=A('Headquarters')-.1; t8=A('eight')-.1; ts=A('second')-.1; tn=A('nearby')-.1; tdp=A('drop')-.1; t7=A('seven')-.1; tw=A('new')-.1; t6=A('six')-.2; th2=A('Headquarters',1)-.1; t1=A('thousand',2)-.4; t40=A('forty'); tm=A('More')-.1; tl=A('And',0)-.1; t3=A('three')-.15; tl=A('lost')-.5
    bg(g,_b_math); X=(345,930,1580); G0=560; base=990
    dim=.6*ez((t-tl)/.6); shop(g,X[0],G0,400,1-dim,t=t)
    dy=_drop(t,ts,.5)
    if dy is not None: shop(g,X[1],G0+dy,400,1,t=t,seed=4); _dust(g,X[1],G0,t-ts-.2,400)
    elif t>.1: g.rect(X[1]-200,G0-328,400,328,WHITE,10,.10); g.rect(X[1]-200,G0-328,400,328,WHITE,10,.30,4); g.text('?',X[1],G0-160,150,WHITE,'bu',a=.3)
    hq(g,X[2],G0,400+26*ez((t-t1)/.8),t,'happy' if t>t8 else 'x')
    _apr(g,X[0]-255,G0+8,250,1,t,la=20,ra=22 if t<tl else 22,face=True); 
    if t>tl: g.curve([(X[0]-262,G0-200),(X[0]-254,G0-208),(X[0]-246,G0-200)],INK,5); g.circ(X[0]-222,G0-224+((t-tl)*40)%36,6,(110,180,230))
    def row(k): return base-k*36
    def pos(c,k): return (X[c]-185,row(k))
    # 1 maco = $1.000
    BW=150; mv=3
    for k in range(10):
        a=ob((t-t10-k*.06)/.25)
        if a<=0: continue
        x,y=pos(0,k)
        if k<7: _brick(g,x,y-(1-a)*200,BW,32)
        else:
            j=k-7; q=ez((t-tdp-.05-j*.13)/.55)
            if q>0: g.rect(x-BW/2,y-32,BW,32,RED,5,.5+.4*(t>tl)*math.sin(t*8)**2,3)
            x2,y2=pos(1,j); _brick(g,lp(x,x2,q),lp(y,y2,q)-math.sin(q*math.pi)*190-(1-a)*200,BW,32)
    for k in range(3,6):
        a=ob((t-tw-.05-(k-3)*.12)/.3)
        if a>0: x,y=pos(1,k); _brick(g,x,y-(1-a)*300,BW,32)
    # moedas de $100 voam para a matriz
    def cpos(k): return X[2]-240+(k//5)*74,base-22-(k%5)*34
    nc=0
    for k in range(11):
        t0=(th+.05+k*.07) if k<8 else (th2+.25+(k-8)*.16); sx=X[0]-185 if k<9 else X[1]-185; q=ez((t-t0)/.55); x,y=cpos(k)
        if k==10: t0+=.05
        if q>0:
            f=.4 if k==10 else 1; xx,yy=lp(sx,x,q),lp(760,y,q)-math.sin(q*math.pi)*170
            if k==10: 
                with g.clip(g.path([(xx-40,yy+36),(xx+40,yy+36),(xx+40,yy+36-72*f),(xx-40,yy+36-72*f)])): coin(g,xx,yy,34,'$100',1,SUN)
            else: coin(g,xx,yy,34,'$100',1,SUN)
    def num(s,x,y,z,c,tt): big(g,s,x,y,z,c,(t-tt)/.3,sh=5,st=6,maxw=310)
    y=800
    for k,s in enumerate(('YOUR STORE','THE NEW ONE','HEADQUARTERS')): pill(g,X[k]+(85,85,60)[k],650,s,38,(FOREST,BURN,NAVY)[k],WHITE,a=cl((t-.15-k*.3)*5) if k!=1 else cl((t-ts-.4)*5))
    if t>t10: 
        v=10000 if t<t7 else int(lp(10000,7000,ez((t-t7)/.4))); num(f'${v:,}',X[0]+85,y,84,WHITE if t<t7 else (255,150,120),t10); g.text('a week',X[0]+85,y+72,44,CREAM,'m',a=cl((t-t10)*3))
    if t>t6: num('$6,000',X[1]+85,y,84,WHITE,t6); g.text('a week',X[1]+85,y+72,44,CREAM,'m',a=cl((t-t6)*3))
    if t>t8: 
        v=800 if t<t1 else int(lp(800,1040,ez((t-t1)/max(.1,t40+.1-t1)))); num(f'${v:,}',X[2]+115,y,96,SUN,t8); g.text('a week',X[2]+115,y+72,44,CREAM,'m',a=cl((t-t8)*3))
    if t>tm: 
        u=ob((t-tm)/.35); b=math.sin(t*6)*8
        with g.at(X[2]+115,y+165+b,0,u*.8): g.poly([(0,-90),(70,-10),(30,-10),(30,70),(-30,70),(-30,-10),(-70,-10)],LIME)
        g.text('MORE',X[2]+90,y+170,60,LIME,'bu',a=cl(u)) if 0 else None
    if t>t3: 
        with g.at(X[0]+85,972,-3,ob((t-t3)/.35)): g.rect(-190,-62,380,124,RED,18); g.text('-$3,000',0,0,84,WHITE,'bu',maxw=340)
    with g.at(960,84): pill(g,0,0,'MADE-UP EXAMPLE',54,SUN,INK)
def _b_math(g):
    _b_day(g,(120,190,216),(226,240,222),560,0); g.grad(0,560,W,520,(26,74,64),(8,40,40)); g.rect(0,560,W,12,(226,222,212)); g.rect(610,600,4,440,WHITE,2,.18); g.rect(1270,600,4,440,WHITE,2,.18)
    for x,w in ((160,190),(745,190),(1412,250)): g.rect(x-w/2,994,w,10,(4,26,28),5)
def _globe(g,x,y,R,t,n):
    g.glow(x,y,R*1.5,(90,160,220),.45); g.circ(x,y,R,(36,96,150)); p=skia.Path(); p.addCircle(x,y,R)
    with g.clip(p):
        r=random.Random(9)
        for k in range(9):
            lon=(k*.75+t*.25)%(2*math.pi); la=r.uniform(-.8,.8); w=r.uniform(.25,.5)
            c=math.cos(lon); cx=x+math.sin(lon)*math.cos(la)*R
            if c>-.1: 
                s=max(.05,c); [g.oval(cx+dx*R*s-w*R*s*.6,y-la*R*.9+dy*R-w*R*.4,w*R*1.2*s,w*R*.8,(92,160,96)) for dx,dy in ((0,0),(.18,.12),(-.12,.2))]
        for k in range(130):
            lon=(r.uniform(0,6.283)+t*.25)%(2*math.pi); la=math.asin(r.uniform(-.9,.9)); c=math.cos(lon)
            if c>0 and k<n: X,Y=x+math.sin(lon)*math.cos(la)*R,y-math.sin(la)*R; g.circ(X,Y,5+4*c,SUN,.9)
        g.circ(x-R*.5,y-R*.5,R*.9,WHITE,.06); g.circ(x+R*.35,y+R*.2,R*1.25,(4,10,30),.35,R*.5)
def _hosp(g,x,y,w,on=1.,night=0.):
    """hospital; y = chao; largura w"""
    S=lambda c: mx(c,(30,36,66),.62*night); h=w*.34; 
    g.rect(x-w*.5,y-h*.62,w,h*.62,S((226,234,238)),8); g.rect(x-w*.17,y-h,w*.34,h,S((242,246,248)),8); g.rect(x-w*.5,y-h*.66,w*.33,h*.05,S((110,170,190))); g.rect(x+w*.17,y-h*.66,w*.33,h*.05,S((110,170,190))); g.rect(x-w*.18,y-h*1.03,w*.36,h*.05,S((110,170,190)))
    r=random.Random(3); wc=lambda: mx(S((130,180,204)),(255,226,140),night*(.95 if r.random()<.6 else .1))
    for i in range(6):
        for j in range(3):
            for s in (-1,1):
                if i<5: g.rect(x+s*(w*.21+i*w*.058)-(w*.034 if s<0 else 0),y-h*.56+j*h*.16,w*.034,h*.09,wc(),3)
    for i in range(5):
        for j in range(3): g.rect(x-w*.14+i*w*.06,y-h*.62+j*h*.14,w*.036,h*.085,wc(),3)
    g.rect(x-w*.055,y-h*.16,w*.11,h*.16,wc(),4); g.rect(x-w*.075,y-h*.2,w*.15,h*.045,S((60,110,160)),4)
    g.rect(x-w*.035,y-h*.94,w*.07,w*.07,(40,100,170),8); g.text('H',x,y-h*.94+w*.035,w*.05,WHITE,'bu'); 
def s_passmc(g,t,d,A):
    te=A('By')-.1; t10=A('2010')-.1; tn=A('nearly')-.1; tk=A('thousand')+.2; tm=A('A',0)-.1; tmo=A('more')-.2; tmc=A("McDonald's")-.2; tb=A('And')-.35; ts=A('secret')-.15; tc=A('came')-.35; tw=A('two')-.1; tho=A('hospital')-.2
    def race():
        bg(g,b_night,False); g.rect(0,840,W,240,(20,24,46)); _globe(g,960,470,390,t,int(20+t*16)); g.rect(0,0,W,H,(8,12,34),0,.25)
        ov=ez((t-tmo+.25)/.7); xs=lp(lp(-200,700,eo(t/2.2)),1330,ov)+math.sin(t*2)*18; xb=lp(lp(100,1000,eo(t/2)),960,ov)+math.sin(t*1.7+1)*18
        for y,c in ((560,FOREST),(900,(130,60,50))): g.rect(0,y,W,16,(170,178,190)); g.rect(0,y+16,W,30,c); [g.rect(((k*160-t*420)%2080)-80,y+22,70,18,WHITE,4,.25) for k in range(13)]
        subtrain(g,xs,560,560,t,1.4); 
        with g.at(xb,900+math.sin(t*20)*3): 
            for k in (-1,1): g.circ(k*90,-26,30,(30,32,42)); g.circ(k*90,-26,12,STEEL); g.line(k*90,-26,k*90+22*math.cos(t*14),-26+22*math.sin(t*14),STEEL,4)
            _burger(g,0,-126,290,0,'worry' if t>tmo else 'happy',t)
        if t>te: 
            with g.at(960,100,0,ob((t-te)/.4)): g.rect(-330,-62,660,124,CREAM,18); g.text('END OF 2010' if t>t10-.3 else 'WORLDWIDE',0,0,76,INK,'bu',maxw=600)
        def lab(x,y,n,s,c,u): 
            if u>0: big(g,f'{int(n*ez(u/1.6)):,}' if u<1.6 else f'{n:,}',x,y,120,c,u*2,st=8,maxw=560); g.text(s,x+0,y+88,44,WHITE,'m',a=cl(u*3))
        if t>tn: lab(330,220,33749,'SUBWAY',SUN,(t-tn)/.6)
        if t>tmc-.3: lab(330,650,32737,"McDONALD'S",(255,170,140),(t-tmc+.3)/.45)
        if t>tmo: 
            u=ob((t-tmo)/.35)
            with g.at(1600,240,0,u): g.text('+1,012',0,0,116,LIME,'bu',st=8)
    def hosp():
        q=t-tb; e=ez((t-tc)/.7); g.grad(0,0,W,H,(18,22,58),(50,40,90)); 
        if e<1: 
            with g.al(1-e): 
                rays(g,960,500,SUN,.12,t); g.glow(960,500,560,SUN,.4)
                s=1+.05*math.sin(t*6); u=ob((t-tb-.1)/.45); 
                with g.at(960,560,math.sin(t*13)*2.5,max(.01,u*s)): 
                    g.rect(-330,-190,660,380,(116,80,52),14); [g.rect(-330,-190+k*95,660,6,(80,52,34)) for k in range(4)]; g.rect(-330,-190,660,380,(66,42,28),14,1,16); g.rect(-60,-70,120,120,SUN,14); g.text('?',0,-8,110,INK,'bu'); [g.line(a*330,-190,a*330,190,(66,42,28),24) for a in (-1,1)]
                big(g,'SECRET WEAPON',960,200,130,SUN,(t-ts)/.35,st=8,maxw=1500); g.rect(0,900,W,180,(20,16,40))
        if e>0:
            with g.at(0,(1-e)*1100):
                bg(g,b_night); g.grad(0,850,W,230,(50,56,90),(24,28,54)); z=lp(1,1.12,ez((t-tw)/3)); 
                with _cam(g,960,620,z,0,80):
                    _hosp(g,960,900,1260,1,1.); 
                    for k,x in enumerate((230,1690)):
                        v=ob((t-tw-k*.28)/.35)
                        if v>0: 
                            g.glow(x,820,260,SUN,.4); 
                            with g.at(x,900,0,v): shop(g,0,0,190,1,t=t,seed=k)
                    gx=lp(-100,960,eo((t-A('guy')+.4)/1.2)); _apr(g,gx,985,260,0,t,walk=1-cl((t-A('guy')+.4)/1.2),la=20,ra=110+math.sin(t*9)*22 if t>A('guy')+.8 else 20)
                if t>tw: g.hand('two TINY stores',960,150,130,SUN,(t-tw)/.7,'m')
    _slide(g,(t-tb)/.45,race,hosp)
# ---------- C3 ----------
def _b_miami(g):
    _b_day(g,(110,204,220),(255,232,196),850)
    for x,h,l in ((40,690,1),(1880,720,-1)):
        g.curve([(x,860),(x+l*20,860-h*.5),(x+l*46,860-h)],(150,110,74),26); X,Y=x+l*46,860-h
        for a in (-160,-120,-60,-20,20,160): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); g.curve([(X,Y),(X+c*90,Y+s*90-30),(X+c*170,Y+s*110+50)],(60,140,84),22)
def _tinyman(g,k,x,y,h,t,**kw): _guy(g,k,x,y,h,t,**kw)
def s_frankel(g,t,d,A):
    t2=A('two')-.1; t1=A('one')-.1; te=A('each')-.05; tw=A('weekends')-.15; ts=A('sales')-.1; tg=A('sag')-.15; w=ez((t-tw)/.4)
    bg(g,_b_miami); _hosp(g,960,850,1000)
    X=(315,1605); on=1-.45*w
    for k,x in enumerate(X):
        u=ob((t-t2-k*.3)/.4)
        if u>0:
            with g.at(x,850,0,u): shop(g,0,0,280,on,t=t,seed=k)
        tt=(t1,te+.35)[k]; b=abs(math.sin(t*6))*14
        if t>tt and t<tw: q=ob((t-tt)/.3); g.arrow([(x,470-b-60*q),(x,560-b),(x,590-b)],RED,16,1 if q>.5 else 0,40)
    # gente durante a semana; some no fim de semana
    for k in range(12):
        s=1 if k%2 else -1; x=960+s*((k*137+t*170)%820)+0; a=1 if (k<2) else 1-ez((t-tw-k*.03)/.35)
        if a>.02 and abs(x-960)<690:
            with g.al(a): _guy(g,k+60,x,930+(k%3)*18,190,t,1,s,**(dict(body=(150,210,220),legs=(110,180,196)) if k%3==0 else {}))
    fx=lp(-150,960,eo((t+.1)/.8)); _apr(g,fx,1000,400,0,t,walk=1-cl((t+.1)/.8),la=20 if t>tw else lp(20,96,ez((t-t2)/.3)),ra=20 if t>tw else lp(20,96,ez((t-t2-.3)/.3)))
    pill(g,960,1035,'STUART FRANKEL',42,INK,a=cl((t-.2)*5))
    # calendario da semana com as vendas de cada dia
    u=ob((t-tw+.35)/.4)
    if u>0:
        with g.at(960,270,0,u):
            g.rect(-560,-220,1120,440,(0,0,0),22,.3); g.rect(-560,-230,1120,440,CREAM,22); g.rect(-560,-230,1120,70,FOREST,22); g.rect(-560,-190,1120,30,FOREST); g.text('SALES',0,-194,46,WHITE,'bu')
            for k in range(7):
                x=-465+k*155; we=k>4; h=(170,180,176,186,192,184,178)[k]; 
                if we: h=lp(h,(70,54)[k-5],ez((t-ts-.1*(k-5))/.5)); g.rect(x-72,-152,144,352,SUN,10,.35*w)
                h*=eo((t-tw+.2-k*.05)/.4); g.rect(x-46,120-h,92,h,RED if we and t>ts+.2 else FOREST,8); g.text(('MON','TUE','WED','THU','FRI','SAT','SUN')[k],x,162,42,INK,'b')
def _hand5(g,x,y,s,ext,flip=1,col=SKIN[0],sleeve=FOREST):
    """mao aberta (palma), y = pulso; ext = 5 valores 0..1 (polegar primeiro)"""
    dk=mx(col,(120,50,30),.35)
    with g.at(x,y,0,s):
        g.c.scale(flip,1); g.rect(-62,60,124,900,sleeve,20); g.rect(-72,30,144,60,mx(sleeve,WHITE,.8),16)
        for pas,(c,w) in enumerate(((dk,58),(col,48))):
            g.rect(-88-pas*-5,-170-pas*-5,176-pas*10,210-pas*10,c,46); g.rect(-50,0,100,70,c,10)
            for k,(bx,by,tx,ty) in enumerate(((-70,-60,-176,-150),(-62,-140,-92,-330),(-20,-155,-26,-372),(24,-150,38,-350),(64,-130,98,-286))):
                e=ext[k]; g.line(bx,by,lp(bx+(18 if k==0 else 0),tx,e),lp(by-14,ty,e),c,w-(4 if k in(0,4) else 0))
        g.curve([(-40,-70),(0,-40),(50,-84)],dk,5,.6)
        for k,bx in enumerate((-62,-20,24,64)):
            if ext[k+1]<.4: g.curve([(bx-16,-128),(bx,-112),(bx+16,-128)],dk,5,.8)
def _note(g,x,y,s,col=INK,k=0,rot=0):
    with g.at(x,y,rot,s):
        if k%2: g.oval(-34,-14,32,24,col); g.oval(20,-24,32,24,col); g.line(-5,-4,-5,-84,col,7); g.line(49,-14,49,-94,col,7); g.poly([(-8,-86),(52,-98),(52,-78),(-8,-66)],col)
        else: g.oval(-20,-14,34,26,col); g.line(11,-2,11,-84,col,7); g.curve([(11,-84),(40,-66),(34,-40)],col,8)
def _b_menuwall(g): 
    b_tiles(g,(246,226,180),(226,200,150),58); g.grad(0,940,W,140,(130,84,58),(84,52,40)); g.rect(0,930,W,16,(170,116,80))
def s_sign5(g,t,d,A):
    ts=A('Saturday')-.1; tu=A('Sunday')-.1; tf=A('footlong')-.2; t5=A('five')-.35; tb=A('about')-.2; tk=A('buck')-.05; tw=A('Why')-.15; tq=A('I')-.12; tr=A('round')-.1
    bg(g,_b_menuwall); e=ez((t-tw)/.5)
    # placa da loja sendo repintada
    sx,sy=1180+1500*ez((t-tq+.35)/.45),430
    for a in (-1,1): g.line(sx+a*420,0,sx+a*420,140,STEEL,8)
    g.rect(sx-588,sy-290,1200,600,(0,0,0),26,.25); g.rect(sx-600,sy-300,1200,600,(110,72,48),26); g.rect(sx-576,sy-276,1152,552,FOREST,16)
    for k,(s,tt) in enumerate((('SAT',ts),('SUN',tu))):
        on=ez((t-tt)/.2); y=sy-110+k*220
        with g.at(sx+430,y,0,1+.15*math.sin(math.pi*cl((t-tt)/.3))): g.rect(-110,-80,220,160,mx((20,70,56),SUN,on),18); g.text(s,0,0,74,mx((60,110,92),INK,on),'bu')
    g.text('FOOTLONG',sx-140,sy-205,86,CREAM,'bu',maxw=680); sub(g,sx-140,sy+222,560,h=100,sh=False,t=t)
    pr=cl((t-tf)/.55); p5=cl((t-t5-.05)/.6); by=sy-18
    if p5<=0: g.text('$6',sx-140,by,240,CREAM,'bu')
    if pr>0:  # apaga com o rolo, depois pinta o 5
        if p5<=0:
            with g.clip(g.path([(sx-420,by-150),(sx-420+560*pr,by-150),(sx-420+560*pr,by+130),(sx-420,by+130)])): g.rect(sx-420,by-145,560,270,FOREST)
        with g.clip(g.path([(sx-460,by-150+0),(sx+180,by-150),(sx+180,by-150+300*p5),(sx-460,by-150+300*p5)])): g.text('$5',sx-140,by,250 if p5<1 else 250*(1+.06*math.sin(max(0,t-t5-.65)*10)*math.exp(-max(0,t-t5-.65)*4)),SUN,'bu')
    # Frankel na escada com pincel, depois vira para a camera
    fx=lp(480,430,e); g.line(fx-110,1010,fx-50,640,(170,120,76),16) if e<.5 else None
    if e<.5: g.line(fx+110,1010,fx+50,640,(170,120,76),16); [g.line(fx-100+k*14,960-k*92,fx+100-k*14,960-k*92,(170,120,76),14) for k in range(4)]
    paint=tf<t<t5+.75; H_=lp(560,640,e); fy=lp(760,1000,e); ang=88+math.sin(t*14)*22 if paint else (24 if t>tw else 60)
    if t>tw: ang=lp(24,130,ez((t-tw)/.25)) if t<tq else 34+math.sin(t*5)*14
    _apr(g,fx,fy,H_,0,t,la=20+(math.sin(t*5+1)*20+20 if t>tq else 0),ra=ang); hx,hy=_hp(fx,fy,H_,1,ang)
    if t<tw: 
        ex,ey=((sx-420+560*pr,by-120+240*(.5+.5*math.sin(t*18))) if t<t5 else (sx-250+math.sin(t*15)*110,by-150+300*p5)) if paint else (hx+70,hy-110)
        g.line(hx-10,hy+10,ex,ey,(190,140,90),13); g.rect(ex-24,ey-34,48,64,STEEL,8); g.rect(ex-28,ey+16,56,30,SUN if t>=t5 else mx(FOREST,WHITE,.25),6)
    # um dolar a menos voa embora
    if tb<t<tw+.5: 
        q=ez((t-tb)/.4); f=ez((t-tk-.5)/.8); 
        with g.at(lp(sx-140,900,q),lp(by,845,q)+f*500): bill(g,0,0,260,-6+math.sin(t*6)*5,'$1'); g.text('ABOUT $1 OFF',170,0,76,RED,'bu','l',a=cl(q*2-1))
    if tw<t<tq: big(g,'WHY $5?',310,170,100,RED,(t-tw)/.3,st=8,sc=WHITE,sh=0,maxw=500)
    if t>tq:
        u=(t-tq)/.35; _bub(g,1130,385,1000,520,(fx+75,fy-H_*.86),u,False)
        if u>.5: 
            g.text('I LIKE',1130,240,110,INK,'bu'); big(g,'ROUND',1130,390,170,FOREST,(t-tr)/.3,sh=0); big(g,'NUMBERS.',1130,530,110,INK,(t-tr-.2)/.3,sh=0)
        for k in range(5):  # numeros redondos rolando pelo chao
            x=2100-(t-tq-.1-k*.13)*1150 if 0 else -200+(t-tq-.05-k*.2)*1500; x=min(x,1720-k*245)
            if x>-190: 
                with g.at(x,905,x/110*57): coin(g,0,0,105,('$5','$10','$20','$50','$100')[k],1,(SUN,LIME,MINT,STEEL,GOLD)[k])
def s_queue(g,t,d,A):
    ta=A('add')-.15; tw=A('workers')-.35; tm=A('makes')-.25; te=A('every')-.1
    bg(g,_b_day); cx0=1010
    # loja em corte
    g.rect(cx0,250,860,640,(120,84,60),14); g.rect(cx0+22,330,816,540,(255,232,180)); g.rect(cx0+22,330,816,150,(250,214,150)); g.rect(cx0-30,220,920,120,FOREST,16); g.text('SUBS',cx0+430,282,86,(255,244,190),'bu'); [g.poly([(cx0-30+k*92,340),(cx0+62+k*92,340),(cx0+62+k*92,376),(cx0+16+k*92,392),(cx0-30+k*92,376)],SUN if k%2 else CREAM) for k in range(10)]
    g.rect(cx0-6,520,40,370,(255,236,180)); 
    for k,(x,tt) in enumerate(((cx0+210,-1),(cx0+420,ta),(cx0+630,tw))):
        u=ob((t-tt)/.4)
        if u>0: 
            _apr(g,x,1010+(1-min(1,u))*420,440,(0,1,3)[k],t+k,la=62+math.sin(t*13+k*2)*26,ra=62+math.cos(t*13+k)*26)
            if tt>0 and t<tt+.9: big(g,'+1',x,540-60*(t-tt),86,RED,(t-tt)/.25,st=7,sc=WHITE,sh=0)
    g.rect(cx0+60,790,790,110,(200,206,212),8); g.rect(cx0+44,768,822,30,WHITE,8); g.rect(cx0+60,850,790,170,FOREST,0); tag(g,cx0+450,915,'$5',84,math.sin(t*3)*2,SUN)
    sp=1+.8*ez((t-tw)/.5); n=0
    for k in range(4):  # subs andam no balcao e saem voando; cada um solta uma moeda
        x=cx0+830-((t*210*sp+k*250)%1500) if 0 else cx0+90+((k*220+t*260)%880)
        if x<cx0+800: _ms(g,x,752,170)
    for k in range(9):
        q=(t-tm-k*.24)/.7
        if 0<q<1.0: x=cx0+150+(k*290)%640; coin(g,x,700-ez(q)*250,46,'$',math.cos(q*9),GOLD,1-cl(q*3-2))
    # fila: comeca curta, cresce para fora da tela
    n=int(lp(2,13,ez((t+.1)/1.6))); r=random.Random(2)
    for k in range(13,-1,-1):
        x=950-k*76; v=eo((t+.25-k*.1)/.45); 
        if v>0: _guy(g,k+11,lp(-160,x,v),1000+(k%2)*22,300,t,.35 if v>=1 else 1,ra=20 if k%4 else 60+math.sin(t*6+k)*40)
    if t>tm:
        with g.at(480,330,-3,ob((t-tm)/.35)): g.rect(-400,-130,800,260,CREAM,22); g.rect(-400,-130,800,260,FOREST,22,1,9); g.text('PROFIT ON',0,-52,76,INK,'bu'); g.text('EVERY SUB',0,46,96,FOREST,'bu',maxw=720)
    elif t>.35: big(g,'OUT THE DOOR',480,330,110,WHITE,(t-.35)/.35,st=9,maxw=860)
def _b_board(g):
    b_room(g) if 0 else None
    g.grad(0,0,W,760,(66,92,104),(48,70,84)); g.grad(0,760,W,320,(70,52,48),(40,30,32)); 
    for k in range(4): x=120+k*450; g.grad(x,70,360,330,(150,206,226),(226,236,220),10); g.rect(x,70,360,330,(36,52,62),10,1,14); g.line(x+180,70,x+180,400,(36,52,62),8); [g.rect(x+20+j*56,400-60-(j*47+k*31)%130,46,54+(j*47+k*31)%130,(120,160,176)) for j in range(6) if j!=2 and j!=3]
def s_vote(g,t,d,A):
    ts=A('skeptical')-.6; tb=A('board')-.5; tv=A('votes')-.1; td=A('down')-.15; tc=A('changes')-.15; tm=A('mind')-.15
    bg(g,_b_board); X=[330,645,960,1275,1590]; r=random.Random(3)
    cols=[(90,70,110),(60,90,130),(130,70,70),(60,110,90),(140,110,60)]
    for k,x in enumerate(X):
        tn=tv+k*.09; ty=tc+k*.13; up=ez((t-tn)/.2); hh=math.sin(t*2+k)*4; sha=math.sin(t*9+k)*10 if ts<t<tv else 0
        g.rect(x-105,520,210,260,(40,34,44),30); 
        person(g,x+sha,1010,560,cols[k],k%4,[(50,34,28),(170,170,170),(90,56,36),(30,26,30),(200,160,90)][k],tie=[RED,SUN,LIME,BURN,CREAM][k],la=20,ra=lp(20,158,up),t=t)
        if up>0:
            hx,hy=_hp(x,1010,560,1,158*up); f=(t-ty)/.3; fl=abs(math.cos(math.pi*cl(f))); yes=f>.5
            g.line(hx,hy,hx,hy-60,(200,160,110),13)
            with g.at(hx,hy-110): g.c.scale(max(.05,fl),1); g.circ(5,7,82,(0,0,0),.3); g.circ(0,0,82,(50,160,90) if yes else RED); g.circ(0,0,82,WHITE,1,7); g.text('YES' if yes else 'NO',0,0,62 if yes else 76,WHITE,'bu')
        q=(t-ts-k*.1)/.3
        if q>0 and t<tv: 
            with g.at(x+80,440+hh,0,max(.01,ob(q)*(1-ez((t-tv+.15)/.15)))): g.circ(0,0,56,WHITE); g.poly([(-46,30),(-20,50),(-60,74)],WHITE); g.text(('?','...','?','HMM','?')[k],0,0,(76,60,76,38,76)[k],INK,'b')
    # mesa e a ideia em cima dela
    g.poly([(120,780),(1800,780),(1900,930),(20,930)],(150,98,64)); g.rect(20,930,1880,60,(110,68,46)); g.poly([(120,780),(1800,780),(1806,792),(114,792)],(190,134,92)); [g.rect(x-60,800,120,40,WHITE,4) for x in X if x!=960]
    u=eo((t+.1)/.8); px=lp(-400,960,u); _ms(g,px,845,430,math.sin(t*2)*1.5); tag(g,px+10,925,'$5',74,-3,SUN)
    fx=lp(-350,130,eo((t+.1)/.9)); 
    if fx>-300: _apr(g,fx,1070,600,0,t,la=20,ra=lp(80,24,ez((t-1.3)/.4)) if t<tc else 60+math.sin(t*12)*60*cl((t-tm)*3)+0)
    pill(g,960,1035,"FRANCHISE OWNERS' MARKETING BOARD",40,INK,a=cl((t-tb)*4))
    if t<tm-.1: stamp(g,960,122,'VOTED DOWN',108,(t-td)/.22,RED,-3)
    else: stamp(g,960,122,'APPROVED',114,(t-tm+.1)/.22,(40,150,80),-3); [g.rect((960+math.cos(k*2.4)*(200+k*22)*min(1,(t-tm+.1)*2.4))%1920,210+math.sin(k*2.4)*180*min(1,(t-tm+.1)*2.4)+((t-tm+.1)**2)*500,18,26,[SUN,LIME,WHITE,BURN][k%4],3) for k in range(34)]
def s_jingle(g,t,d,A):
    t8=A('2008')-.1; tn=A('national')-.35; t5=A('Five')-.05; tu=A('up')-.02; th=A('Hands')-.2; tj=A('And')-.2; tk=A('jingle')-.1; tl=A('leave')-.3
    def cal():
        b_diag(g,(16,104,78),(12,90,68)); u=ob((t+.3)/.4); s=lp(1,.62,ez((t-tn+.25)/.35)); x=lp(960,440,ez((t-tn+.25)/.35)); 
        with g.at(x,540,-3,max(.01,u)*s):
            g.rect(-370,-370,760,760,(0,0,0),30,.3); g.rect(-380,-380,760,760,CREAM,30); g.rect(-380,-380,760,190,RED,30); g.rect(-380,-250,760,60,RED); g.text('MARCH',0,-270,120,WHITE,'bu'); [g.line(a,-425,a,-365,STEEL,20) for a in (-220,220)]
            g.text('2008',0,20,250,INK,'bu',maxw=660) if t>t8 else [g.rect(-310+i*92,-150+j*96,72,74,(226,214,190),8) for i in range(7) for j in range(5)]
            g.text('GOES NATIONAL' if 0 else '',0,240,70,FOREST,'bu')
            if t>t8: g.rect(-300,200,600,90,FOREST,20); g.text('ON AIR',0,246,62,SUN,'bu')
        for k in range(12):  # paredao de TVs ligando
            v=ob((t-tn-.1-k*.035)/.25); X=930+(k%4)*245; Y=250+(k//4)*270
            if v>0:
                with g.at(X,Y,0,v): g.rect(-108,-88,216,176,(40,34,46),18); g.rect(-94,-74,188,140,mx(SUN,WHITE,.4+.3*math.sin(t*12+k)),10); _ms(g,0,24,150); g.text('$5',0,-34,56,RED,'bu'); g.line(-30,-88,-60,-124,STEEL,5); g.line(30,-88,60,-124,STEEL,5)
    def hands():
        b_diag(g); e=ez((t-th)/.35)
        if e<1:
            with g.at(0,-e*1200):
                ex=[ob((t-t5-k*(tu-t5)/5)/.18) for k in range(5)]; n=sum(x>.5 for x in ex)
                _hand5(g,820,900,1.5*(1+.02*math.sin(t*12)),[cl(x,0,1.1) for x in ex]); big(g,'$5' if n>4 else str(n),1430,480,360,RED,1,st=12,sc=WHITE,sh=0) if n else None
        if e>0:
            with g.at(0,(1-e)*1200):
                gap=lp(120,560,ob((t-th-.15)/.5)); b=math.sin(t*8)*6
                sub(g,960,470+b,gap*2-150,h=230,seed=3,t=t,face='happy') if gap>200 else None
                for s in (-1,1):
                    X=960+s*(gap+20); 
                    with g.at(X,520+b,s*-0):
                        c=SKIN[0]; dk=mx(c,(120,50,30),.35); g.line(s*150,60,s*420,330,FOREST,190); g.line(s*100,20,s*160,70,mx(FOREST,WHITE,.8),170)
                        for (cc,w) in ((dk,66),(c,54)): g.line(s*70,-10,s*14,-190,cc,w+60); [g.line(s*(20+j*22),-160,s*(-16+j*24),-320+abs(j-1)*16,cc,w-10) for j in range(4)]; g.line(s*30,-40,-s*62,-130,cc,w)
                L=gap*2-150; 
                if gap>200: ruler(g,960-L/2,720,L,12,96,ez((t-th-.3)/.4)); big(g,'12 INCHES',960,900,110,INK,(t-A('foot')+.05)/.3,sh=0)
    def head():
        b_diag(g,(120,200,220),(104,188,212)); bt=math.sin(t*2*math.pi*1.9); hx,hy=960,560
        for k in range(9): x=70+k*222; (0 if 780<x<1140 else _guy(g,k+70,x,1060+abs(bt)*-24,330,t,0,la=130+bt*20,ra=130-bt*20))
        g.rect(hx-210,860,420,400,BURN,110); g.rect(hx-62,770,124,130,mx(SKIN[2],(0,0,0),.12),30)
        with g.at(hx,hy+240,bt*5): 
            g.c.translate(0,-240); g.circ(-268,30,46,SKIN[2]); g.circ(268,30,46,SKIN[2]); g.circ(0,0,270,SKIN[2]); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(-286,-296,572,540),172,196); q.close(); g.c.drawPath(q,g.p((60,40,34)))
            g.circ(0,-120,150,DFOR); g.circ(0,-120,150,CREAM,1,10)   # janela da cabeca: a musica presa la dentro
            for k in range(4): a=t*4.2+k*math.pi/2; _note(g,math.cos(a)*84,-104+math.sin(a*1.3)*64,.62,[SUN,LIME,BURN,WHITE][k],k,math.sin(t*6+k)*14)
            for s in (-1,1): 
                if t<tl: g.oval(s*92-24,56,48,56,INK); g.circ(s*92+8,72,9,WHITE)
                else: g.circ(s*92,84,44,WHITE); g.circ(s*92+math.cos(t*9)*18,84+math.sin(t*9)*18,20,INK)
            g.oval(-56,150,112,60+14*bt,(120,40,40)) if t>tl else g.curve([(-60,160),(0,206),(60,160)],INK,13)
        for k in range(8): a=math.pi*(1+((t*.28+k/8)%1)); v=ob((t-tk-k*.05)/.3); _note(g,hx+math.cos(a)*(660+30*bt),620+math.sin(a)*500,1.25*max(.01,v),[RED,INK,FOREST,(120,60,150)][k%4],k,math.sin(t*5+k)*16) if v>0 else None
    if t<t5: _slide(g,(t-t5+.45)/.35,cal,hands)
    else: _slide(g,(t-tj)/.35,hands,head)
def _icon(g,k,x,y,s,t):
    """comidas genericas: 9 rivais"""
    with g.at(x,y,0,s/100):
        if k==0: _burger(g,0,-30,110)
        if k==1: g.poly([(-50,-70),(50,-70),(0,30)],CHE); g.rect(-58,-86,116,24,CRUST,12); [g.circ(a,b,10,TOM) for a,b in ((-18,-44),(18,-42),(0,-14))]
        if k==2: g.line(18,-4,38,24,CREAM,14); g.circ(40,24,11,CREAM); g.oval(-48,-80,84,84,(200,120,60)); g.oval(-34,-68,34,24,WHITE,.25)
        if k==3: g.rect(-34,-84,68,110,WHITE,10); g.rect(-34,-44,68,40,(130,80,50)); g.rect(-40,-94,80,16,(90,56,40),6)
        if k==4: 
            q=skia.Path(); q.moveTo(-56,20); q.cubicTo(-56,-90,56,-90,56,20); q.close(); g.circ(-20,-54,16,LETT); g.circ(6,-60,16,TOM); g.circ(28,-48,14,LETT); g.c.drawPath(q,g.p((244,190,90)))
        if k==5: g.circ(0,-30,52,(236,130,170)); g.circ(0,-30,18,(255,240,220)); [g.rect(math.cos(a)*36-6,-30+math.sin(a)*36-3,12,6,(SUN,WHITE,TEAL)[a%3],3) for a in range(7)]
        if k==6: [g.rect(-36+j*15,-88+(j*7)%18,12,70,SUN,3) for j in range(5)]; g.poly([(-42,-36),(42,-36),(32,26),(-32,26)],RED)
        if k==7: g.poly([(-38,-60),(38,-60),(28,26),(-28,26)],(90,160,200)); g.rect(-44,-72,88,14,WHITE,6); g.line(6,-72,20,-106,RED,8)
        if k==8: g.rect(-54,-44,108,28,(200,90,60),14); g.rect(-60,-30,120,34,BREAD,16); g.curve([(-44,-36),(-15,-24),(10,-38),(44,-28)],SUN,8)
        eyes(g,0,-22,9,'happy' if 0 else 'x',t+k*.6)
def s_boom(g,t,d,A):
    tf=A('falling')-.35; tw=A('here')-.15; tm=A('meal')-.1; t5=A('five')-.15; ty=A('year')-.35; ts=A('sold')-.2; t3=A('three')-.1; tb=A('billion')-.1; to=A('own')-.6; tt=A('top')-.15; ta=A('America')-.3
    def crash():
        g.grad(0,0,W,900,(44,50,74),(104,100,116)); r=random.Random(6); q=ez((t-tf)/1.2); sk=math.sin(t*50)*7*(1 if tf<t<tf+.8 else 0)
        for k in range(12): h=r.uniform(260,520); g.rect(k*165-20,900-h+q*r.uniform(20,150),150,h+200,(38,42,62)); [g.rect(k*165+4+i*40,930-h+q*60+j*60,18,28,(255,214,120),2,.35*(1-q)) for i in range(3) for j in range(4)]
        g.grad(0,880,W,200,(62,64,80),(36,38,52)); _rain(g,t,90,.3)
        P=[(40,250),(230,200),(400,290),(560,230),(700,330),(860,300),(980,560),(1090,500),(1230,800),(1330,860)]; u=lp(.42,1,ez((t-tf)/1.0)) if t>tf else .42*cl((t+.5)/1.2)
        fd=1-ez((t-tm+.3)/.3); g.curve([(x,y+10) for x,y in P],(0,0,0),24,.4*fd,u); g.curve(P,(255,80,70),20,fd,u); m=skia.PathMeasure(g.path(P,False),False); p,tn=m.getPosTan(m.getLength()*u); a=math.atan2(tn.y(),tn.x()); [g.line(p.x(),p.y(),p.x()+60*math.cos(a+s),p.y()+60*math.sin(a+s),(255,80,70),20,fd) for s in (2.5,-2.5)]
        if t<tw+.2: big(g,'2008',1560,190,170,WHITE,(t+.1)/.4,st=6,maxw=560)
        e=ob((t-tw+.1)/.5)
        if e>0:  # a loja acesa no meio da tempestade
            y=960+(1-e)*900; g.glow(1420,640,760*cl(e),(255,220,130),.55); shop(g,1420,y,760,1,t=t); 
            for k in range(9):
                x=-140+(t-tw-k*.24)*560; dr=1420+225; 
                if -140<x<dr+80 and t>tw: 
                    with g.al(1-cl((x-dr)/80)): _guy(g,k+30,min(x,dr),1030-40*cl((x-dr+100)/100),300,t,1,1); (g.line(min(x,dr)+34,790,min(x,dr)+34,690,INK,6),g.poly([(min(x,dr)-60,700),(min(x,dr)-20,640),(min(x,dr)+34,625),(min(x,dr)+90,640),(min(x,dr)+128,700)],_PAL[k%8])) if x<dr-60 and k%2==0 else None
            if t>tm: _ms(g,420,430,620,math.sin(t*3)*3,ob((t-tm)/.35)); big(g,'A FULL MEAL',420,250,96,WHITE,(t-tm)/.35,st=8,maxw=700)
            if t>t5: tag(g,430,610,'$5',150,math.sin(t*3)*4,SUN,INK,ob((t-t5)/.3))
    def sales():
        g.grad(0,0,W,H,FOREST,DFOR); rays(g,960,1080,SUN,.09,t); r=random.Random(5)
        for k in range(46):  # chuva de sanduiches saindo da loja
            T0=ty+.2+k*.075; q=(t-T0)/1.5
            if 0<q<1: s=r.uniform(-1,1); vx=s*1050; x=960+vx*q; y=900-(1500+r.uniform(-200,200))*q+1500*q*q; _ms(g,x,y,190,s*q*220)
            else: r.uniform(-1,1); r.uniform(-1,1)
        shop(g,960,1060,520,1,t=t); [ (g.rect(222+k*126,60,112,96,mx((14,70,56),SUN,ez((t-ty-k*.1)/.12)),12), g.text('SONDJFMAMJJA'[k],278+k*126,108,56,INK if t>ty+k*.1 else (60,120,100),'bu')) for k in range(12)]
        u=ez((t-ts)/max(.1,tb-ts)); v=3.8*u
        if t>ts: big(g,f'${v:.1f}',960,330,290,SUN,(t-ts)/.3,st=12); 
        if t>tb-.15: big(g,'BILLION',960,545,150,WHITE,(t-tb+.15)/.3,st=9)
    def top():
        g.grad(0,0,W,H,(40,28,74),(16,12,38)); 
        for k in range(3): a=math.sin(t*1.3+k*2)*160; g.poly([(300+k*660-20,0),(300+k*660+20,0),(300+k*660+a+230,900),(300+k*660+a-230,900)],(255,240,190),.10)
        g.rect(200,70,1520,170,INK,30); g.rect(200,70,1520,170,SUN,30,1,8); [g.circ(224+k*81.8,70 if j==0 else 240,9,mx(SUN,WHITE,(k+int(t*6))%2)) for k in range(19) for j in (0,1)]; big(g,'TOP 10 FAST FOOD BRANDS',960,158,92,WHITE,1,sh=0,maxw=1400)
        g.rect(0,900,W,180,(70,40,60)); g.rect(0,900,W,14,(150,90,110)); X=[(180+k*173) for k in range(10)]; s=5; sp=lp(-400,1,0)
        for k in range(10):
            x=X[k]; ph=230 if k%2 else 170; g.grad(x-80,900-ph,160,ph+40,(120,84,150),(74,48,104),10); g.rect(x-80,900-ph,160,16,(176,140,206),8)
            if k==s: continue
            kk=k if k<s else k-1; b=abs(math.sin(t*4+k))*16; v=ob((t-to-.0-kk*.07)/.35); 
            if v>0: _icon(g,kk,x,900-ph-34-b,150*min(1.1,v),t)
        x=X[s]; ph=230; q=ez((t-tt+.35)/.5)
        if q>=0 and t>tt-.35:
            yy=lp(-200,900-ph-46,bnc((t-tt+.35)/.6)); g.glow(x,yy-20,330,SUN,.55); sub(g,x,yy,214,h=100,sh=False,face='happy',t=t); g.poly([(x-56,yy-92),(x-66,yy-160),(x-28,yy-124),(x,yy-176),(x+28,yy-124),(x+66,yy-160),(x+56,yy-92)],SUN); tag(g,x,900-ph+90,'$5',50,0,SUN)
        else: g.text('?',x,900-ph-80,140,SUN,'bu',a=.6+.4*math.sin(t*8))
        if t>ta-.3: 
            r=random.Random(2); [g.rect(r.uniform(0,W),(r.uniform(-900,200)+(t-ta+.3)*700),16,26,[SUN,LIME,BURN,WHITE][k%4],3) for k in range(60)]
        big(g,'ONE SANDWICH DEAL',960,1010,84,SUN,(t-A('deal')+.1)/.35,maxw=1300)
    if t<ty+.3: _slide(g,(t-ty+.15)/.4,crash,sales)
    else: _slide(g,(t-to)/.4,sales,top)
def s_works(g,t,d,A):
    to=A('owners')-.2; tj=A('jumped')-.2; ts=A('seventeen')-.1; te=A('Each')-.2; tl=A('less')-.2; tb=A('But')-.1; tlo=A('lot')-.15; tsd=A('door')-.2; tr=A('rent')-.35; tb2=A("That's")-.15; tA=A('A',0)-.1; tp=A('low')-.1; tn=A('needs')-.05; tc=A('crowd')-.1; tA=tp
    def grow():
        bg(g,_b_day); shop(g,420,880,560,1,t=t); _apr(g,820,1000,440,1,t,la=lp(20,150,ez((t-to)/.3))+math.sin(t*9)*10*(t>to),ra=lp(20,150,ez((t-to)/.3))-math.sin(t*9)*10*(t>to))
        if t>to: 
            for k in range(6): q=((t-to)*.7+k/6)%1; coin(g,820+math.cos(k*2.1)*170*q,560-q*330,36,'$',math.cos(q*9+k),GOLD,1-q)
        # dois anos de vendas: barras com 100 e 117 de altura
        g.rect(1030,120,810,800,WHITE,26,.82); base=850; u8=ez((t-tj)/max(.1,ts-tj+.3)); 
        for k,(x,yr) in enumerate(((1230,'2007'),(1580,'2008'))):
            h=400*(eo((t-.4-k*.3)/.7)); g.rect(x-110,base-h,220,h,FOREST,10); g.text(yr,x,base+36,52,INK,'bu')
            for j in range(8): 
                if h>30+j*46: _ms(g,x,base-14-j*46,150)
            if k==1 and u8>0: hh=400*.17*u8; g.rect(x-110,base-h-hh,220,hh+6,SUN,10); g.rect(1120,base-h-2,350,4,INK,0,.5)
        g.text('U.S. SALES',1435,172,62,INK,'bu',a=cl((t-.6)*3))
        if t>ts: big(g,'+17%',1580,300,120,BURN,(t-ts)/.3,sh=0)
    def crowd():
        bg(g,_b_shopwall); z=ez((t-tb)/.6)
        if z<1:
            with g.at(0,-z*1100):
                x0=lp(-500,960,eo((t-te+.1)/.5)); sub(g,x0,500,900,h=220,face='happy',t=t); w=ez((t-tl)/.4); g.rect(x0-450,680,900,90,(214,206,190),16); g.rect(x0-450,680,900,90,INK,16,1,6); m=lp(250,90,w); g.rect(x0+450-m,680,m,90,SUN,14); g.rect(x0+450-m,680,m,90,INK,14,1,6); g.text('COST',x0-120,726,56,INK,'bu'); 
                g.text('PROFIT',x0+450-m/2,820,62,BURN,'bu'); 
                if t>tl: g.arrow([(x0+220,640),(x0+290,640),(x0+350,640)],RED,14,(t-tl)/.3,34)
                big(g,'EACH ONE MAKES LESS',960,180,110,INK,(t-tl)/.35,sh=0,maxw=1500)
        if z>0:
            with g.at(0,(1-z)*1100):
                bg(g,_b_day); shop(g,560,900,860,1,t=t); dr=560+860*.295
                n=int(max(0,t-tlo)*9)
                for k in range(46):
                    q=(t-tlo-k*.085)/1.25
                    if 0<q<1.05: s=.35+.65*cl(q*2); _ms(g,dr+q*1150,720+math.sin(k*2.3)*170*q-math.sin(q*3.1)*70,220*1,math.sin(k+t*3)*14,s)
                for k in range(7):
                    x=dr+90+k*190+((t*150)%190); y=1015+(k%2)*22; 
                    if x<2050: _guy(g,k+90-int(t*150/190),x,y,280,t,1,1,ra=84); 
                if t>tsd: g.rect(dr-118,900-705*.6-10,236,436,SUN,12,ez((t-tsd)/.2),12); pill(g,1330,170,'SAME DOOR',84,INK,SUN,a=ez((t-tsd)/.2),f='bu')
                if t>tr: pill(g,1330,330,'SAME RENT',84,INK,LIME,a=ez((t-tr)/.2),f='bu')
    def bal():
        g.grad(0,0,W,H,(20,96,74),(6,44,38)); rays(g,960,420,SUN,.06,t); full=ez((t-tn+.2)/1.0); px=960; 
        # balanca: preco baixo de um lado, multidao do outro
        tilt=lp(0,-13,ez((t-tb2-.35)/.5)); tilt=lp(tilt,0,full)+math.sin(t*2.2)*.6; g.rect(px-16,455,32,425,STEEL,8); g.poly([(px-170,890),(px+170,890),(px+60,830),(px-60,830)],DST); L=560
        for s in (-1,1):
            a=math.radians(tilt); ex,ey=px+s*L*math.cos(a),475+s*L*math.sin(a); py=ey+265; g.line(ex,ey,ex-230,py,(200,210,220),5); g.line(ex,ey,ex+230,py,(200,210,220),5); 
            if s<0: tag(g,ex+10,py-90,'$5',120,0,SUN); 
            else:
                n=int(1+full*13)
                for k in list(range(7,14))+list(range(7)):
                    if k<n: v=ob((t-tn+.2-k*.07)/.25) if k else 1; _guy(g,k+5,ex+((k%7+1)//2)*(62 if k%2 else -62)+(30 if k>6 else 0),py+(6 if k<7 else -38)+(1-v)*-300,165,t,0,1,legs=(214,196,150),ra=20 if k%3 else 150+math.sin(t*8+k)*15)
            g.oval(ex-250,py-20,500,56,SUN); g.oval(ex-250,py-26,500,40,(255,226,130))
        a=math.radians(tilt); g.line(px-L*math.cos(a),475-L*math.sin(a),px+L*math.cos(a),475+L*math.sin(a),STEEL,24); g.circ(px,475,34,SUN); 
        if t>tp: big(g,'A LOW PRICE',960,112,126,SUN,(t-tp)/.35,st=6,maxw=1500)
        if t>tn: big(g,'NEEDS A CROWD',960,242,126,WHITE,(t-tn)/.35,st=6,maxw=1600)
        for k in range(17):  # a multidao entra pela frente
            s=-1 if k%2 else 1; v=eo((t-tn-.1-k*.03)/.6); 
            if v>0: X=20+k*118; _guy(g,k+44,lp(X-s*1900,X,v),1160+(k%3)*22,330,t,1-v,ra=20 if k%3 else 150+math.sin(t*8+k)*14)
    if t<te+.4: _slide(g,(t-te)/.4,grow,crowd)
    else: _slide(g,(t-tb2)/.4,crowd,bal)
