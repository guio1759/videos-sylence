"""Cenas 9:16 nativas dos 8 shorts (1080x1920), ep. Subway / $5 footlong. Conteudo y=190..1420; legenda ~1545."""
import os
from sub import *
W,H=1080,1920
UP=lambda t,a,k=.4: ob((t-a)/k) if t>a else 0.
# ---------- fundos (em cache) ----------
def plat(g,y=1420):
    g.grad(0,y,W,H-y,(30,38,54),(9,11,22)); g.rect(0,y,W,24,SUN); [g.circ(20+k*40,y+12,6,(206,150,30)) for k in range(27)]; g.rect(0,y+24,W,8,(0,0,0),0,.35)
    for k in range(-6,7): g.line(540+k*110,y+40,540+k*330,H,(255,255,255),3,.05)
    for yy in (1505,1640,1810): g.rect(0,yy,W,3,WHITE,0,.05)
def f_tile(g,base=TILE,band=FOREST,by=196):
    b_tiles(g,base,mx(base,(0,0,0),.18),54); g.rect(0,0,W,44,mx(band,(0,0,0),.4)); g.rect(0,by-34,W,14,band) if by else None
    for x in (0,W): g.glow(x,800,520,(0,0,0),.22)
    plat(g)
def f_dark(g,a=(14,62,56),b=(6,26,34)): g.grad(0,0,W,H,a,b); b_t=random.Random(4); [g.rect(b_t.randrange(10)*108,b_t.randrange(26)*54,104,50,WHITE,4,.03) for _ in range(90)]; plat(g)
def f_night(g): b_night(g,False); plat(g)
_eyes=eyes; _rays=rays
def rays(g,x,y,col,a,t,n=16,R=2400): g.c.save(); g.c.clipRect(skia.Rect.MakeWH(W,1420)); _rays(g,x,y,col,a,t,n,R); g.c.restore()
def f_sky(g,a=(96,190,226),b=(224,244,236)): g.grad(0,0,W,1430,a,b); [ [g.circ(x+d,y+e,r,WHITE,.75) for d,e,r in ((0,0,50),(60,-24,62),(124,0,50),(60,16,52))] for x,y in ((60,330),(760,420),(120,760),(820,880))]; plat(g)
def f_kit(g):
    b_kitchen(g); g.rect(0,0,W,H,(255,220,150),0,.10); plat(g)
def f_diag(g,a=(255,214,94),b=(255,196,64)): b_diag(g,a,b); plat(g)
def f_wood(g):
    g.grad(0,0,W,H,(120,74,44),(92,54,32)); r=random.Random(2)
    for k in range(7): g.rect(k*156,0,5,1420,(50,28,18),0,.5)
    for _ in range(80): x=r.uniform(0,W); y=r.uniform(0,1400); g.curve([(x,y),(x+r.uniform(-8,8),y+70),(x,y+150)],(60,34,20),3,.3)
    g.rect(120,206,420,1190,(0,0,0),50,.3); g.grad(108,196,420,1190,(240,206,150),(214,170,112),46); [g.rect(150+k*50,230,4,1120,(180,130,80),2,.3) for k in range(8)]; plat(g)
def f_vint(g):
    g.grad(0,0,W,1430,(250,226,172),(222,176,110)); [g.rect(k*120,0,60,1420,(200,120,70),0,.10) for k in range(9)]; r=random.Random(8); [g.circ(r.uniform(0,W),r.uniform(0,1420),r.uniform(.6,2.4),(120,80,40),.16) for _ in range(900)]; plat(g)
# ---------- adereços ----------
def _ms(g,on,closed,name): shop(g,150,262,280,1. if on else 0.,name,closed=closed)
def ms(g,x,y,w,on=1,closed=False,name='SUBS',rot=0,u=1.):
    """loja pequena em cache; y = chao"""
    if u<=0: return
    im=cached(_ms,300,270,bool(on),closed,name)
    with g.at(x,y,rot,cl(u,.01,1.15)): k=w/280; g.img(im,-150*k,-262*k,300*k,270*k)
def _si(g): sub(g,200,75,370,sh=False,seed=3)
def si(g,x,y,L,rot=0,a=1.):
    im=cached(_si,400,130)
    with g.at(x,y,rot),g.al(a): k=L/370; g.img(im,-200*k,-75*k,400*k,130*k)
def ptag(g,x,y,s,z=130,rot=0,col=SUN,tc=INK,u=1.):
    if u<=0: return
    w=g.tw(s,z,'bu')+z*.9; h=z*1.4
    with g.at(x,y,rot,cl(u,.01,1.2)):
        P=[(-w/2-h*.32,0),(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]; g.poly([(a+9,b+12) for a,b in P],(0,0,0),.3); g.poly(P,WHITE,1,14); g.poly(P,col); g.circ(-w/2-h*.03,0,h*.075,INK); g.text(s,z*.1,0,z,tc,'bu')
def knife(g,x,y,s=1.,rot=0):
    """ponta/fio para a esquerda; x,y = meio do fio"""
    with g.at(x,y,rot,s):
        g.poly([(-250,0),(-210,-52),(130,-58),(130,0)],(0,0,0),.25); g.poly([(-260,-10),(-215,-66),(130,-72),(130,-10)],(226,232,240)); g.poly([(-260,-10),(-240,-26),(130,-26),(130,-10)],WHITE); g.rect(126,-80,170,60,(60,36,30),18); [g.circ(165+k*46,-50,8,STEEL) for k in range(3)]
def burger(g,x,y,w,face=None,t=0):
    h=w*.7
    with g.at(x,y):
        g.oval(-w*.5,h*.36,w,h*.2,(0,0,0),.25); g.grad(-w*.47,h*.14,w*.94,h*.3,BREAD,CRUST,h*.13); g.rect(-w*.5,h*.0,w,h*.17,(104,56,36),h*.08); g.poly([(-w*.46,-h*.02),(w*.46,-h*.02),(w*.3,h*.1),(w*.1,-h*.02),(-w*.1,h*.12),(-w*.3,-h*.02)],CHE); g.rect(-w*.48,-h*.1,w*.96,h*.09,TOM,h*.04)
        for k in range(8): g.oval(-w*.52+k*w*.128,-h*.19,w*.15,h*.13,LETT if k%2 else LET2)
        q=skia.Path(); q.moveTo(-w*.48,-h*.13); q.cubicTo(-w*.48,-h*.72,w*.48,-h*.72,w*.48,-h*.13); q.close(); g.c.drawPath(q,g.p(BREAD,1,sh=skia.GradientShader.MakeLinear([skia.Point(0,-h*.6),skia.Point(0,-h*.1)],[C((246,190,110)),C(CRUST)])))
        r=random.Random(2); [g.oval(r.uniform(-w*.3,w*.3),-h*r.uniform(.36,.52),w*.035,h*.03,(255,240,200)) for _ in range(12)]
        if face: eyes(g,0,-h*.3,w*.055,face,t)
def reg(g,x,y,w,op=0.,s='',col=SLATE):
    """caixa registradora; y = base; op = gaveta aberta"""
    h=w*.7; g.oval(x-w*.55,y-h*.06,w*1.1,h*.14,(0,0,0),.3); g.poly([(x-w*.42,y-h*.35),(x-w*.32,y-h*.85),(x+w*.32,y-h*.85),(x+w*.42,y-h*.35)],mx(col,WHITE,.12))
    for j in range(3):
        for i in range(4): g.rect(x-w*.24+i*w*.125,y-h*.62+j*h*.085,w*.095,h*.06,[CREAM,SUN,CREAM][j],5)
    g.rect(x-w*.36,y-h*1.08,w*.72,h*.32,INK,12); g.text(s,x,y-h*.92,h*.2,LIME,'bu',maxw=w*.64)
    g.grad(x-w*.5,y-h*.35,w,h*.35,col,mx(col,(0,0,0),.35),10); o=op*h*.2
    if op>0: g.rect(x-w*.44,y-h*.24,w*.88,h*.1+o,(14,16,26),6); g.rect(x-w*.47,y-h*.2+o,w*.94,h*.2,mx(col,WHITE,.2),8); g.circ(x,y-h*.1+o,h*.035,STEEL)
    else: g.rect(x-w*.45,y-h*.27,w*.9,h*.2,mx(col,WHITE,.2),8); g.circ(x,y-h*.17,h*.035,STEEL)
def rain(g,t,n,x0,x1,y0,y1,w=120,seed=1,v=.35,up=False,s='$'):
    r=random.Random(seed)
    for k in range(n):
        x=r.uniform(x0,x1); q=(r.random()+t*v*r.uniform(.7,1.2))%1; q=1-q if up else q; a=cl(min(q,1-q)*8); bill(g,x+math.sin(t*2+k)*30,lp(y0,y1,q),w,math.sin(t*2.4+k*2)*28,s,a)
def fly(g,t,a,p,q,w=150,dur=.7,s='$'):
    u=(t-a)/dur
    if 0<u<1: e=ez(u); bill(g,lp(p[0],q[0],e),lp(p[1],q[1],e)-math.sin(e*math.pi)*120,w,e*360,s)
def tower(g,x,y,w,n,fh,col,seed=1):
    """predio em que cada andar = 1.000 lojas"""
    m=int(math.ceil(n)); r=random.Random(seed)
    for k in range(m):
        f=cl(n-k); yy=y-(k+f)*fh; g.rect(x-w/2,yy,w,fh*f-3,mx(col,(0,0,0),.12 if k%2 else 0),4)
        for i in range(6):
            on=r.random()<.8
            if f>.6: g.rect(x-w/2+w*(.06+i*.152),yy+fh*.24,w*.1,fh*.42,(255,232,150) if on else mx(col,(0,0,0),.4),2)
def lab(g,s,x,y,z=50,col=INK,tc=WHITE,u=1.,maxw=None):
    if u<=0: return
    if maxw and g.tw(s,z)+z*1.1>maxw: z*=maxw/(g.tw(s,z)+z*1.1)
    with g.at(x,y,0,cl(u,.01,1.15)): pill(g,0,0,s,z,col,tc)
def cross(g,x,y,r,u,w=26): g.line(x-r,y-r,x-r+2*r*cl(u*2),y-r+2*r*cl(u*2),RED,w) if u>0 else None; g.line(x+r,y-r,x+r-2*r*cl(u*2-1),y-r+2*r*cl(u*2-1),RED,w) if u>.5 else None
def ghost(g,x0,y0,x1,y1,col=WHITE,a=.6):
    p=g.p(col,a,6); p.setPathEffect(skia.DashPathEffect.Make([22,18],0)); g.c.drawRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),40,40,p)
def money(v): return f'${v:,.0f}'
@functools.lru_cache(1)
def thumb():
    p='/home/claude/em5/thumb.jpg'
    try: return skia.Image.open(p) if os.path.exists(p) else None
    except Exception: return None
def s_end(g,t,d,A):
    bg(g,f_night); u=1-.12*(1-eo(t/.4)); im=thumb(); w,h=940,529
    signplate(g,540,300,700,'LAST STOP','EMPIRE MATH',num=None)
    with g.at(540,730,-1.5+math.sin(t*1.5)*.7,u):
        g.rect(-w/2-8,-h/2+4,w+32,h+32,(0,0,0),20,.4); g.rect(-w/2-16,-h/2-16,w+32,h+32,CREAM,18); g.rect(-w/2-6,-h/2-6,w+12,h+12,FOREST,10)
        if im: g.img(im,-w/2,-h/2,w,h)
        else: g.rect(-w/2,-h/2,w,h,(18,24,44),6); sub(g,0,0,640,150,sh=False)
    big(g,'FULL VIDEO',540,1110,124,SUN,maxw=940); big(g,'ON THE CHANNEL',540,1225,84,WHITE,maxw=940)
    g.rect(0,1396,W,12,(170,178,190)); subtrain(g,lp(-260,1340,(t/max(d,.1))),1398,360,t)
# ================= S1 metade do tamanho =================
def s_half(g,t,d,A):
    bg(g,f_kit); g.grad(0,1090,W,330,(206,212,216),(120,128,140)); g.rect(0,1090,W,16,WHITE,0,.8)
    tl=A('Last')-.25; t4=A('four')-.25; tk=A('Six')-.35; hit=tk+.22; cutd=t>hit; sk=math.sin(t*60)*12*math.exp(-(t-hit)*8) if cutd else 0
    fl=cl(abs(t-tl)/.22) if tl<90 else 1; signplate(g,540,305,760,'IN 2008' if t<tl else 'LAST SPRING',u=max(fl,.05))
    if t<t4: big(g,'$5' if t<tl else '$ ?',540,590,330,FOREST,1,rot=-3+math.sin(t*2)*1.5,sc=WHITE,st=14)
    else: big(g,'$4.99',540,590,250,FOREST,UP(t,t4),rot=-3,sc=WHITE,st=14)
    y=960+sk
    if not cutd: sub(g,540,y,960,t=t+.5,face='happy'); ruler(g,60,1130,960,12,84,1 if t<A('Twelve')-.4 or t>tl else cl(.15+(t-A('Twelve')+.4)/.6))
    else:
        q=t-hit; ghost(g,560,y-180,1016,y+98,INK,.45); sub(g,540,y,960,cut=(0,.5),face=None); eyes(g,300,y-120,24,'worry',t)
        if q<1.2:
            with g.at(780+q*560,y-math.sin(cl(q/.9)*math.pi)*330+q*q*500,q*260): sub(g,-240,0,960,cut=(.5,1),sh=False)
        ruler(g,60,1130,480,6,84)
    if tk-.5<t<hit+.6: v=cl((t-tk)/.22); knife(g,lp(620,540,v),lp(420,1060,v**2) if t<hit else 1060-(t-hit)*900,1.1,-70)
    if t<A('Twelve')-.1: big(g,'BOUGHT THIS',540,1322,104,INK,sc=WHITE,st=10)
    if A('Twelve')-.1<t<tl: big(g,'12 INCHES',540,1322,120,SUN,UP(t,A('Twelve')-.1),st=10)
    if tl<A('sub')-.1<t<tk: lab(g,'SUB OF THE DAY',540,1322,72,FOREST,WHITE,UP(t,A('sub')-.1))
    if cutd: big(g,'6 INCHES',540,1322,130,RED,UP(t,hit+.1),sc=WHITE,st=12)
def s_infl(g,t,d,A):
    bg(g,f_sky); a5=A('five')-.6; a7=A('seven')-.1; e=ez((t-a5)/max(.5,a7-a5)); r=random.Random(5)
    for k in range(9): hh=r.uniform(150,380); x=k*124-10; yy=1420+e*330; g.rect(x,yy-hh,112,hh,(70,120,140)); [g.rect(x+16+i*30,yy-hh+20+j*44,18,24,(255,232,150),2) for i in range(3) for j in range(int(max(0,(1410-yy+hh)//44)))]
    g.rect(0,1420,W,120,(24,30,46)) if False else None
    plat(g) if e>0 else None
    y=lp(30,-10,e)+math.sin(t*1.7)*10; R_=lp(150,215,ez(t/1.2)*.5+e*.5); 
    for sx in (-1,1): g.line(540+sx*30,490+y+R_,540+sx*300,935+y,INK,5)
    balloon(g,540,470+y,R_,t,'INFLATION',face='happy'); sub(g,540,1010+y,760,t=t,sh=False)
    v=5+2.87*e; big(g,f'${v:.2f}',540,1270,220,FOREST if t<a7 else RED,1 if t<a7 else 1+.12*math.exp(-(t-a7)*5)*math.sin((t-a7)*20),sc=WHITE,st=14)
    lab(g,str(int(lp(2008,2026,e))),880,300,64,INK,SUN)
def s_tag12(g,t,d,A):
    bg(g,f_tile,(214,236,226)); t12=A('twelve')-.25; tp=A('Prices')-.2
    sw=math.sin(t*2.2)*1.2
    with g.at(540,190,sw):
        for x in (-330,330): g.line(x,-190,x,60,DST,10)
        g.rect(-460+10,50,920,520,(0,0,0),26,.3); g.rect(-460,40,920,520,(110,70,44),26); g.rect(-436,64,872,472,(28,40,44),16)
        g.text('OCTOBER PRICE GUIDE',0,130,50,SUN,'b',maxw=780); g.text('TURKEY FOOTLONG',0,222,72,WHITE,'bu',maxw=800)
        S='$12.99'
        for k,c in enumerate(S):
            x=-335+k*134; q=t-t12-k*.09; ch=c if q>.18 else '?'; 
            if c=='.' : ch='.'
            if c=='$': ch='$'
            g.rect(x-62,300,124,200,(8,12,16),12); g.text(ch,x,400,140,SUN if q>.18 else (150,150,120),'bu'); g.rect(x-62,398,124,4,(50,60,66))
    apron(g,840,1330,560,la=30,ra=60+20*math.sin(t*4),t=t,flip=-1); person(g,250,1330,560,(200,90,60),1,la=20 if t<t12 else 150,ra=20 if t<t12 else 150,t=t)
    g.grad(0,1230,W,190,(150,96,60),(96,58,38)); g.rect(0,1222,W,20,(220,170,110)); j=abs(math.sin(cl((t-t12)/.6)*math.pi*2))*40 if t>t12 else 0
    sub(g,540,1160-j,560,face='shifty' if t>t12 else 'happy',t=t)
    if t>tp: 
        for k in range(3): ms(g,220+k*320,1412,215,name=['$ ?','$ ??','$ ?'][k],u=UP(t,tp+k*.2))
def s_whyno(g,t,d,A):
    bg(g,f_dark); a1=A('tried')-.15; a2=A('Twice')-.15; to=A('owners')-.35; tm=A('numbers')-.2
    if t<to:
        q1=cl((t-a1-.25)/.5); j=math.sin(cl((t-a1)/.5)*math.pi)*-40
        big(g,'BRING BACK',540,280,104,WHITE,maxw=960); big(g,'THE REAL ONE?',540,400,104,SUN,maxw=960)
        ex=a2+.35; 
        if t<ex: sh=math.sin(t*50)*10*math.exp(-(t-a1)*5) if t>a1 else 0; rays(g,540,800,SUN,.10,t); sub(g,540+sh,810,960,face='happy' if t<a1 else 'worry',t=t); ruler(g,60,960,960,12,76)
        else:
            q=t-ex
            for s,c in ((-1,(0,.5)),(1,(.5,1))):
                with g.at(540+s*q*160,810+q*q*700,s*q*50): sub(g,0,0,960,cut=c,sh=False)
        stamp(g,300,1190,'TRY 1',100,(t-a1)/.22,RED,-8); stamp(g,770,1190,'TRY 2',100,(t-a2)/.22,RED,6)
        if t<a1: ptag(g,540,1200,'$5',150,-4+math.sin(t*3)*3)
    else:
        u=eo((t-to)/.4); apron(g,lp(-300,270,u),1400,840,t=t,la=20,ra=20 if t<tm else 80); g.rect(0,1150,W,270,(120,76,48)); g.rect(0,1140,W,22,(210,160,104)); [g.rect(k*180+20,1200,140,190,(96,58,38),10) for k in range(6)]; reg(g,760,1142,470,eo((t-tm)/.2),'$5' if t<tm else '$0')
        si(g,lp(1300,760,u),760,420) if t<tm else None
        if t>tm:
            for k in range(3): q=t-tm; a=t*3+k*2.1; x=760+math.cos(a)*120*cl(q); yy=700-q*70-k*60+math.sin(a*1.3)*30; f=abs(math.sin(t*16+k)); [g.oval(x+(s-1)*24*f/1.0+ (0 if s else 0),yy-14,24*f+3,26,(220,206,170)) for s in (0,1)] ; g.line(x,yy-10,x,yy+12,(110,90,60),5)
        big(g,'NO MONEY' if t>tm else 'MANY OWNERS',540,290,130,RED if t>tm else WHITE,UP(t,tm if t>tm else to+.05),maxw=960,sc=WHITE,st=10 if t>tm else 0); big(g,'IN IT',540,430,130,RED,UP(t,tm+.15),sc=WHITE,st=10)
# ================= S2 / S6 duelos =================
JM=(196,92,36)
def s_vs(g,t,d,A):
    g.grad(0,0,W,H,(20,112,84),(8,60,46)); g.poly([(0,900),(W,700),(W,H),(0,H)],JM); g.poly([(0,880),(W,680),(W,712),(0,912)],CREAM); [g.poly([(k*150-100,1500),(k*150-40,1500),(k*150+260,700),(k*150+200,700)],WHITE,.04) for k in range(9)]; plat(g)
    tn=A('nineteen')-.4; tj=A('thirty-two')-.4; q=t<tn
    g.text('SUBWAY',290,235,84,WHITE,'b',sh=5); g.text("JERSEY MIKE'S",735,1355,76,WHITE,'b',sh=5,maxw=620)
    if q:
        ms(g,290,690,480,rot=math.sin(t*2.4)*1.5); ms(g,790,1290,480,name='HOAGIES',rot=-math.sin(t*2.4)*1.5); big(g,'WHO',800,330,140,SUN); big(g,'SELLS',800,460,120,SUN); big(g,'MORE?',800,580,120,SUN); si(g,250,1110,440,-8+math.sin(t*3)*3); ptag(g,250,1275,'$ ? ? ?',72,3)
    else:
        for k in range(19): ms(g,96+(k%7)*148,418+(k//7)*132,138,u=UP(t,tn+k*.045,.3))
        big(g,'~19,000',775,238,104,SUN,UP(t,tn+.3),maxw=520); lab(g,'1 shop = 1,000 stores',270,1050,38,INK,WHITE,UP(t,tn+.7))
        if t>tj-.3: [ms(g,430+k*230,1290,210,name='HOAGIES',u=UP(t,tj+k*.12,.3)) for k in range(3)]
        big(g,'~3,200',800,1000,110,SUN,UP(t,tj+.3))
        if t<tj: ms(g,790,1290,360,name='HOAGIES')
    k=1+.06*math.sin(t*6)
    if q:
        with g.at(540,795,-8,k): g.circ(6,8,112,(0,0,0),.4); g.circ(0,0,112,INK); g.text('VS',0,0,110,SUN,'bu')
def stack(g,x,y,w,h,seed=1):
    n=int(h/18); r=random.Random(seed)
    for k in range(n): yy=y-k*18; dx=r.uniform(-9,9); g.rect(x-w/2+dx,yy-17,w,17,(104,160,108) if k%2 else (130,186,132),4); g.rect(x-22+dx,yy-17,44,17,(240,196,80))
    return y-n*18
def s_till(g,t,d,A):
    bg(g,f_dark,(24,44,84),(10,18,42)); t1=A('four')-.3; t2=A('one')-.3; tj=A('average',1)-.2; a=eo((t-t1)/.8); b=eo((t-t2)/1.2)
    big(g,'INSIDE THE REGISTER',540,240,80,WHITE,maxw=960); g.text('average sales per store, per year',540,330,46,LIME,'m')
    for x,v,tt,s,n,c in ((285,a*.49,t1,'$490K','SUBWAY',FOREST),(795,b*1.4,t2,'$1.4M',"JERSEY MIKE'S",JM)):
        op=eo((t-(tt-.5))/.3); reg(g,x,1290,400,op,s if t>tt+.2 else '$ ?',c); lab(g,n,x,1378,46,INK,WHITE,maxw=460)
        if v>0: top=stack(g,x,1000,300,v*320); big(g,s,x,top-85,120,SUN,UP(t,tt+.35),maxw=440)
    for x,tt in ((285,t1),(795,t2)):
        if t<tt: ghost(g,x-170,560,x+170,985,WHITE,.5); g.text('?',x,770+math.sin(t*4+x)*12,260,SUN,'bu',a=.85)
def s_one3(g,t,d,A):
    bg(g,f_diag,(120,206,176),(104,192,162)); t0=A('nearly')-.4; ts=[t0,t0+.4,A('three')-.2]; n=sum(cl((t-x)/.3) for x in ts); an=lp(-9,2,cl(n/3)) + math.sin(t*3)*.8
    big(g,'1 STORE',540,250,130,FOREST,sc=WHITE,st=10); big(g,'= ALMOST 3' if t>ts[2]+.1 else '= ?',540,390,130,RED,UP(t,ts[2]+.1) if t>ts[2]+.1 else 1,sc=WHITE,st=10)
    g.poly([(540,1130),(400,1400),(680,1400)],FOREST); g.circ(540,1130,34,SUN)
    with g.at(540,1130,an):
        g.rect(-480,-34,960,34,(120,74,44),10); 
        with g.at(-285,-34): ms(g,0,0,360,name='HOAGIES'); lab(g,"JERSEY MIKE'S",0,-355,44,INK,WHITE)
        for k in range(3):
            u=cl((t-ts[k])/.3)
            if u>0: ms(g,300,-34-k*182-(1-bnc(u))*500,215)
        if n>2.9: lab(g,'3 SUBWAYS',300,-34-3*182-50,44,INK,WHITE,UP(t,ts[2]+.3))
def s_dir(g,t,d,A):
    bg(g,f_night); tj=A('added')-.2; t2=A('two')-.2; tl=A('lost')-.3; t7=A('seven')-.2; g.rect(0,190,W,600,JM,0,.55); g.rect(0,790,W,8,CREAM)
    g.text("JERSEY MIKE'S",60,245,58,WHITE,'b','l'); g.text('2025',1020,245,58,SUN,'bu','r')
    for k in range(8): ms(g,150+(k%4)*260,545+(k//4)*215,235,name='HOAGIES',u=1 if k<2 else UP(t,tj+(k-2)*.13,.3))
    e=eo((t-t2)/.7); 
    if e>0: big(g,f'+{238*e:.0f}',540,520,250,LIME,UP(t,t2),st=16)
    g.text('SUBWAY',60,860,58,WHITE,'b','l')
    for k in range(8): off=t>tl+k*.12; ms(g,150+(k%4)*260,1155+(k//4)*225,235,on=not off,closed=off,rot=(math.sin(t*50+k)*3 if off and t<tl+k*.12+.25 else 0))
    e=eo((t-t7)/.7)
    if e>0: big(g,f'-{729*e:.0f}',540,1140,260,(255,84,74),UP(t,t7),st=16)
# ================= S3 o sanduiche fatiado =================
CUTS=[0,.40,.48,.525,.85,1.]; SX,SY,SL=290,795,1080
YF=lambda f: SY-SL/2+SL*f
def piece(g,a,b,dx=0,dy=0,sc=1.,al=1.,rot=0):
    """fatia (a,b) do footlong vertical; gira/escala em torno do proprio centro"""
    if al<=0: return
    m=YF((a+b)/2)
    with g.at(SX+dx+30,m+dy,rot,sc),g.al(al): g.rect(-164,(YF(a)-m)+8,360,YF(b)-YF(a)+6,(0,0,0),30,.22); sub(g,-30,SY-m,SL,250,90,cut=(a,b),sh=False)
def chop(g,t,f,a):
    """faca corta na fracao f no instante a"""
    q=t-a
    if -.55<q<.45: u=ez((q+.55)/.4); v=ez((q-.0)/.4); knife(g,lp(900,330,u)+v*700,YF(f)+12-(26*abs(math.sin(q*26)) if q<0 else 0),1.05)
def icon(g,k,x,y,s):
    if k=='w': person(g,x,y+s*.6,s*1.25,SUN,1,hat='cap',legs=FOREST)
    if k=='r': g.poly([(x-s*.6,y),(x,y-s*.58),(x+s*.6,y)],RED); g.rect(x-s*.44,y-s*.02,s*.88,s*.56,CREAM); g.rect(x-s*.13,y+s*.16,s*.26,s*.38,(120,74,44)); g.rect(x+s*.2,y+s*.12,s*.16,s*.16,BLUE)
    if k=='p': g.circ(x,y,s*.58,INK); g.poly([(x+s*.1,y-s*.46),(x-s*.28,y+s*.08),(x-s*.02,y+s*.08),(x-s*.1,y+s*.46),(x+s*.28,y-s*.1),(x+s*.02,y-s*.1)],SUN)
    if k=='c': 
        with g.at(x,y,-10): g.grad(-s*.62,-s*.4,s*1.24,s*.8,BLUE,(20,50,120),12); g.rect(-s*.62,-s*.22,s*1.24,s*.16,INK); g.rect(-s*.5,s*.1,s*.3,s*.16,SUN,4)
def s_cut0(g,t,d,A):
    bg(g,f_wood); ts=A('see')-.2; piece(g,0,1,rot=math.sin(t*2)*.5); eyes(g,SX+110,470,28,'happy' if t<ts else 'worry',t+.5)
    ptag(g,800,370,'$4.99',112,-5+math.sin(t*2.6)*3,u=1 if t<A('four')-.1 else 1+.15*math.sin(cl((t-A('four')+.1)/.4)*math.pi))
    for k,s in enumerate(('WHO','GETS','PAID?')): big(g,s,790,620+k*150,150 if k<2 else 134,SUN if k==2 else WHITE,1 if t<ts else 1+.1*math.sin(cl((t-ts-k*.12)/.3)*math.pi))
    for k,f in enumerate(CUTS[1:-1]):
        if t>ts+k*.12: g.line(130,YF(f),515,YF(f),RED,9)
    knife(g,lp(800,770,ez((t-ts)/.5)),1180+math.sin(t*3)*24-lp(0,420,ez((t-ts)/.6)) if False else 1230+math.sin(t*3)*20,.88,-4+math.sin(t*3)*4)
def s_cut1(g,t,d,A):
    bg(g,f_wood); tc=.45; q=eo((t-tc-.05)/.5); t2=A('two')-.2; to=A('owner')-.25
    piece(g,.40,1); ghost(g,150,YF(0)+6,520,YF(.40)-10,WHITE,.7*q); piece(g,0,.40,dx=470*q,rot=3*math.sin(t*2)*q); chop(g,t,.40,tc)
    r=random.Random(3)
    for k in range(9):
        u=(t-A('food')-k*.05)/.9
        if 0<u<1: x=780+r.uniform(-1,1)*300*eo(u); y=480-math.sin(u*math.pi)*170+u*u*420*r.uniform(.5,1); [g.circ(x,y,34,TOM),g.circ(x,y,20,(244,120,96))] if k%3==0 else (g.poly([(x-34,y+20),(x+34,y+20),(x,y-34)],CHE) if k%3==1 else g.oval(x-40,y-18,80,36,LETT))
    if t>t2: (big(g,'$2',790,840,230,SUN,UP(t,t2),rot=-3),g.text('ABOUT',790,690,64,WHITE,'bu'))
    big(g,'FOOD',790,840 if t<t2 else 1000,110,WHITE,UP(t,A('food')-.1))
    if t>to: apron(g,650+0*t,1400,360,t=t,ra=100+math.sin(t*5)*15,flip=1); lab(g,'2018',900,1180,64,INK,SUN,UP(t,A('2018')-.2)); u=UP(t,A('three')-.2); [ms(g,800+k*100,1395,96,u=u) for k in range(3)]
def s_cut2(g,t,d,A):
    bg(g,f_wood); a=.35; fd=A('forty')-.25; ta=A('Advertising')-.1; tw=A('another')+.05; ghost(g,150,YF(0)+6,520,YF(.40)-10,WHITE,.5)
    piece(g,.525,1); hx=800; q=ez((t-a-.1)/.7); eat=cl((t-a-.85)/.25)
    g.rect(590,186,430,714,(0,0,0),20,.25); hq(g,hx,900,560,t,'happy' if t>a+1 else 'shifty')
    if t>fd: big(g,'40¢',800,985,140,SUN,UP(t,fd),rot=-3)
    g.text('8% ROYALTY' if t<fd else '',800,1000,64,WHITE,'bu',maxw=420,a=ez((t-A('eight')+.2)/.3))
    if eat<1: piece(g,.40,.48,dx=lp(0,hx-320,q),dy=lp(0,560-YF(.44),q)-math.sin(q*math.pi)*60,sc=lp(1,.75,q)*(1-eat))
    chop(g,t,.48,a)
    # outdoor
    b=UP(t,ta-.3); 
    if b>0:
        with g.at(800,1230,0,b): g.rect(-150,60,24,110,DST); g.rect(126,60,24,110,DST); g.rect(-225,-125,450,215,INK,14); g.rect(-210,-110,420,185,(255,120,80),8); g.text('ADS',0 if t<tw+.3 else -105,-18,100 if t<tw+.3 else 76,WHITE,'bu'); [g.circ(-190+k*95,-138,10,SUN if int(t*5+k)%2 else WHITE) for k in range(5)]
    q2=ez((t-ta-.2)/.55)
    if q2<1: piece(g,.48,.525,dx=lp(0,520,q2),dy=lp(0,1210-YF(.5),q2)-math.sin(q2*math.pi)*80,sc=lp(1,.6,q2))
    chop(g,t,.525,ta)
    big(g,'22¢',905,1212,96,SUN,UP(t,tw+.3))
def s_cut3(g,t,d,A):
    bg(g,f_wood); P=[('w','WORKERS',A('workers')-.25),('r','RENT',A('rent')-.25),('p','POWER',A('power')-.25),('c','CARD FEES',A('card')-.25)]; w=(CUTS[4]-CUTS[3])/4
    piece(g,.85,1); apron(g,300,800,540,t=t,la=20,ra=70+20*math.sin(t*4)); g.rect(150,800,350,6,(110,70,44),3,.5)
    for k,(ic,s,a) in enumerate(P):
        f=CUTS[3]+k*w; q=ez((t-a)/.5); y=300+k*285; u=UP(t,a+.15)
        g.rect(568,y-84,456,250,(40,24,18),26,.45 if t<a else .75); g.text('?',796,y+40,120,WHITE,'bu',a=.35) if t<a else None
        piece(g,f,f+w,dx=lp(0,398,q),dy=lp(0,y+90-YF(f+w/2),q),sc=lp(1,.62,q))
        if u>0: big(g,s,796,y-34,62,SUN,u,maxw=410,sh=4)
        if u>0:
            with g.at(925,y+76,0,cl(u,.01,1.2)): icon(g,ic,0,0,100)
        chop(g,t,f+w,a) if t<a+.12 else None
def s_cut4(g,t,d,A):
    bg(g,f_wood); tv=A('over')-.2; t9=A('four',1)-.2; tl=A('had')-.35; q=ez((t-tl)/.6)
    if t<tl:
        for a,b in zip(CUTS[:-2],CUTS[1:-1]): piece(g,a,b,dx=math.sin(t*3+a*9)*5)
        g.rect(150,YF(0),390,SL*.85,(120,10,16),40,.42*ez((t-.2)/.5)); u=ez((t-.2)/.6); g.curve([(560,YF(0)+10),(600,YF(0)+10),(600,YF(.85)-10),(560,YF(.85)-10)] if False else [(560,YF(0)+14),(600,YF(0)+14),(600,YF(.5)),(600,YF(.85)-14),(560,YF(.85)-14)],WHITE,12,1,u)
        big(g,'HIS TOTAL',820,440,72,WHITE,1,maxw=390); big(g,'OVER',820,600,120,SUN,UP(t,tv)); big(g,'$4',820,790,250,SUN,UP(t,tv+.15)); ptag(g,830,1060,'$4.99',92,4,CREAM,INK,UP(t,t9)); g.text('SALE PRICE',820,1185,46,WHITE,'b',a=ez((t-t9)/.3))
        piece(g,.85,1)
    else:
        g.rect(0,0,W,1420,(30,14,8),0,.84*q); piece(g,0,.85,dx=-700*q); big(g,'LESS THAN',540,300,130,WHITE,UP(t,tl+.1),maxw=940); big(g,'$1',540,540,330,SUN,UP(t,tl+.3),rot=-4)
        rays(g,720,1080,SUN,.10*q,t); piece(g,.85,1,dx=lp(0,400,q),dy=lp(0,1090-YF(.925),q)+math.sin(t*2)*8*q,sc=lp(1,1.35,q)); apron(g,lp(-250,260,eo((t-tl)/.5)),1400,640,t=t,la=20,ra=95); lab(g,'LEFT FOR HIM',740,1310,56,FOREST,WHITE,UP(t,A('left')-.1))
def s_cut5(g,t,d,A):
    bg(g,f_dark,(110,26,34),(40,10,20)); tg=A('gets')-.3; tz=A('slice',1)-.1; e=ez((t-A('even'))/max(.4,tz-A('even')+.25)); big(g,'THE CATCH',540,270,130,SUN,1)
    hq(g,290,1180,640,t,'happy' if t>tg else 'shifty'); apron(g,800,1180,620,t=t,la=20,ra=25 if t<tz else 120+math.sin(t*8)*10); g.rect(0,1140,W,280,(120,76,48)); g.rect(0,1128,W,22,(214,164,108))
    for x in (290,800): g.oval(x-210,1150,420,96,(0,0,0),.25); g.oval(x-210,1136,420,96,WHITE); g.oval(x-150,1152,300,58,(222,226,232))
    q=bnc((t-tg)/.6)
    if t>tg: 
        with g.at(290,1140-(1-q)*600,0): sub(g,0,0,1000,170,cut=(.42,.58),sh=False)
        lab(g,'ALWAYS',290,1310,72,FOREST,WHITE,UP(t,tg+.5))
    k=1-e
    if k>.02:
        with g.at(800,1140,0): sub(g,0,0,1000,170,cut=(.5-.13*k,.5+.13*k),sh=False)
    if t>tz: big(g,'$0',800,1310,130,(255,84,74),UP(t,tz+.1),sc=WHITE,st=8)
    else: lab(g,'MAYBE',800,1310,72,INK,WHITE,UP(t,.7))
# ================= S4 o inventor =================
def palm(g,x,y,h):
    g.curve([(x,y),(x+h*.06,y-h*.5),(x+h*.02,y-h)],(150,100,60),h*.06)
    for a in (-160,-125,-60,-20,20,200): q=math.radians(a); g.curve([(x+h*.02,y-h),(x+math.cos(q)*h*.22,y-h+math.sin(q)*h*.22-h*.05),(x+math.cos(q)*h*.4,y-h+math.sin(q)*h*.2+h*.1)],(40,140,90),h*.05)
def s_guy(g,t,d,A):
    tb=A('boardroom')-.1; tg=A('came')-.15; th=A('hospital')-.35; t2=A('two')-.25
    if t<tg:
        bg(g,f_dark,(112,136,196),(44,60,118)); big(g,'$5 FOOTLONG',540,300,124,SUN,maxw=940,st=10); big(g,'WHOSE IDEA?',540,440,104,WHITE,maxw=900,st=10)
        for k in range(5): person(g,140+k*200,1230,560,(24,28,46),k%4,tie=[RED,SUN,LIME,RED,SUN][k],la=20,ra=20+(30*abs(math.sin(t*3+k)) if k%2 else 0),t=t+k)
        g.oval(-140,1010,1360,420,(110,66,42)); g.oval(-140,985,1360,400,(156,98,60)); plat(g); sub(g,540,1180,760,t=t+.5,face='happy'); cross(g,540,900,300,(t-tb)/.35,46) if t>tb else None
    else:
        bg(g,f_sky,(255,170,120),(255,232,190)); q=t-tg
        if t>th: 
            u=ob((t-th)/.45); hh=780*u; g.rect(190,1400-hh,700,hh,(240,246,250),10); [g.rect(235+i*110,1400-hh+190+j*110,70,64,(130,190,220),4) for i in range(6) for j in range(int(max(0,(hh-220)/110)))]; [(g.rect(x-62,1400-hh+30,124,124,WHITE,14),g.rect(x-16,1400-hh+44,32,96,RED),g.rect(x-48,1400-hh+76,96,32,RED)) for x in (290,790)]
        palm(g,70,1400,640); palm(g,1000,1400,560); 
        for k,x in enumerate((210,870)): ms(g,x,1405,330,u=UP(t,t2+k*.2))
        u=ob(q/.45); apron(g,540,1400+(1-u)*900,860,t=t,la=165,ra=165,skin=0); sub(g,540,500+(1-u)*900,760,t=t,rot=math.sin(t*3)*2,sh=False)
        big(g,'THIS GUY' if t<th else 'MIAMI HOSPITAL',540,270,130,FOREST,UP(t,tg+.1),sc=WHITE,st=12,maxw=940)
def s_slow(g,t,d,A):
    bg(g,f_tile,(204,214,236),(60,70,130)); tn=A('Stuart')-.2; tw=A('Weekends')-.2; ts=A('slow')-.3
    big(g,'2004' if t<tw else 'WEEKENDS:',540,280,120,(40,50,110),1 if t<tw else UP(t,tw),sc=WHITE,st=10,maxw=940)
    if t>ts: big(g,'SLOW',540,412,120,RED,UP(t,ts),sc=WHITE,st=12)
    cx,cy=230,620; g.circ(cx+6,cy+8,140,(0,0,0),.25); g.circ(cx,cy,140,INK); g.circ(cx,cy,122,WHITE); [g.line(cx+math.cos(k*math.pi/6)*100,cy+math.sin(k*math.pi/6)*100,cx+math.cos(k*math.pi/6)*112,cy+math.sin(k*math.pi/6)*112,INK,6) for k in range(12)]; a=t*3.2; g.line(cx,cy,cx+math.sin(a)*92,cy-math.cos(a)*92,INK,9); g.line(cx,cy,cx+math.sin(a/12)*60,cy-math.cos(a/12)*60,RED,12)
    for k,s in enumerate(('SAT','SUN')): u=1 if False else UP(t,.5+k*.3); \
        [paper(g,600+k*260,620,210,230,-3+k*6),g.rect(496+k*260,506,210,60,RED,6),g.text(s,600+k*260,650,74,INK,'bu')] if u>.5 else None
    apron(g,620,1330,560,t=t,skin=0,la=15,ra=140 if t<tw else 20); g.grad(0,1130,W,290,(150,96,60),(96,58,38)); g.rect(0,1118,W,22,(226,176,116))
    for k in range(3): sub(g,190+k*0+0,1075-k*62,260,seed=k,sh=k==0)
    lab(g,'STUART FRANKEL',620,1210,62,FOREST,WHITE,UP(t,tn))
    x=lp(1250,-200,((t-tw)/2.4)) if t>tw else -300; y=1372-abs(math.sin(t*5))*40
    with g.at(x,y,-t*260): [g.oval(-62+j*4,-62+j*9,124-j*8,124-j*18,(190,140,70),1,6) for j in range(6)]
def s_sign(g,t,d,A):
    bg(g,f_tile,(250,232,190),RED); t5=A('five')-.35; tb=A('buck')-.35; tr=A('liked')-.3; u=UP(t,t5)
    for x in (250,830): g.line(x,0,x,260,DST,12)
    g.rect(100,262,900,650,(0,0,0),30,.25); g.rect(90,250,900,650,(110,70,44),30); g.rect(116,276,848,598,CREAM,18); g.text('EVERY FOOTLONG',540,360,84,FOREST,'bu',maxw=780)
    if t<tr:
        if u>0: big(g,'$5',540,630,400,RED,u,rot=-3)
        else: g.curve([(330,700),(430,560),(520,720),(640,540),(760,690)],RED,34,1,lp(.3,1,ez(t/max(.3,t5))))
        if t>tb: 
            q=(t-tb); bill(g,810+q*50,860-math.sin(cl(q)*math.pi)*90+q*30,300,-12+q*20,'$1'); lab(g,'ABOUT $1 OFF',690,1065,66,INK,SUN,UP(t,tb+.2))
    else:
        q=t-tr; x=540; g.circ(x+8,642,232,(0,0,0),.25)
        with g.at(x,630,-360*(1-eo(q/.8)),cl(ob(q/.4),.01,1.1)): g.circ(0,0,230,SUN); g.circ(0,0,205,RED,1,14); g.text('5',0,0,330,RED,'bu')
        lab(g,'A ROUND NUMBER',700,1040,58,INK,SUN,UP(t,tr+.3))
    apron(g,250,1400,560,t=t,skin=0,la=20,ra=150 if t<tr else 18); sub(g,740,1290,560,t=t,face='happy')
def s_line(g,t,d,A):
    bg(g,f_sky,(255,196,120),(255,236,200)); tw=A('add')-.3; tm=A('money')-.45; g.poly([(300,1420),(1080,1420),(900,560),(620,560)],(190,176,170)); g.poly([(0,1420),(0,700),(W,520),(W,1420)],(214,200,186),.6)
    m=t>tm; big(g,'STILL MADE' if m else 'THE LINE WENT',540,240,84,FOREST,UP(t,tm) if m else 1,maxw=900,sc=WHITE,st=8); big(g,'MONEY' if m else 'OUT THE DOOR',540,340,84,RED,UP(t,tm if m else .35),maxw=900,sc=WHITE,st=8); shop(g,740,790,480,t=t)
    P=[]
    for k in range(13): f=k/12; x=850-f*420+math.sin(f*math.pi*3.2)*270*(.35+f*.65); y=830+f*f*560; P.append((k,x,y,190+f*300))
    for k,x,y,h in P:
        u=UP(t,k*.14-.5 if k>6 else -1,.3)
        if u>0: person(g,x,y+(1-min(u,1))*80+(-abs(math.sin(t*5+k))*8),h*cl(u,.2,1.05),[BLUE,RED,LIME,(130,80,170),SUN,TEAL][k%6],k%4,la=15+10*math.sin(t*3+k),ra=20 if k%3 else 120+20*math.sin(t*6),t=t+k)
    if t>tw:
        for k in range(2): u=eo((t-tw-k*.2)/.4); apron(g,lp(-250,140+k*170,u),1405,520,t=t+k,skin=[1,0][k],ra=100+20*math.sin(t*5+k),walk=u<1); 
        lab(g,'+2 WORKERS',250,815,54,INK,SUN,UP(t,tw+.3)) if t<tm else None
    if t>tm: 
        for k in range(9): q=((t-tm)*.7+k/9)%1; coin(g,740+math.sin(k*2.3)*280,640-q*230,40,'$',math.cos(t*7+k),GOLD,1-q)
def s_no(g,t,d,A):
    bg(g,f_dark,(66,40,88),(26,16,44)); tv=A('voted')-.1; tn=A('no')-.1; tc=A('changed')-.1; yes=t>tc
    tk=A('marketing')-.2; big(g,'THE PITCH' if t<tk else 'THE VOTE',540,270,120,WHITE,1 if t<tk else UP(t,tk)); lab(g,"OWNERS' MARKETING BOARD",540,378,50,INK,SUN,UP(t,A('marketing')-.2),maxw=900)
    for k in range(5):
        x=140+k*200; a=(tc if yes else tn)-.1+k*.06; person(g,x,1230,520,[SLATE,(120,60,50),TEAL,(90,80,50),SLATE][k],(k+1)%4,tie=[RED,None,SUN,None,LIME][k],la=15,ra=165 if t>tv else 20,t=t+k)
        if t>tv: 
            u=UP(t,tv+k*.06); s='YES' if t>a and yes else ('NO' if t>a or yes else '?'); f=cl(abs(t-a)/.14); X=x+40+(k==0)*20-(k==4)*20; Y=770-(k%2)*90; g.line(X,Y+80,X-12,960,(180,130,80),14)
            with g.at(X-20,Y,0,cl(u,.01,1.1)): g.c.scale(max(f,.06),1); g.circ(0,0,92,{'YES':GREEN,'NO':RED,'?':DST}[s]); g.circ(0,0,80,WHITE,1,6); g.text(s,0,0,62,WHITE,'bu')
    g.grad(0,1100,W,320,(156,98,60),(96,58,38)); g.rect(0,1090,W,22,(226,176,116)); sub(g,540,1240,lp(300,700,eo(t/.4)),t=t,face='happy' if yes or t<tn else 'worry')
    if tn+.25<t<tc: stamp(g,540,514,'VOTED DOWN',60,(t-tn-.25)/.22,RED,-6)
    if yes: stamp(g,540,514,'OK, FINE. YES',58,(t-tc-.3)/.22,GREEN,-5)
def s_bn(g,t,d,A):
    bg(g,f_diag); tn=A('national')-.2; t3=A('three')-.3; k=0; n=int(cl(t/max(1,t3))*28)+1; rays(g,540,560,WHITE,.25,t) if t>t3 else None; rain(g,t,9,40,1040,200,1400,130,3) if t>t3 else None
    for row in range(5):
        for i in range(5-row):
            x=540+(i-(4-row)/2)*206; y=1355-row*82; q=t/max(1,t3-.2)*15-k
            if q>0 or k<5: v=bnc(q*.6) if k>=5 else 1; si(g,x,y-(1-v)*300,212,a=cl(v*2+.2))
            k+=1
    if t<t3:
        big(g,'GOING' if t<tn else 'ABOUT',540,290,110,FOREST); big(g,'NATIONAL' if t<tn else '1 YEAR',540,430,150,RED,1 if t<tn else UP(t,tn),sc=WHITE,st=12); 
        for k in range(12): on=k<=cl(t/max(1,t3))*12; x=145+(k%6)*158; y=600+(k//6)*140; g.rect(x-64,y-56,128,112,WHITE,12); g.rect(x-64,y-56,128,30,FOREST if on else DST,8); g.text(str(k+1),x,y+20,56,INK if on else (190,190,190),'bu')
    else:
        big(g,'$3.8',540,430,280,FOREST,UP(t,t3),rot=-3,sc=WHITE,st=16); big(g,'BILLION',540,660,170,RED,UP(t,A('billion')-.2),rot=-3,sc=WHITE,st=14,maxw=900); lab(g,'OF $5 FOOTLONGS',540,840,60,INK,SUN,UP(t,A('billion')+.4))
# ================= S5 lojas x lucro =================
def s_dark(g,t,d,A):
    bg(g,f_night); td=A('two')-.35; tl=.15
    if t<td:
        big(g,'-729',540,350,290,(255,84,74),1+.05*math.exp(-t*4)*math.sin(t*30),sc=WHITE,st=14); big(g,'SUBWAYS IN 2025',540,540,80,WHITE,maxw=920); r=random.Random(3); o=list(range(12)); r.shuffle(o)
        for k in range(12): off=t>.5+o[k]*max(.1,(td-.9)/12) or o[k]<3; ms(g,200+(k%3)*340,845+(k//3)*188,226,on=not off,closed=off)
    else:
        c=(t-td)*1.3; g.rect(0,190,W,1230,(255,170,90),0,.25*max(0,math.sin(c*math.pi*2-1.2))); big(g,'2 A DAY',540,290,190,SUN,UP(t,td),maxw=940)
        for k in range(2): off=t>td+.55+k*.4; ms(g,540,870+k*510,560,on=not off,closed=off,rot=math.sin(t*50)*2 if off and t<td+.8+k*.4 else 0)
def s_up(g,t,d,A):
    bg(g,f_night); t6=A('six')-.3; tp=A('profit')-.3; e=eo((t-t6)/.9); u=eo((t+.15)/.6); rays(g,540,900,SUN,.08,t)
    for k,x in enumerate((130,310,770,950)): ms(g,x,1405,220,on=0,closed=True)
    rain(g,t,16,60,1020,520,1400,130,5,.4); hq(g,540,1400+(1-u)*700,lp(640,700,e),t+.5,'happy',on=1)
    if t>t6: big(g,f'${689*e:.0f}M',540,300,230,LIME,UP(t,t6),st=14,maxw=960); big(g,'PROFIT',540,460,110,WHITE,UP(t,tp))
    else: big(g,'SAME YEAR',540,300,140,WHITE,maxw=940)
def s_how(g,t,d,A):
    bg(g,f_sky); tr=A('restaurants')-.4; to=A('owners')-.3; te=A('rent')-.35; tc=A('crew')-.35; y=math.sin(t*2)*8
    [g.circ(250+dx,590+dy+y,r,WHITE) for dx,dy,r in ((-150,10,70),(-60,-10,90),(50,0,95),(150,14,70))]; hq(g,250,560+y,320,t,'shifty')
    if t<tr: big(g,'HOW?',760,380,150,RED,1+.05*math.sin(t*6),sc=WHITE,st=12)
    else: big(g,"DOESN'T RUN",745,330,64,RED,UP(t,tr),maxw=500,sc=WHITE,st=8); big(g,'THE STORES',745,420,64,RED,UP(t,tr+.1),maxw=500,sc=WHITE,st=8)
    g.line(360,700,450,800,INK,8,.5) if t<tr else cross(g,430,762,46,(t-tr)/.3,18)
    shop(g,560,1245,500,t=t); apron(g,900 if t>to else 1300,1250,430,t=t,ra=20,la=120,skin=1) if t>to else None; lab(g,'LOCAL OWNER',800,755,52,FOREST,WHITE,UP(t,to))
    if t>te-.3: 
        u=UP(t,te-.3)
        with g.at(150,1310,0,cl(u,.01,1.1)): icon(g,'r',0,0,150)
        big(g,'RENT',355,1330,72,RED,UP(t,te),sc=WHITE,st=8)
    if t>tc-.3:
        for k in range(2): person(g,925+k*85,1405,225*cl(UP(t,tc-.3+k*.1),.05,1.1),SUN,k+1,hat='cap',t=t+k,ra=100+math.sin(t*7+k)*20)
        big(g,'CREW',735,1335,72,RED,UP(t,tc),sc=WHITE,st=8)
    for k in range(5): fly(g,t,te+k*.3,(560,1080),(150,1270)); fly(g,t,tc+k*.3,(660,1080),(960,1290))
def s_eight(g,t,d,A):
    bg(g,f_dark); t8=A('eight')-.3; tn=A('Not')-.15; ts=A('Sales',1)-.15; q=eo((t-t8-.35)/.6)
    big(g,'8%',300,350,250,SUN,UP(t,t8) if t>t8 else 0); g.text('OF',560,300,1,WHITE)
    if t<t8: big(g,'THE CUT',420,330,130,WHITE,maxw=640)
    for k in range(25):
        y=1385-k*30; top=k>=23; x=300+(q*330 if top else 0); y-=q*0 if not top else q*60; g.rect(x-190+8,y-26,380,28,(0,0,0),5,.25); g.rect(x-190,y-28,380,26,SUN if top and q>0 else (130,186,132) if k%2 else (104,160,108),5); g.rect(x-30,y-28,60,26,(236,226,180))
    a=eo((t-t8)/.35); X=lp(1300,840,a)+0*q; Y=600
    g.line(X+30,Y+10,1200,Y-160,(48,60,96),120); g.rect(X-20,Y-60,70,130,WHITE,14); g.circ(X-50,Y,64,SKIN[0]); [g.line(X-70,Y-30+j*26,X-140,Y-34+j*28,SKIN[0],26) for j in range(3)]; lab(g,'HQ',940,Y-190,72,FOREST,WHITE)
    hq(g,830,1400,360,t,'happy' if q>.5 else 'shifty'); lab(g,'ALL THE SALES',300,1300,48,INK,WHITE)
    if t>tn: big(g,'PROFIT',780,760,100,(150,160,180),UP(t,tn),maxw=480); g.line(550,760,550+460*cl((t-tn-.2)/.25),760,RED,20) if t>tn+.2 else None
    if t>ts: big(g,'SALES',780,880,120,LIME,UP(t,ts),maxw=480)
def s_reb(g,t,d,A):
    bg(g,f_sky,(255,190,110),(255,234,190)); t1=A('hundred')-.4; tr=A('rebates')-.3; hq(g,780,1130,700,t,'happy'); e=eo((t-t1)/.8)
    g.rect(0,1130,W,290,(90,96,110)); [g.rect(((k*220-t*260)%1320)-140,1262,110,14,WHITE,4) for k in range(6)]
    for k in range(3): x=(t*300+k*470+260)%1500-220; truck(g,x,1235+(k%2)*160,360,t,[RED,BLUE,FOREST][k],1,'SUPPLIER')
    for k in range(12): fly(g,t,.2+k*.42,(260,1080),(780,700),170,.8)
    if t<t1: big(g,'SUPPLIERS',300,300,92,FOREST,maxw=480,sc=WHITE,st=8); big(g,'PAY TOO',300,410,92,RED,UP(t,.5),sc=WHITE,st=8,maxw=460); g.arrow([(120,900),(260,640),(520,660)],INK,18,ez((t-.6)/.5),50)
    else: big(g,f'${136*e:.0f}M',290,350,150,FOREST,UP(t,t1),sc=WHITE,st=12,maxw=500); big(g,'REBATES',290,490,92,RED,UP(t,tr),sc=WHITE,st=10,maxw=480); g.arrow([(120,900),(260,680),(520,680)],INK,18,1,50) if t<A('fell')-.2 else (big(g,'COSTS DOWN',290,680,78,INK,UP(t,A('fell')-.2),sc=WHITE,st=9,maxw=480),big(g,'~$700M',290,800,110,RED,UP(t,A('seven')-.2),sc=WHITE,st=10,maxw=480))
def s_fair2(g,t,d,A):
    bg(g,f_sky,(110,130,160),(196,206,214)); t5=A('five')-.4; tc=.5; q=eo((t-tc)/.8); g.circ(820,360,130,SUN); rays(g,820,360,SUN,.16*(1-q),t); X=lp(1400,800,q); [g.circ(X+dx,400+dy,r,(74,84,104)) for dx,dy,r in ((-170,20,90),(-60,-30,125),(80,-10,120),(190,30,85))]
    r=random.Random(2)
    if q>.6: [g.line(x,y,x-10,y+34,(150,190,230),5,.8) for x,y in ((r.uniform(560,1040),500+(r.random()*700+t*900)%800) for _ in range(34))]
    g.poly([(0,1420),(W,1420),(W,1180),(0,1360)],(70,84,80)); hx=230+math.sin(t*5)*10; hq(g,hx,1350,520,t,'worry'); td=A('company')-.2; u=bnc((t-td)/.6) if t>td else 0
    if u>0:
        y=960-(1-u)*900; g.line(hx+130,1200,600,y+80,DST,20); [g.circ(lp(hx+130,600,k/8),lp(1200,y+80,k/8),17,STEEL,1,8) for k in range(9)]; g.circ(770,y+20,270,INK); g.circ(690,y-70,70,WHITE,.14); g.text('DEBT',770,y+110,96,WHITE,'bu')
        if t>t5: big(g,'$5B+',770,y-20,170,(255,110,96),UP(t,t5),maxw=430)
        else: g.text('?',770,y-30,170,WHITE,'bu')
    big(g,'TO BE FAIR...',330,270,64,WHITE,maxw=520,st=8)
# ================= S6 =================
BG=(150,52,40)
def s_mc(g,t,d,A):
    g.grad(0,0,W,H,(16,104,78),(8,54,42)); g.poly([(0,1000),(W,760),(W,H),(0,H)],BG); g.poly([(0,985),(W,745),(W,775),(0,1015)],CREAM); plat(g); tw=A('Who')-.1; b=max(0,math.sin(t*4))*26
    big(g,'WHO HAS',540,250,110,WHITE); big(g,'MORE STORES?',540,370,110,SUN,1 if t<tw else 1+.12*math.sin(cl((t-tw)/.5)*math.pi),maxw=960)
    sub(g,400+b,700,700,190,rot=-4,face='shifty',t=t+.5); burger(g,730-b,1130,500,'shifty',t+1); g.text('SUBWAY',230,860,72,WHITE,'b',sh=5); g.text("McDONALD'S",300,1355,72,WHITE,'b',sh=5)
    with g.at(300,1130,8,1+.06*math.sin(t*6)): g.circ(6,8,108,(0,0,0),.4); g.circ(0,0,108,INK); g.text('VS',0,0,104,SUN,'bu')
    if t>tw: [ms(g,160+k*254,555 if False else 1405,0.1,u=0) for k in range(1)]; [g.text('?',x,y+math.sin(t*4+x)*14,110,SUN,'bu',a=UP(t,tw+i*.1)) for i,(x,y) in enumerate(((900,560),(980,700),(80,1060)))]
def s_mc2(g,t,d,A):
    bg(g,f_night); ts=A('nineteen')-.6; tm=A('thirteen')-.4; a=max(1.5,19*eo((t-ts)/1.0)); b=max(1.5,13.7*eo((t-tm)/.8)); fh=39
    tower(g,290,1330,320,a,fh,(24,130,96)); tower(g,790,1330,320,b,fh,(178,70,52),3); sub(g,290,1330-a*fh-52,400,110,face='happy',t=t,sh=False); burger(g,790,1330-b*fh-72,240,'worry' if t>tm else 'shifty',t)
    g.text('SUBWAY',290,1378,54,WHITE,'b'); g.text("McDONALD'S",790,1378,54,WHITE,'b')
    if t>ts+.4: big(g,'~19,000',290,1330-a*fh-205,96,SUN,UP(t,ts+.4),maxw=460)
    if t>tm+.3: big(g,'~13,700',790,1330-b*fh-220,96,SUN,UP(t,tm+.3),maxw=460)
    if t<tm: big(g,'STILL',800,330,110,WHITE,maxw=440) ; big(g,'SUBWAY',800,460,110,SUN,maxw=460)
    if t<tm: lab(g,'1 floor = 1,000 stores',790,1000,40,INK,WHITE,UP(t,ts+.5))
def s_peak(g,t,d,A):
    bg(g,f_night); tt=A('twenty-seven')-.7; td=A('Nearly')-.25; a=lp(19,27.2,eo((t-tt)/1.1)); fh=32; b=14
    r=-(t*200)%360; signplate(g,540,235,640,'10 YEARS AGO')
    tower(g,290,1330,320,a,fh,(24,130,96)); tower(g,790,1330,320,b,fh,(178,70,52),3); 
    sub(g,290,1330-a*fh-44,360,100,face='happy',t=t,sh=False)
    burger(g,790,1330-b*fh-72,240,'worry',t); g.text('SUBWAY',290,1378,54,WHITE,'b'); g.text("McDONALD'S",790,1378,54,WHITE,'b')
    if t>tt+.4: 
        with g.at(290,760,-4,cl(UP(t,tt+.4),.01,1.1)): g.rect(-235,-75,470,150,INK,20); g.text('27,000+',0,0,96,SUN,'bu',maxw=430)
    if t>td: big(g,'NEARLY',790,470,88,WHITE,UP(t,td)); big(g,'2×',790,600,170,LIME,UP(t,td+.12))
def s_why(g,t,d,A):
    bg(g,f_diag,(140,214,186),(122,200,170)); tc=A('cheap')-.25; ty=A('1998')-.2; th=A('hundred')-.4; u=ob((t-tc)/.5) if t>tc else .0
    big(g,'HOW DID IT' if t<tc else 'IT WAS',540,260,100,FOREST,maxw=900); big(g,'GET SO BIG?' if t<tc else 'CHEAP',540,390,110 if t<tc else 180,RED,1 if t<tc else UP(t,tc),sc=WHITE,st=12,maxw=940)
    if u<1.2: 
        w=lp(330,620,cl(u,0,1.1)); shop(g,540,1165+math.sin(t*2)*4,w,t=t)
    g.poly([(150,1160),(930,1160),(880,1130),(200,1130)],(80,48,34)); g.grad(150,1150,780,250,(140,86,54),(96,56,38),24); g.rect(440,1140,200,46,SUN,14); [g.rect(x,1150,22,250,(70,42,30)) for x in (240,818)]; rain(g,t,7,170,910,1130,1000,130,4,.5)
    if t>ty: lab(g,'1998',190,560,76,INK,SUN,UP(t,ty)); paper(g,185,790,250,330,-7); g.text('FORTUNE',185,700,46,RED,'b'); g.text('says:',185,752,36,INK,'m'); lines(g,100,800,170,4,34)
    if t>th: ptag(g,560,1280,'~$100,000',94,-3,SUN,INK,UP(t,th))
def s_why2(g,t,d,A):
    bg(g,f_town); tt=A('target')-.3; tm=A('Match')-.2; tb=A('Usually')-.1
    P=[(230,560),(850,520),(540,820),(200,1010),(880,960)]
    for k,(x,y) in enumerate(P):
        burger(g,x-70,y,150); 
        if t>tm: u=bnc((t-tm-k*.22)/.5) if t>tm+k*.22 else 0; ms(g,x+95,y+60-(1-u)*600,190) if u>0 else None; g.circ(x+10,y-5,150,SUN,1,10) if u>.98 else None
        elif t>tt-.0: rr=lp(300,120,ez((t-tt-k*.07)/.35)); a=ez((t-tt-k*.07)/.2); g.circ(x-70,y,rr,RED,a,12); [g.line(x-70+dx*rr*.7,y+dy*rr*.7,x-70+dx*rr*1.3,y+dy*rr*1.3,RED,12,a) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))] if a>0 else None
    g.rect(0,176,W,190,(24,30,46),0,.88); big(g,'THE TARGET:' if t<tb else 'USUALLY,',540,235,70,WHITE,sh=4); big(g,'MATCH THE RIVAL' if t<tb else "McDONALD'S",540,318,80,SUN,1 if t<tb else UP(t,tb),f='bu' if t<tb else 'b',maxw=940,sh=4)
    person(g,540,1405,400,(40,50,84),0,tie=SUN,la=130+15*math.sin(t*5),ra=130+15*math.cos(t*5),t=t); lab(g,'STORE AGENT',250,1350,48,INK,WHITE,UP(t,.3))
def f_town(g):
    g.rect(0,0,W,H,(150,206,150)); r=random.Random(6)
    for y in (680,1130): g.rect(0,y-36,W,72,(110,116,128)); [g.rect(k*90,y-4,46,8,WHITE,2,.8) for k in range(13)]
    for x in (400,700): g.rect(x-36,0,72,1420,(110,116,128)); [g.rect(x-4,k*90,8,46,WHITE,2,.8) for k in range(16)]
    for _ in range(26):
        x,y=r.uniform(20,1060),r.uniform(380,1400)
        if all(abs(x-q)>66 for q in (400,700)) and all(abs(y-q)>66 for q in (680,1130)): g.circ(x,y,26,(70,150,90)); g.circ(x-6,y-8,14,(110,184,120))
    plat(g)
def s_lose(g,t,d,A):
    bg(g,f_night); t8=A('eight')-.3; q=t-t8; n=27 if q<0 else 27-8*cl(q/1.4); fh=36; x=300; sh=math.sin(t*40)*6 if 0<q<1.5 else 0
    big(g,'SINCE 2015',780,300,72,WHITE,maxw=460); tower(g,x+sh,1390,340,19+max(0,int(n-19+.999)),fh,(24,130,96)); r=random.Random(9)
    ghost(g,130,1390-27*fh,470,1390-19*fh,(255,84,74),.9) if q>1.2 else None
    g.c.save(); g.c.clipRect(skia.Rect.MakeWH(W,1420))
    for k in range(8):
        a=q-k*.175; vx=r.uniform(150,420); 
        if 0<a<1.6:
            with g.at(x+vx*a,1390-(26.5-k)*fh+a*a*900-a*200,a*200): g.rect(-170,-18,340,34,(24,130,96),4); [g.rect(-150+i*52,-8,32,16,(255,232,150),2) for i in range(6)]
    g.c.restore()
    if q>0: big(g,f'-{8000*cl(q/1.4):,.0f}'+('+' if q>1.4 else ''),770,560,140,(255,84,74),UP(t,t8),sc=WHITE,st=10,maxw=520); big(g,'STORES GONE',770,690,60,WHITE,UP(t,A('those')-.1),maxw=460)
    for k in range(6): u=UP(t,t8+k*.2,.3); ms(g,620+(k%3)*175,1130+(k//3)*180,165,on=q<0 or q<k*.2+.1,closed=q>k*.2+.1)
# ================= S7 a conta da matriz =================
def mk(g): lab(g,'MADE-UP EXAMPLE',540,216,44,INK,SUN)
def f_cross(g):
    g.rect(0,0,W,H,(156,206,150)); g.rect(0,770,W,170,(96,102,116)); g.rect(455,430,170,1000,(96,102,116)); [g.rect(k*100,850,56,10,SUN,3) for k in range(11) if not 4<=k<=6]; [g.rect(535,y,10,56,SUN,3) for y in list(range(450,740,100))+list(range(970,1400,100))]; [g.rect(462+k*28,y,18,40,WHITE,2) for k in range(6) for y in (722,948)]; g.grad(0,0,W,430,FOREST,DFOR); plat(g)
def s_corner(g,t,d,A):
    bg(g,f_cross); tf=A('Follow')-.15; tm=A('money')-.4; big(g,'WHY A SUBWAY ON',540,240,82,WHITE,maxw=940); big(g,'EVERY CORNER?',540,350,110,SUN,maxw=960)
    P=[(225,745),(855,745),(225,1395),(855,1395)]
    for k,(x,y) in enumerate(P): j=abs(math.sin(cl((t-A('every')+.1-k*.1)/.4)*math.pi))*40; ms(g,x,y-j*.7,360)
    if t<tf: [person(g,x,y,150,c,k,walk=1,t=t+k) for k,(x,y,c) in enumerate(((100+(t*120)%900,935,RED),(980-(t*100)%900,850,BLUE)))]
    else:
        for k,(x,y) in enumerate(P):
            for j in range(5): q=((t-tf)*.8+j/5)%1; q2=ez(q); coin(g,lp(x,540,q2),lp(y-150,850,q2),34,'$',math.cos(t*8+j),GOLD) if t-tf>j*.12 else None
        if t>tm: u=UP(t,tm); g.circ(540,850,190*cl(u,0,1.1),INK); g.circ(540,850,172*cl(u,0,1.1),SUN); hq(g,540,985,235*cl(u,.05,1.1),t,'happy')
def hhand(g,x,y,n=1):
    g.line(x,y-40,x+60,-20,(48,60,96),130); g.rect(x-66,y-90,140,50,WHITE,14,1); g.circ(x,y,70,SKIN[0]); [g.line(x-44+j*44,y+30,x-50+j*50,y+100,SKIN[0],32) for j in range(3)]
def s_one(g,t,d,A):
    bg(g,f_sky); t10=A('ten')-.35; tq=A('takes')-.3; t8=A('eight')-.2; te=A('eight',1)-.2
    shop(g,440,1395,700,t=t); lab(g,'YOUR STORE',440,1250,1,INK); 
    e=eo((t-t10)/.7); 
    if t<tq+.25: big(g,'YOUR STORE',540,340,110,FOREST,maxw=900,sc=WHITE,st=10)
    if t<tq+.25 and t>t10: big(g,money(10000*e),540,520,190,RED,UP(t,t10),sc=WHITE,st=14,maxw=960); g.text('A WEEK',540,680,80,INK,'bu')
    person(g,lp(1200,865,eo(t/.6)),1405,430,BLUE,1,la=20,ra=20,t=t,walk=t<.6); person(g,lp(1400,975,eo((t-.5)/.6)),1405,400,RED,3,t=t,walk=t<1.1)
    if t>tq:
        dn=eo((t-tq)/.35); up=ez((t-te-.5)/.5); y=lp(-200,690,dn)-up*140; hhand(g,790,y); 
        if t>tq+.3: bill(g,790,y+115,230,-6,'$'); lab(g,'HQ',930,y-90,64,FOREST,WHITE)
        big(g,'8%',300,400,230,SUN,UP(t,t8),st=14); big(g,'= $800',330,610,140,RED,UP(t,te),sc=WHITE,st=12,maxw=600)
    mk(g)
def s_two2(g,t,d,A):
    bg(g,f_sky,(255,190,120),(255,236,200)); to=A('opens')-.45; t7=A('seven')-.3; t6=A('six')-.3; u=bnc((t-to)/.55) if t>to else 0; hit=t-to-.25; sk=math.sin(t*60)*10*math.exp(-hit*7) if hit>0 else 0
    v=lp(10000,7000,eo((t-t7)/.6)); s7=.3*eo((t-t7)/.6)
    ms(g,280,1210+sk,470); 
    if u>0: ms(g,800,1210-(1-u)*1300,470)
    else: g.rect(585,1190,430,20,(120,100,90),6); g.text('?',800,1060+math.sin(t*4)*14,240,INK,'bu',a=.3)
    top=stack(g,280,790,300,300*(1-s7)); big(g,money(v),280,top-80,112,FOREST if t<t7 else RED,sc=WHITE,st=10,maxw=470); lab(g,'YOU',280,1166,40,INK,WHITE)
    if u>0: lab(g,'NEW ONE',800,1166,40,INK,WHITE,UP(t,to+.4))
    if t>t6: top=stack(g,800,790,300,180*eo((t-t6)/.6),4); big(g,'$6,000',800,top-80,112,FOREST,UP(t,t6),sc=WHITE,st=10,maxw=470)
    for k in range(6):
        go=k%2==1 and t>to+.5; x0=60+k*92; x=lp(x0,620+k*70,ez((t-to-.6-k*.1)/1.2)) if go else x0; person(g,x,1412,215,[BLUE,RED,LIME,(130,80,170),SUN,TEAL][k],k%4,t=t+k,walk=1 if go and x<610+k*70 else 0)
    mk(g)
def s_res(g,t,d,A):
    bg(g,f_dark); t1=A('thousand')-.4; tm=A('More')-.15; e=eo((t-t1)/.7); v=lp(800,1040,e); rays(g,540,800,SUN,.10*e+.02,t)
    hq(g,540,1190,lp(500,550,e)*(1+.012*math.sin(t*12)),t,'happy'); g.rect(0,1190,W,230,(40,58,60))
    big(g,money(v),540,350,190,SUN if t<t1 else LIME,1 if t<t1 else 1+.1*math.sin(cl((t-t1)/.5)*math.pi),st=12)
    for x,s in ((170,'$560'),(910,'$480')):
        ms(g,x,1395,300)
        for j in range(5): q=ez(((t*.8)+j/5)%1); coin(g,lp(x,540+(x-540)*.2,q),lp(1150,800,q)-math.sin(q*math.pi)*170,36,'$',math.cos(t*8+j),GOLD)
    if t>tm: stamp(g,875,620,'MORE!',66,(t-tm)/.22,LIME if False else GREEN,8)
    lab(g,'HQ PER WEEK',330 if t>tm else 540,480,50,INK,WHITE,maxw=560); mk(g)
def s_res2(g,t,d,A):
    bg(g,f_dark,(96,28,40),(36,12,24)); t3=A('three')-.3; e=eo((t-t3)/.6); tw=A('week')-.2
    if t>t3: big(g,f'-${3000*e:,.0f}',540,370,200,(255,96,84),UP(t,t3),sc=WHITE,st=12,maxw=960); big(g,'A WEEK',540,540,100,WHITE,UP(t,tw))
    else: big(g,'AND YOU?',540,370,160,WHITE,maxw=940)
    shop(g,360,1395,600,on=lp(1,.35,ez((t-t3)/1)),t=t); r=random.Random(4)
    for k in range(12): q=((t*.55)+k/12)%1; bill(g,300+q*(700*r.uniform(.4,1.1)),1200-q*620-math.sin(q*3)*60*r.random(),150,q*400,'$',cl((1-q)*4))
    apron(g,850,1405,600,t=t,la=140+10*math.sin(t*9),ra=140+10*math.cos(t*9),skin=2); mk(g)
def s_noter(g,t,d,A):
    bg(g,f_tile,(222,230,240),FOREST); tc=A('contract')-.4; t9=A('1998')-.2; tn=A('no')-.2; tp=A('protected')-.1
    q=ez((t-tc)/.5)
    if q<1:
        with g.at(540-q*1300,700,-q*20): g.rect(-440,-330,880,700,(110,70,44),24); g.rect(-410,-300,820,640,(24,54,48),12); g.text('$10,000 x 8% = $800',0,-190,62,CREAM,'h'); g.text('$13,000 x 8% = $1,040',0,-90,62,CREAM,'h'); ms(g,-190,280,280); ms(g,190,280,280); 
        if t>.35 and q==0: stamp(g,540,740,'MADE-UP EXAMPLE',66,(t-.35)/.22,RED,-7)
        apron(g,840-q*1300,1405,420,t=t,ra=130)
    if q>0:
        X=540+(1-q)*1200; paper(g,X,790,880,1130,-1+math.sin(t)*.5); g.text('THE CONTRACT',X,320,84,INK,'bu',maxw=760); g.rect(X-370,378,740,8,FOREST); lab(g,'FORTUNE, 1998',X,450,50,RED,WHITE,UP(t,t9))
        g.circ(X,860,290,(190,226,190)); br=cl((t-tn)/.4)
        for k in range(24):
            a=k*math.pi/12; R_=290+br*260*(.6+.4*math.sin(k*5)); al=1-br
            if al>0 and k<24*ez((t-tc-.4)/1.2): g.line(X+R_*math.cos(a),860+R_*math.sin(a),X+R_*math.cos(a+.17),860+R_*math.sin(a+.17),FOREST,16,al)
        ms(g,X,950,270); lab(g,'YOU',X,1000,44,INK,WHITE)
        for k,(dx,y) in enumerate(((-250,840),(250,840),(-250,1165),(250,1165))): u=bnc((t-tn-.25-k*.2)/.45) if t>tn+.25+k*.2 else 0; ms(g,X+dx,y-(1-u)*900,210) if u>0 else None
        to=A('owners')-.25; tr=A('reported')-.2
        if tr<t<tp: lab(g,'YOUR TERRITORY?',540,1255,54,INK,SUN,UP(t,tr))
        if to<t<tn+.2: u=UP(t,to); apron(g,X+190,1085,270*cl(u,.05,1.1),t=t,ra=150+math.sin(t*7)*15,la=20)
        if t>tp: lab(g,'PROTECTED TERRITORY: NONE',540,1255,54,RED,WHITE,UP(t,tp),maxw=820)
# ================= S8 7 sanduiches =================
def s_seven7(g,t,d,A):
    bg(g,f_vint); g.text('as founder Fred DeLuca told it',540,1398,44,(90,50,30),'m'); ts=A('seven')-.3; ta=A('All')-.2; big(g,'7 SUBS SOLD',540,270,124,RED,maxw=960,sc=WHITE,st=12); big(g,'ALL DAY',540,400,110,(110,56,34),1 if t<ta else 1+.15*math.sin(cl((t-ta)/.4)*math.pi))
    g.rect(110,500,860,880,(120,74,46),20); g.rect(130,520,820,840,(66,40,30),12)
    for r_ in range(4): g.rect(130,700+r_*212,820,18,(170,112,70))
    pos=[(335,640),(745,640),(335,852),(745,852),(335,1064),(745,1064),(335,1276)]; n=cl((t-.3)/max(.5,ts-.3))*7
    for k,(x,y) in enumerate(pos):
        j=abs(math.sin(t*3+k))*0; sub(g,x,y,350,seed=k,sh=False)
        if n>=k+.9: 
            with g.at(x+110,y-50,12): g.circ(0,0,48,RED); g.text(str(k+1),0,0,54,WHITE,'bu')
    a=t*2.4; cx,cy=745,1262; g.circ(cx,cy,88,CREAM); g.circ(cx,cy,88,INK,1,10); g.line(cx,cy,cx+math.sin(a*2)*62,cy-math.cos(a*2)*62,INK,8); g.line(cx,cy,cx+math.sin(a/6)*40,cy-math.cos(a/6)*40,RED,10)
    if t>.6: x=lp(1250,-250,cl((t-.6)/max(2,d-1.0))); g.oval(x-60,1385,120,20,(0,0,0),.2); person(g,x,1405,360,BLUE,1,walk=1,t=t,flip=-1)
def s_kid(g,t,d,A):
    bg(g,f_vint); tn=A('Fred')-.3; tf=A('family')-.3; tt=A('thousand')-.35; big(g,'THE OWNER?' if t<A('teenager')-.2 else 'A TEENAGER',540,280,120,(110,56,34) if t<A('teenager')-.2 else RED,1 if t<A('teenager')-.2 else UP(t,A('teenager')-.2),sc=WHITE,st=12,maxw=960)
    shop(g,540,1090,620,t=t); x=lp(540,290,ez((t-tf)/.5)); person(g,x,1400,720,RED,0,hat='cap',la=20,ra=20 if t<tt else 85,t=t); lab(g,'FRED DELUCA',x,1370,56,FOREST,WHITE,UP(t,tn))
    if t>tf: u=eo((t-tf)/.5); person(g,lp(1400,820,u),1400,760,(70,80,96),2,hair=(170,160,150),tie=SUN,la=20,ra=20 if t<tt else 85,t=t,flip=-1,walk=u<1); lab(g,'FAMILY FRIEND',800,1370,50,INK,WHITE,UP(t,tf+.4),maxw=500)
    if t>tt: q=ez((t-tt-.3)/.7); bill(g,lp(640,500,q),850,350*cl(UP(t,tt),.05,1.1),-6+math.sin(t*3)*3,'$1K'); big(g,'$1,000',540,440,150,FOREST,UP(t,tt+.1),sc=WHITE,st=12)
def s_open2(g,t,d,A):
    bg(g,f_vint); tw=A('What')-.1; to=A('opens')-.3; tp=A('people')-.3; u=bnc((t-to)/.6) if t>to else 0; sk=math.sin(t*60)*10*math.exp(-(t-to-.25)*7) if t>to+.25 else 0
    if u>0: rays(g,790,700,WHITE,.16,t)
    if t<tw: big(g,'FAILING.',540,300,170,RED,sc=WHITE,st=12,maxw=940)
    elif t<to: big(g,'SO HE...',540,300,170,(110,56,34),UP(t,tw),sc=WHITE,st=12)
    elif t<tp: big(g,'OPENS',540,260,120,FOREST,UP(t,to),sc=WHITE,st=10); big(g,'ANOTHER ONE',540,390,120,RED,UP(t,to+.15),sc=WHITE,st=12,maxw=950)
    else: big(g,'NOTICE ME!',540,310,140,RED,UP(t,tp),sc=WHITE,st=12,maxw=950)
    f=ez((t-to+.3)/.5); X=lp(540,290,f); w=lp(720,480,f); lit=.35+.65*ez((t-tp)/.6); lit*=.75+.25*math.sin(t*13)*(1 if t<tp else 0) if t<tp else 1
    shop(g,X,1390+sk*.5,w,on=cl(lit),t=t); eyes(g,X+lp(30,20,f)-w*.2,1390-w*.93-0,1,'worry',t)
    if t<tw: g.arrow([(170,560),(420,640),(560,600),(900,760)],RED,26,ez(t/.8),70); 
    if tw<t<to: g.text('?',540,610+math.sin(t*5)*16,300,RED,'bu')
    if u>0:
        yy=-(1-u)*1300
        for x in (680,900): g.rect(x-9,770+yy,18,260,(110,70,44))
        g.rect(560,570+yy,470,220,(110,56,34),22); g.rect(576,586+yy,438,188,FOREST,14); g.text('SHOP' if t<tp else 'SEE THE',795,640+yy,64,WHITE,'bu'); g.text('NO. 2' if t<tp else 'OTHER ONE',795,718+yy,64,SUN,'bu',maxw=400); [g.circ(580+j*61.5,570+yy,11,SUN if int(t*6+j)%2 else WHITE) for j in range(8)]
        shop(g,800,1390-(1-u)*1300,480,t=t)
    if t<to-.2: person(g,980,1405,360,RED,0,hat='cap',t=t,la=20,ra=150 if t>tw else 20,flip=-1)
    if t>tp: 
        g.arrow([(540,680),(320,690),(270,960)],RED,24,ez((t-tp)/.6),64)
        for k in range(3): xx=lp(1200+k*90,480+k*90,eo((t-tp-k*.12)/.9)); person(g,xx,1412,330,[BLUE,LIME,(130,80,170)][k],k+1,ra=95,flip=-1,t=t+k,walk=t<tp+.8)
def s_sixteen(g,t,d,A):
    bg(g,f_dark); t1=A('thirty-two')-.2; te=A('eight')-.2; t16=A('sixteen')-.3; tf=A('selling')-.4; P=[]
    for r_ in range(4): P+=[(120+(k if r_%2==0 else 7-k)*120,640+r_*150) for k in range(8)]
    n=16*ez((t-t1-.4)/max(.6,t16-t1-.3)); L=[]
    big(g,'GOAL: 32' if t<te else ('AFTER 8 YEARS' if t<t16 else 'ONLY 16'),540,280,150 if t<te else (110 if t<t16 else 190),WHITE if t<t16 else (255,96,84),1 if t<te else UP(t,te if t<t16 else t16),maxw=950); lab(g,'32 SHOPS IN 10 YEARS',540,430,50,INK,SUN,1 if t>t1 else 0)
    for a,b in zip(P,P[1:]): g.line(*a,*b,(70,90,100),26)
    for k,(a,b) in enumerate(zip(P,P[1:])):
        if k+1<n or (k+1<16 and t>t16): g.line(*a,*b,SUN,22)
    for k,(x,y) in enumerate(P): on=k<max(1,n) or (k<16 and t>t16); station_dot(g,x,y,34,1 if on else 0,LIME); si(g,x,y-4,60) if on else None
    if t<t16: k=min(int(n),15); x,y=P[k]; person(g,x,y-34,120,RED,0,hat='cap',t=t)
    if t>tf:
        u=UP(t,tf); 
        with g.at(540,1240,-3,cl(u,.01,1.1)): g.rect(-430,-130,880,280,(0,0,0),24,.4); g.rect(-440,-140,880,280,CREAM,24); g.rect(-422,-122,844,244,RED,16); g.text('FRANCHISES',0,-45,104,WHITE,'bu',maxw=780); g.text('FOR SALE',0,65,84,SUN,'bu')
def s_world(g,t,d,A):
    bg(g,f_night); tn=A('nearly')-.1; t34=A('thirty-four')-.4; tm=A('more')-.5; cx,cy,R_=540,870,350; g.glow(cx,cy,520,LIME,.25); g.circ(cx,cy,R_,(28,96,160)); r=random.Random(12); e=cl(t/max(1,t34+.4)); q=skia.Path(); q.addCircle(cx,cy,R_)
    with g.clip(q):
        for k in range(9): x=(r.uniform(0,1100)+t*70)%1100-200+cx-350; y=cy+r.uniform(-280,280); w=r.uniform(150,300); g.oval(x-w/2,y-w*.3,w,w*.6,(70,160,100)); g.oval(x-w*.1,y-w*.1,w*.55,w*.5,(70,160,100))
        for k in range(150):
            x=(r.uniform(0,900)+t*70)%900-450+cx; y=cy+r.uniform(-330,330)
            if k<150*e: g.circ(x,y,8,SUN); g.circ(x,y,4,WHITE)
        g.oval(cx-R_*1.5,cy-R_*1.2,R_*2.1,R_*2.1,WHITE,.08)
    g.circ(cx,cy,R_+14,STEEL,1,10); a=-90+t*34
    with g.at(cx,cy,a+90): subtrain(g,0,-R_-14,300,t)
    if t<t34: big(g,'END OF 2010',540,300,100,WHITE,maxw=900) if False else big(g,'2010',540,300,140,WHITE,st=12)
    else: big(g,'~34,000',540,300,180,SUN,UP(t,t34),st=16,maxw=960)
    if t>tm: u=UP(t,tm); lab(g,"1,000 MORE THAN McDONALD'S",540,1335,56,FOREST,WHITE,u,maxw=900); burger(g,540,1170,230*cl(u,.05,1.1),'worry',t)
    else: lab(g,'SUBWAYS WORLDWIDE',540,1335,60,INK,SUN)
