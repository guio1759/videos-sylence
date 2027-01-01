"""Capitulos c4 (The Trap) e c5 (Lights Out)"""
from sub import *
W,H=1920,1080
PLUM=(58,30,78);ORG=(214,106,44)
# ================= utilidades =================
@functools.lru_cache(90)
def _ic(fn,w,h,*a):
    sf=skia.Surface(w,h); sf.getCanvas().clear(0); fn(G(sf.getCanvas(),w,h),*a); return sf.makeImageSnapshot()
def _shop(g,on,closed,seed,col,name): shop(g,200,350,380,on,name=name,closed=closed,seed=seed,col=col)
def cshop(g,x,y,w,on=1.,closed=False,seed=0,col=FOREST,name='SUBS',sy=1.):
    """fachada em cache; x centro, y chao; luz em passos"""
    im=_ic(_shop,400,356,round(cl(on)*8)/8,closed,seed%4,col,name); k=w/380
    if k<=0: return
    g.c.save(); g.c.translate(x,y); g.c.scale(1,max(sy,.01)); g.c.drawImageRect(im,skia.Rect.MakeWH(400,356),skia.Rect.MakeXYWH(-200*k,-350*k,400*k,356*k),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear) if hasattr(skia,'MipmapMode') else skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(AntiAlias=True)); g.c.restore()
def counter(g,y=790):
    g.grad(0,y,g.W,g.H-y,(214,220,224),(126,134,146)); g.rect(0,y,g.W,20,WHITE); g.rect(0,y+20,g.W,8,(0,0,0),0,.12)
def knife(g,x,y,h,rot=0,a=1.):
    """faca vertical; (x,y) = ponta da lamina embaixo"""
    with g.at(x,y,rot),g.al(a):
        g.poly([(0,0),(h*.13,-h*.1),(h*.13,-h*.66),(-h*.02,-h*.66),(-h*.02,-h*.04)],(222,230,236)); g.poly([(0,0),(-h*.02,-h*.04),(-h*.02,-h*.66),(h*.02,-h*.66),(h*.02,-h*.03)],WHITE)
        g.rect(-h*.035,-h*.7,h*.18,h*.05,DST,4); g.rect(-h*.02,-h,h*.14,h*.31,(60,40,36),h*.05); g.circ(h*.05,-h*.77,h*.014,STEEL); g.circ(h*.05,-h*.92,h*.014,STEEL)
def kn(t,tc):
    """altura da faca para um corte em tc: 0 = encostada embaixo"""
    if t<tc: return 1-cl((t-tc+.22)/.22)**2
    return ez((t-tc-.08)/.3)
def bubble(g,x,y,w,h,tip,u,col=CREAM):
    if u<=0: return
    with g.at(tip[0],tip[1],0,cl(ob(u),.01,1.2)):
        X,Y=x-tip[0],y-tip[1]; side=abs(X)>w/2; b=(X+(w*.4 if X<0 else -w*.4),Y+h*.05) if side else (X+(w*.12 if X<0 else -w*.12),Y+(h*.3 if Y<0 else -h*.3)); sx=w*.07
        g.rect(X-w/2+9,Y-h/2+12,w,h,(0,0,0),40,.28); g.poly([(0,0),(b[0],b[1]-sx),(b[0],b[1]+sx)] if side else [(0,0),(b[0]-sx,b[1]),(b[0]+sx,b[1])],col); g.rect(X-w/2,Y-h/2,w,h,col,40)
def words(g,ws,x,y,size,t,times,col=INK,f='b',hl=None,hc=RED):
    """linha centrada em que cada palavra entra quando e dita"""
    sp=size*.3; tot=sum(g.tw(w,size,f) for w in ws)+sp*(len(ws)-1); X=x-tot/2
    for w,q in zip(ws,times):
        ww=g.tw(w,size,f); u=cl((t-q)/.22)
        if u>0:
            with g.at(X+ww/2,y+(1-eo(u))*18): g.text(w,0,0,size,hc if hl and w in hl else col,f,a=u)
        X+=ww+sp
def scrib(g,x,y,w,seed,u=1.,col=(30,50,120)):
    r=random.Random(seed); n=9; pts=[(x+w*k/n,y+r.uniform(-.13,.13)*w*(1 if k%2 else -1)) for k in range(n+1)]
    q=skia.Path(); q.moveTo(*pts[0])
    m=max(1,int(n*cl(u)))
    for k in range(1,m+1): q.quadTo((pts[k-1][0]+pts[k][0])/2+w*.05,pts[k-1][1]-w*.1,*pts[k])
    g.c.drawPath(q,g.p(col,1,max(2.5,w*.022)))
def calc(g,x,y,w,txt='4.99',rot=0,on=1.):
    h=w*1.35
    with g.at(x,y,rot):
        g.rect(-w/2,-h/2,w,h,(40,44,60),w*.1); g.rect(-w*.41,-h*.42,w*.82,h*.24,mx((60,80,70),LIME,on),w*.05); g.text(txt,w*.36,-h*.3,h*.15,INK,'b','r',maxw=w*.72)
        for j in range(3):
            for i in range(3): g.rect(-w*.38+i*w*.27,-h*.1+j*h*.18,w*.21,h*.13,SUN if i==2 else (200,206,214),w*.04)
def calpage(g,x,y,w,top,mid,rot=0,a=1.,col=RED):
    h=w*1.05
    with g.at(x,y,rot),g.al(a):
        g.rect(-w/2+7,-h/2+10,w,h,(0,0,0),12,.3); g.rect(-w/2,-h/2,w,h,CREAM,12); g.rect(-w/2,-h/2,w,h*.27,col,12); g.rect(-w/2,-h/2+h*.17,w,h*.1,col)
        g.text(top,0,-h/2+h*.14,h*.15,WHITE,'b',maxw=w*.86); g.text(mid,0,h*.13,h*.44,INK,'bu',maxw=w*.84)
        for k in(-1,1): g.rect(k*w*.27-6,-h/2-16,12,30,STEEL,6)
def b_flat(g,a,b): g.grad(0,0,g.W,g.H,a,b)
def b_day(g,y=900):
    g.grad(0,0,W,y,(120,200,226),(222,242,232)); r=random.Random(5)
    for x,yy,s in((260,170,1.),(900,110,.8),(1560,200,1.2)):
        for dx,dy,q in((-70,10,50),(-20,-16,66),(44,-4,56),(92,16,40)): g.circ(x+dx*s,yy+dy*s,q*s,WHITE,.75)
    for k in range(16): hh=r.uniform(160,380); g.rect(k*125-10,y-hh,118,hh,(166,208,212)); [g.rect(k*125+10+i*30,y-hh+20+j*44,14,20,WHITE,2,.45) for i in range(3) for j in range(int(hh/44))]
    g.grad(0,y,W,H-y,(206,200,186),(150,144,136)); g.rect(0,y,W,10,(240,236,224))

# ================= C4 =================
def s_miller(g,t,d,A):
    t3=A('three')-.05; tr=A('2018')-.1; tw=A('one')-.1; tn=A('Miller')-.15
    z=1+.05*ez(t/tr)+.30*ez((t-tw+.35)/.8)
    with g.at(960,860,0,z):
        g.c.translate(-960,-860); bg(g,b_kitchen)
        # quadro com as tres lojas
        u=eo((t-.1)/.5)
        with g.at(0,-(1-u)*700):
            g.line(230,0,230,230,INK,5); g.line(690,0,690,230,INK,5); g.rect(98,218,724,380,(0,0,0),18,.25); g.rect(90,206,740,380,(112,74,48),18); g.grad(110,226,700,340,(150,214,226),(236,246,226),8)
            g.grad(110,500,700,66,(120,176,96),(84,140,76),6)
            for k in range(3):
                q=(t-t3-k*.22)/.4
                if q>0: cshop(g,232+k*228,524-(1-bnc(q))*220 if q<1 else 524,206,seed=k)
            if t<t3: g.text('?',460,390,150,WHITE,'bu',a=.8)
            tc=A('Northern')-.1
            if t>tc: pill(g,460,586,'NORTHERN CALIFORNIA',40,FOREST,WHITE,cl((t-tc)/.2))
        # miller
        talk=math.sin(t*7)*8; apron(g,1090,1230,850,skin=0,hair=(120,110,104),la=lp(30,70,ez((t-tr)/.5))+talk,ra=26+talk*.5,t=t)
        # reporter entra
        q=eo((t-tr-.1)/.9)
        if q>0:
            X=lp(2250,1600,q); person(g,X,1230,830,(66,84,140),2,(46,30,26),la=98+math.sin(t*3)*3,ra=36,t=t,walk=1-q,flip=1,tie=SUN)
            mx0,my0=X-335,600-math.sin(t*3)*12; g.line(mx0+40,my0+18,mx0-10,my0-16,INK,24); g.circ(mx0-22,my0-24,30,(70,74,90)); g.circ(mx0-28,my0-32,10,WHITE,.35)
        counter(g)
        # tabua + footlong deslizando
        s=eo((t-.7)/.7); X=lp(-700,960,s); g.rect(X-560,856,1120,70,(0,0,0),20,.18); g.rect(X-570,838,1140,70,(186,128,78),20); g.rect(X-570,838,1140,16,(214,160,106),10)
        sub(g,X,800,960,190,face='happy' if t<tw else 'worry',t=t,sh=False)
        if t>tw: ruler(g,480,912,960,u=eo((t-tw)/.6),h=64)
        # faca sobe ameacadora
        if t>tw+.1: v=ob((t-tw-.1)/.4); knife(g,1330,lp(-200,640,v),420,8+math.sin(t*5)*3)
        if t>tr and t<tw+.5: calpage(g,1345,300,200,'YEAR','2018',4,cl((t-tr)/.2)*cl((tw+.5-t)/.3))
    # etiqueta de nome (fixa na camera)
    u=eo((t-tn)/.4)*(1-ez((t-tw+.35)/.35)); g.rect(60-900*(1-u),956,640,92,SUN,14); g.text('KEITH MILLER',88-900*(1-u),1002,58,INK,'b','l'); 
    if t>t3: v=eo((t-t3)/.35)*(1-ez((t-tw+.35)/.3)); g.rect(716,956,300*v,92,FOREST,14); g.text('3 STORES',866,1002,50,WHITE,'b',a=cl(v*3-2))

SL=[('food','FOOD',0,.40),('people','PEOPLE',.40,.58),('power','POWER',.58,.64),('rent','RENT',.64,.73),('card','CARD FEES',.73,.78),('royalty','ROYALTY',.78,.86)]
SLX=[330,758,1010,1236,1470,1726]
def _icon(g,k,x,y,s,t):
    with g.at(x,y,math.sin(t*3+k)*4,s):
        if k==0: g.circ(0,0,42,WHITE); g.circ(0,0,30,(226,230,232)); g.rect(-66,-36,7,74,STEEL,3); g.rect(58,-36,8,74,STEEL,3); g.circ(-62,-32,10,STEEL); g.poly([(-10,8),(0,-16),(12,8)],CHE); g.circ(0,8,8,TOM)
        if k==1: g.circ(0,-20,20,SKIN[2]); g.rect(-32,4,64,42,WHITE,18); g.rect(-16,8,32,38,LIME,6); g.rect(-22,-44,44,14,LIME,6)
        if k==2: g.poly([(10,-48),(-28,8),(-2,8),(-12,48),(30,-12),(4,-12)],SUN)
        if k==3: g.poly([(-46,-4),(0,-46),(46,-4)],TOM); g.rect(-32,-6,64,50,CREAM,3); g.rect(-10,14,20,30,(90,70,56))
        if k==4: g.rect(-48,-30,96,62,(120,160,230),10); g.rect(-48,-16,96,14,INK); g.rect(-38,10,30,10,WHITE,3)
        if k==5: g.poly([(-44,34),(-48,-26),(-20,2),(0,-40),(20,2),(48,-26),(44,34)],SUN); g.circ(0,18,8,TOM)
def s_slices(g,t,d,A):
    bg(g,b_flat,(18,92,72),(6,48,42)); rays(g,960,360,LIME,.035,t)
    tm=[A('two')-.05,A('people')+.05,A('power')+.05,A('rent')+.05,A('card')+.05,A('royalty')+.05]
    tt=A('well')-.1; t2=A('So')-.05; tl=min(A('left')-.15,A('sandwich')+.35); tless=A('less')-.1; tL=A('labor')-.35
    L=1500; x0=210; Y=365; out=ez((t-tl+.45)/.45); oz=lambda k: ez((t-t2-.15-k*.24)/.45); fin=ez((t-tL)/.5)
    if t<tL+.5:
        with g.al(1-fin):
            ncut=sum(t>=q for q in tm); a=SL[ncut-1][3] if ncut else 0
            # fita metrica em dolares
            ry=490+out*700; ex=x0+L*1.002
            if out<1:
                g.rect(x0+8,ry+10,L*eo(t/.7),70,(0,0,0),8,.25); g.rect(x0,ry,L*eo(t/.7),70,SUN,8)
                prog=a if not ncut else lp(SL[ncut-1][2],SL[ncut-1][3],eo((t-tm[ncut-1])/.35))
                g.rect(x0,ry,L*prog,70,BURN,8)
                for k in range(51):
                    xx=x0+L*k/50/.998
                    if xx<x0+L*eo(t/.7): g.line(xx,ry,xx,ry+(40 if k%10==0 else 18),INK,5 if k%10==0 else 2.5)
                for k in range(1,5):
                    if x0+L*k/5<x0+L*eo(t/.7): g.text(f'${k}',x0+L*k/5/.998,ry+52,32,INK,'b')
                if ncut:
                    X=x0+L*prog; g.poly([(X,ry+4),(X-22,ry-26),(X+22,ry-26)],WHITE)
            # etiqueta do preco
            if t<tt or 1:
                ty=78
                tag(g,330 if t<tl else lp(330,470,ez((t-tl)/.5)),ty+(0 if t<tl else 444*ez((t-tl)/.5)),'$4.99',78+14*math.exp(-abs(t-A('four',1)-.1)*5)+(48*ez((t-tl)/.5) if t>tl else 0),math.sin(t*2)*2,SUN)
            # fatias que ja cairam
            for k,(w,lab,c0,c1) in enumerate(SL):
                if t<tm[k]: continue
                u=ez((t-tm[k])/.42); cx=x0+L*(c0+c1)/2; X=lp(cx,SLX[k],u); o=oz(k); y=lp(Y,760,u)+o*620; s=lp(1,.8,u)
                if o>=1: continue
                with g.at(X,y,math.sin(u*math.pi)*(-7 if k%2 else 7),s): g.c.translate(-(cx-960),0); sub(g,0,0,L,260,cut=(c0,c1),sh=u>.9)
                v=ob((t-tm[k]-.25)/.35)
                if v>0: _icon(g,k,SLX[k],904+o*500,max(v,.01),t); g.text(lab,SLX[k],990+o*500,46,WHITE,'b',maxw=210,a=1-o)
            if tm[0]+.4<t<tl: pill(g,SLX[0],742+oz(0)*620,'ABOUT $2',56,CREAM,INK,cl((t-tm[0]-.4)/.2)*(1-oz(0)))
            # o que ainda esta inteiro / o que sobra
            m=ez((t-tl)/.55); cx=x0+L*(a+1)/2
            X=cx if t<tl else lp(cx,1340,m); y=Y+(0 if t<tl else 150*m); s=1 if t<tl else lp(1,1.75,m)
            jolt=sum(math.sin((t-q)*50)*9*math.exp(-(t-q)*9) for q in tm if 0<t-q<.6)
            with g.at(X+jolt,y,0,s): g.c.translate(-(cx-960),0); sub(g,0,0,L,260,cut=(a,1),face=None if ncut<6 else 'worry',t=t,sh=t>tl) if ncut<6 else sub(g,0,0,L,260,cut=(a,1),sh=False)
            if t>tl+.3: eyes(g,1340+jolt,y-235,30,'worry',t)
            # faca
            if t<tm[-1]+.6:
                nx=min(ncut,5) if not(ncut and t-tm[ncut-1]<.3) else ncut-1; pv=x0+L*SL[max(nx-1,0)][3]; X=x0+L*SL[nx][3]
                if nx>0: X=lp(pv,X,ez((t-tm[nx-1]-.3)/max(.2,(tm[nx]-tm[nx-1])*.4)))
                k=kn(t,tm[nx]); knife(g,X,Y+110-k*215,400,0,cl((tm[-1]+.6-t)/.2)*cl(t/.2))
            if tt<t<tl:
                v=ob((t-tt)/.35); pill(g,x0+L*.43,Y-10,'TOTAL: WELL OVER $4',84,RED,WHITE,cl(v)*(1-out))
                g.hand('slices after food: a sketch',x0+L*.43,Y+78,46,CREAM,(t-tt-.3)/.4,'m',a=1-out)
            if t>tl: g.arrow([(860,515),(960,470),(1070,505)],CREAM,14,(t-tl-.3)/.4,40)
            if t>tless: big(g,'LESS THAN $1',1340,850,120,SUN,(t-tless)/.4,maxw=900); 
            if t>tl+.2: g.hand('left for the store',1340,960,72,CREAM,(t-tless-.3)/.5,'m')
    if t>tL:
        tf=A('fifty')-.1; q=ez((t-tL)/.5); gr=ez((t-tf)/.7)
        with g.al(q):
            g.text('HIS LABOR COST',960,82,80,WHITE,'bu')
            base=930; h0=350
            g.rect(200,base,1520,14,CREAM,6,.8)
            for x,hh,lab,k in((560,h0*eo((t-tL-.1)/.5),'10 YEARS EARLIER',0),(1240,h0*eo((t-tL-.3)/.5)+h0*.5*gr,'2018',1)):
                g.grad(x-170,base-hh,340,hh,(255,214,120) if k==0 else mx((255,214,120),(240,96,60),gr),(224,150,60) if k==0 else mx((224,150,60),(180,40,40),gr),16)
                if hh>300: 
                    apron(g,x,base-hh+4,230,t=t+k,la=20+(60*abs(math.sin(t*9)) if k else 0),ra=20+(60*abs(math.cos(t*9)) if k else 0)) if k==0 or gr<1.1 else 0
                g.text(lab,x,995,52,WHITE,'b')
            if gr>0:
                y=base-h0; g.curve([(740,y),(1060,y)],WHITE,5,.7); big(g,'+50%',1240,base-h0*.72,120,WHITE,(t-tf-.1)/.4); g.arrow([(1520,y),(1520,y-h0*.25),(1520,y-h0*.5*max(gr,.2))],SUN,18,gr,50)

def s_hands(g,t,d,A):
    bg(g,b_kitchen); g.rect(0,0,W,790,(6,30,30),0,.28); tq=A('People')-.12; tm=A('many')
    # trilho de comandas
    g.rect(0,96,W,26,(90,98,112)); g.rect(0,96,W,7,WHITE,0,.4); r=random.Random(8)
    sway=lambda k: math.sin(t*5+k)*3
    for k in range(34):
        q=.05*k**1.18-.35; row=k//13; x=95+(k%13)*145+(row*52); rr=r.uniform(-5,5); no=r.randint(20,99)
        u=(t-q*1.15)/.28
        if u<=0: continue
        y=112+row*74+(1-ob(u))*-260
        with g.at(x,y,rr+sway(k)):
            g.rect(-50+5,6,100,138,(0,0,0),4,.25); g.rect(-50,0,100,138,(255,250,226) if k%3 else (255,232,150),4); g.text(f'#{no}',0,26,30,RED,'b')
            for j in range(4): g.rect(-36,54+j*19,72*(.6+.4*((k*7+j*3)%5)/4),7,(150,140,130),3)
    # relogio acelerado
    cx,cy=1620,560; g.circ(cx+8,cy+12,150,(0,0,0),.3); g.circ(cx,cy,150,INK); g.circ(cx,cy,134,CREAM)
    for k in range(12): an=k*math.pi/6; g.line(cx+math.cos(an)*112,cy+math.sin(an)*112,cx+math.cos(an)*124,cy+math.sin(an)*124,INK,7)
    an=t*2.6-1.57; g.poly([(cx,cy)]+[(cx+math.cos(-1.57+(an+1.57)%6.283*j/14)*108,cy+math.sin(-1.57+(an+1.57)%6.283*j/14)*108) for j in range(15)],BURN,.35); g.line(cx,cy,cx+math.cos(an)*104,cy+math.sin(an)*104,RED,12); g.line(cx,cy,cx+math.cos(an/12-1)*66,cy+math.sin(an/12-1)*66,INK,14); g.circ(cx,cy,13,INK)
    # miller com duas maos frenéticas
    f=t*11; la,ra=30+16*math.sin(f),30+16*math.sin(f+1.9); hx,hy=960,1290; hh=880
    apron(g,hx,hy,hh,skin=0,hair=(120,110,104),la=la,ra=ra,t=t)
    for k in range(3):  # suor
        q=(t*1.3+k*.33)%1; g.circ(hx+(110 if k%2 else -110)+q*40*(1 if k%2 else -1),470+q*130,9*(1-q)+2,(140,210,240),1-q)
    counter(g,830)
    g.rect(0,900,W,90,(60,66,80)); o=(t*230)%80
    for k in range(26): g.line(k*80-o,904,k*80-o-24,986,(86,94,110),5)
    for k in range(-1,5):  # so uma pronta de cada vez
        x=k*560+(t*230)%560-160
        if x<960-40: g.grad(x-190,908,380,44,BREAD,CRUST,20); g.rect(x-176,906,352,12,(250,226,170),6)
        else: sub(g,x,912,400,96,sh=False,seed=k+3)
    for s,a in((-1,la),(1,ra)): # maos em primeiro plano
        x=960+s*(120+30*math.sin(f+(1.9 if s>0 else 0))); y=850+26*math.sin(f*1.0+(0 if s<0 else 2)); g.line(x+s*110,y-120,x,y,(190,186,176),56); g.circ(x,y,36,SKIN[0]); [g.line(x-s*6+j*12-12,y+18,x-s*12+j*12-12,y+46,SKIN[0],13) for j in range(3)]
    if t>tq:
        bubble(g,410,610,660,310,(800,560),(t-tq)/.35)
        if t>tq+.1:
            g.text('ONLY SO MANY',410,555,66,INK,'b',a=cl((t-tq-.1)/.2)); g.text('SANDWICHES',410,635,66,FOREST,'b',a=cl((t-tq-.2)/.2)); 
            if t>A('per')-.1: g.text('PER HOUR',410,712,58,RED,'b',a=cl((t-A('per')+.1)/.2))

def mega(g,x,y,s,t,on=0.):
    with g.at(x,y,-8+math.sin(t*14)*5*on,s):
        g.poly([(-150,-34),(70,-130),(70,130),(-150,34)],SUN); g.oval(40,-130,62,260,(214,150,30)); g.oval(52,-104,38,208,(120,76,20)); g.rect(-196,-42,56,84,INK,14); g.rect(-96,34,40,92,INK,12)
        if on>0:
            for k in range(3): r=150+k*50+((t*120)%50); g.c.drawArc(skia.Rect.MakeXYWH(60-r,-r,2*r,2*r),-28,56,False,g.p(WHITE,on*(1-(r-150)/160),12))
def s_topcut(g,t,d,A):
    te=A('Eight')-.15; tc=A('forty')-.15; an=A('Another')-.1; ta=A('twenty-two')-.15; tb=A('And',1)-.15
    if t<tb:
        bg(g,b_diag,(250,236,204),(246,226,184)); L=960; y=420; x=960; a=.08; b=1-.045
        ts=te; tz=an+.35; u1=ez((t-ts)/.35); u2=ez((t-tz)/.35); m1=ez((t-ts-.45)/1.25); m2=ez((t-tz-.45)/1.1)
        # trilhos
        rails(g,880); g.rect(0,960,W,120,(52,50,60))
        hq(g,205,880,520,t,face='happy' if t>ts+1.3 else 'x',grow=0); mega(g,1660,640,1.0,t,cl((t-tz-1.4)/.2)); g.rect(1640,740,40,140,(80,84,100)); g.rect(1570,860,180,22,(80,84,100),6)
        # procura: lupa em HQ
        g.rect(x-L/2-60,y+92,L+120,24,(186,128,78),10); g.poly([(x-26,y+116),(x+26,y+116),(x+60,880),(x-60,880)],(150,100,60))
        jolt=sum(math.sin((t-q)*50)*8*math.exp(-(t-q)*9) for q in(ts,tz) if 0<t-q<.6)
        sub(g,x+jolt,y,L,230,cut=(a if t>ts else 0,b if t>tz else 1),face='shifty' if t<ts else 'worry',t=t,sh=False)
        if t<te: # contorno piscando
            q=ez((t-A("headquarters'"))/.3); g.rect(x-L/2-14,y-200,L*.08+22,300,RED,12,q*(.6+.4*math.sin(t*12)),8); g.text('WHOSE SLICE?',x+140,130,96,INK,'bu',a=q)
        tag(g,x,lp(-120,150,eo((t-te)/.4)),'$4.99',90,math.sin(t*2)*2,SUN) if t>te else 0
        def cart(X,Y,c0,c1,lab,al):
            g.rect(X-70,Y-34,140,24,(60,66,84),6); [g.circ(X+k*40,Y-8,15,INK) for k in(-1,1)]
            with g.at(X,Y-130): g.c.translate(-(-L/2+L*(c0+c1)/2),0); sub(g,0,0,L,230,cut=(c0,c1),sh=False)
        if t>ts:
            Xs=x-L/2+L*a/2; X=lp(lp(Xs,Xs-95,u1),430,m1); Y=lp(y+130,880,ez((t-ts-.25)/.45)); cart(X,Y,0,a,'',1)
            pill(g,300,170,'8% ROYALTY',50,FOREST,WHITE,cl((t-A('royalties')+.1)/.2) if t>A('royalties')-.1 else 0) if t>A('royalties')-.1 else 0
            if t>tc: big(g,'40¢',715,690,150,FOREST,(t-tc)/.4,sh=0)
        if t>tz:
            Xs=x+L/2-L*.045/2; X=lp(lp(Xs,Xs+95,u2),1440,m2); Y=lp(y+130,880,ez((t-tz-.25)/.45)); cart(X,Y,b,1,'',1)
            if t>A('advertising')-.1: pill(g,1660,440,'4.5% ADS',50,BURN,WHITE,cl((t-A('advertising')+.1)/.2))
            if t>ta: big(g,'22¢',1190,690,130,BURN,(t-ta)/.4,sh=0)
        for tk,X in((ts,x-L/2+L*a),(tz,x+L/2-L*.045)):
            if -.7<t-tk<.4: knife(g,X,y+100-kn(t,tk)*190,380,0,cl((t-tk+.7)/.2)*cl((tk+.4-t)/.15))
    else:
        q=t-tb; tm=A('made')-.1; tl=A('lost')-.1
        g.grad(0,0,960,H,(150,214,190),(226,244,214)); g.grad(960,0,960,H,(66,52,74),(110,66,70)); 
        if t<tm: g.rect(0,0,960,H,(20,40,50),0,.35)
        rails(g,900); g.rect(0,985,W,95,(52,50,60)); lost=ez((t-tl)/.3); made=ez((t-tm)/.3)
        hq(g,960,900,620,t,face='happy',label='HQ + ADS')
        for s,on,lab,c,v in((-1,1,'MADE $1',FOREST,made),(1,1-.75*lost,'LOST $1',RED,lost)):
            X=960+s*640; cshop(g,X,900,430,on if s>0 else .5+.5*made,seed=1); 
            own=960+s*330; apron(g,own if 0 else X-s*0,0,1) if 0 else 0
            if v>0: big(g,lab,X,440,96,c if s<0 else (255,120,110),v,sh=0 if s<0 else 6)
            if v>0: 
                for k in range(3):
                    p=(q*.9+k/3)%1; yy=lp(520,740,p) if s>0 else lp(740,520,p); coin(g,X+s*(170+k*28),yy,26,'$',math.cos(t*6+k),GOLD if s<0 else (200,110,100),(1-p)*v)
            for k in range(3): # fatia sempre sai
                p=(q*.55+k/3)%1
                x=lp(960+s*430,960+s*150,p); 
                with g.at(x,840-math.sin(p*math.pi)*120,s*-7*math.sin(p*6.28),1): g.c.translate(262,0); sub(g,0,0,600,120,cut=(0,.125),sh=False,seed=2) 
        g.rect(957,0,6,190,WHITE,0,.0)
        pill(g,960,110,'62¢ LEAVES EITHER WAY',64,SUN,INK,cl(q/.25))
        g.hand('40 + 22',960,206,64,INK if 0 else CREAM,0)

def pile(g,x,y,val,k,col=GOLD,u=1.,w=150,seed=1):
    """pilha de moedas proporcional; devolve o topo"""
    hh=val*k*u; n=int(hh/20+.99); r=random.Random(seed)
    for i in range(n):
        yy=y-i*20-24; dx=r.uniform(-5,5); g.rect(x-w/2+dx,yy+8,w,20,mx(col,(0,0,0),.42),9); g.rect(x-w/2+dx,yy+4,w,16,col,8); g.rect(x-w/2+dx+12,yy+7,w-24,4,WHITE,2,.35)
    return y-n*20
def s_scale(g,t,d,A):
    tn=A('Now')-.15; tsame=A('sandwiches')-.1; t2=A('Two',0)-.1 
    ev=[dict(q=A('hundred',0)-.1,c=A('dollar',0)-.1,y=A('hundred',1)-.1,h=A('forty-eight')-.15,n=100,p='$6',cl='$1.50',you=150,hq=48),
        dict(q=A('two',0)-.1,c=A('quarter')-.15,y=A('fifty',2)-.1,h=A('eighty')-.15,n=200,p='$5',cl='25¢',you=50,hq=80)]
    m=ez((t-tn)/.55); sp=lp(1920,960,m)  # divisoria entra da direita
    for i,e in enumerate(ev):
        if i and m<=0: continue
        ox=0 if i==0 else sp
        g.c.save(); g.c.clipRect(skia.Rect.MakeLTRB(ox,0,sp if i==0 else W,H),True)
        cx=lp(960,480,m) if i==0 else sp+480
        if i==0: g.grad(0,0,W,H,(142,208,196),(226,242,214))
        else: g.grad(sp,0,960,H,(255,206,110),(255,232,176))
        g.grad(ox,985,W,95,(96,88,84),(70,64,66)); g.rect(ox,985,W,8,CREAM)
        X=cx-480; g.text(('ONE WEEK','ANOTHER WEEK')[i],cx,172,42,INK,'m',a=.75)
        # loja + fila
        cshop(g,X+175,560,270,seed=i)
        g.rect(X+30,560,900,10,INK,4,.35)
        n=10*(i+1); 
        for k in range(n):
            row=k//10; q=(t-e['q']+.45-k*.07)/.5
            if q<=0: continue
            col=[BLUE,TOM,(120,90,170),(240,150,60),TEAL][k*3%5]; xx=X+378+(k%10)*53+row*0; yy=558
            hgt=170; Y=yy-(150 if 0 else 0)
            if row==1: continue
            person(g,lp(xx+900,xx,eo(q)),Y,hgt,col,k%4,la=15,ra=15,t=t+k,walk=1 if q<1 else .15)
            if i:
                q2=(t-e['q']-.35-k*.05)/.5
                if q2>0: person(g,lp(xx+900,xx+28,eo(q2)),Y+58,hgt,[(240,150,60),TEAL,BLUE,TOM,(120,90,170)][k%5],(k+1)%4,la=15,ra=15,t=t+k*2,walk=1 if q2<1 else .15)
        u=(t-e['q'])/.4
        if u>0: big(g,f"{e['n']} × {e['p']}",X+650,326,104,INK,u,sh=0,maxw=560)
        u=(t-e['c'])/.35
        if u>0: pill(g,cx,240,f"YOU CLEAR {e['cl']} EACH",46,SUN if i==0 else CREAM,INK,cl(u))
        # pilhas
        K=1.7; by=985
        for q0,q1,vx in((e['c'],e['y']+.7,X+270),(e['h']-.5,e['h']+.7,X+690)):  # moedas saindo da loja
            if q0<t<q1+.4:
                for k in range(6):
                    p=((t-q0)*1.1+k/6)%1; 
                    if t-p/1.1<q1 and t-p/1.1>q0-.02: coin(g,lp(X+240,vx,p),lp(500,940,p)-math.sin(p*math.pi)*70,24,'$',math.cos(t*8+k),GOLD if vx<X+400 else (120,214,150))
        for nm,vx,vv,te,c,sd in(('YOU',X+270,e['you'],e['y'],GOLD,3),('HQ',X+690,e['hq'],e['h'],(120,214,150),5)):
            u=eo((t-te)/.7); g.rect(vx-115,by-6,230,8,INK,4,.35)
            if t>te:
                top=pile(g,vx,by,vv,K,c,u,210,sd); g.text(f"${int(vv*u+.5)}",vx,top-58,92,INK,'bu')
            g.text(nm,vx,1036,56,WHITE,'b')
        g.c.restore()
    if m>0: g.rect(sp-6,0,12,H,CREAM)
    pill(g,960,82,'MADE-UP EXAMPLE',50,INK,SUN)
    if t>tsame:
        q=ez((t-tsame)/.3); r=.6+.4*math.sin(t*8)
        g.rect(40,672 if 0 else 748,880,4,INK,0,0)
        u=(t-A('different')+.15)/.4
        if u>0:
            with g.at(960+270,718,0,max(ob(u),.01)): pill(g,0,0,'YOU -$100',62,RED,WHITE)
        u=(t-A('Two',1)+.1)/.4
        if u>0: 
            with g.at(960+690,682,0,max(ob(u),.01)): pill(g,0,0,'HQ +$32',62,FOREST,WHITE)

def neon(g,x,y,s,z,on,t,col=(255,90,70),w=None):
    """letreiro de neon numa placa"""
    w=w or g.tw(s,z,'bu')+z*.9; h=z*1.55; fl=on
    g.rect(x-w/2+10,y-h/2+14,w,h,(0,0,0),26,.4); g.rect(x-w/2,y-h/2,w,h,(30,28,48),26); g.rect(x-w/2+12,y-h/2+12,w-24,h-24,mx((70,66,90),col,fl),18,1,8)
    if fl>.05: g.glow(x,y,w*.75,col,.42*fl)
    g.text(s,x,y,z,mx((74,70,94),(255,246,214),fl),'bu',st=5 if fl>.3 else 0,sc=col)
def s_revolt(g,t,d,A):
    tf=A('faded')-.1; t12=A('2012')-.15; th=A('Then')-.15; t17=A('2017')-.15; tb=A('back')-.1; t4=A('Four',0)-.05; tp=A('More')-.15; tl=A('In',1)-.1
    if t<tp:
        bg(g,b_night); g.rect(0,1000,W,80,(20,22,40)); 
        on=1. if t<tf else cl(1-(t-tf)/.9)*(.5+.5*(math.sin(t*47)>-.2)) ; back=t>t4
        on2=0 if not back else (1 if t>t4+.45 else (math.sin(t*60)>0)*.9)
        z=1+.05*ez(t/tp)
        with g.at(960,900,0,z):
            g.c.translate(-960,-900); light=max(.45,on,on2); cshop(g,500,960,620,light,seed=2)
            g.line(1190,960,1190,330,(60,64,86),26)
            if not back: neon(g,1190,320,'$5',230,on,t)
            else: neon(g,1190,320,'$4.99',190,on2,t)
            if tf+.7<t<t4:  # teia/poeira
                pass
            # clientes: param na luz, depois vao embora
            ts=A('customers')-.2
            for k in range(7):
                xx=700+k*105+(260 if k>3 else 0); col=[BLUE,TOM,(120,90,170),(240,150,60),TEAL][k%5]
                if t<th: 
                    q=eo((t+.6-k*.05)/.8); go=0
                    leave=ez((t-tf-.5-k*.25)/1.6) if k%2 else 0
                    X=xx-(1-q)*0+leave*1500
                    w=1 if 0<leave<1 else .1
                else:
                    leave=ez((t-ts-k*.28)/1.7) if k<6 else 0; ret=0; X=xx+leave*1500; w=1 if 0<leave<1 else .1
                    if k==6: X=xx
                if X<2100: person(g,X,1010,250,col,k%4,la=20,ra=20,t=t+k,walk=w)
        if t12<t<th: signplate(g,340,150,480,'2012',u=ob((t-t12)/.35))
        if t>t17: signplate(g,340,150,480,'LATE 2017',u=ob((t-t17)/.35))
        if tb-.35<t<t4+.0: 
            g.text('COMING BACK...',1190,545,74,SUN,'bu',a=cl((t-tb+.35)/.2))
        if t<.8: pass
    elif t<tl:
        q=t-tp; bg(g,b_flat,(196,60,48),(130,26,34)); rays(g,960,560,(255,200,120),.07,t); tk=A('signed')
        for s,k in((-1,0),(1,1),(-1,2),(1,3)): 
            x=960+s*(560+(k//2)*230); apron(g,x,1120+(k//2)*0,560-(k//2)*50,skin=k,la=150+math.sin(t*9+k)*14 if s<0 else 20,ra=150+math.sin(t*8+k)*14 if s>0 else 20,t=t)
            hx=x+s*150; 
        for j in(2,1): paper(g,960+j*16,600+j*12,820,900,j*2.2-1)
        paper(g,960,590,820,900,0); u=eo(q/.4)
        g.text('PETITION',960,200,84,INK,'bu'); g.text('AGAINST THE $4.99 DEAL',960,276,42,RED,'b'); g.rect(590,316,740,5,INK)
        n=60; r=random.Random(4)
        for k in range(n):
            s=(q-.12-k*.035)
            if s<=0: continue
            cx=610+(k%6)*122; cy=364+(k//6)*61; v=cl(s/.22)
            if v<1: scrib(g,lp(r.uniform(200,1700),cx,ez(v)),lp(-60,cy,ez(v)),96,k)
            else: scrib(g,cx,cy,96,k)
            if k%6==0: g.rect(600,cy+24,720,2,(190,184,170))
        num=int(400*eo((t-A('More'))/1.0)); 
        with g.at(960,900+0,-5,ob((q-.35)/.4) if q>.35 else .01):
            g.rect(-330,-86,660,172,INK,26); g.text(f'{num}+ OWNERS' if num>=400 else f'{num} OWNERS',0,0,80,SUN,'bu',maxw=600)
    else:
        q=t-tl; bg(g,b_flat,(70,52,48),(36,26,30)); g.glow(960,480,900,(255,214,150),.28); tq=A('left')-.1
        for k in range(9): g.rect(0,k*124,W,3,(0,0,0),0,.16)
        # envelope abre, carta sobe
        u=eo((q-.1)/.8); op=ez((q-.35)/.4)
        ey=lp(1500,1010,eo(q/.45)); 
        g.poly([(330,ey-240),(960,ey-240-330*op),(1590,ey-240)],(206,176,130))
        ly=lp(1250,480,ez((q-.5)/.8)); 
        if ly<1240: 
            paper(g,960,ly,1300,800,math.sin(t*.8)*.4); y=ly-400; 
            if t<tq+.0: 
                g.text('ABOUT THE PROMOTIONS',960,y+90,46,(110,100,96),'s'); 
                lines(g,420,y+170,1080,int(cl((q-1.0)/1.2)*6)+1,58,seed=5,h=14); 
            else:
                g.text('“',400,y+140,220,BURN,'s')
                T=lambda w,n=0: A(w,n)-.08
                words(g,['left','many','franchisees'],960,y+190,96,t,[T('left'),T('many'),T('franchisees')])
                words(g,['UNPROFITABLE,'],960,y+335,120,t,[T('unprofitable')],BURN,'bu')
                words(g,['and','even'],960,y+470,84,t,[T('and'),T('even')])
                ti=T('insolvent')
                if t>ti: big(g,'INSOLVENT',960,y+620,150,RED,(t-ti)/.3,sh=0); 
        g.poly([(330,ey-240),(960,ey+40),(1590,ey-240),(1590,ey+400),(330,ey+400)],(226,198,152)); g.poly([(330,ey-240),(960,ey+40),(1590,ey-240)],(180,150,108),1,5,False)
        if t<tq+9: pill(g,960,ey+18 if 0 else 1010,'ONE OWNER, IN A LETTER',44,INK,CREAM,cl((q-.8)/.3))

def b_street(g,y,a,b,gr=(70,74,96)):
    b_flat(g,a,b); g.grad(0,y,W,H-y,gr,mx(gr,(0,0,0),.45)); g.rect(0,y,W,10,mx(gr,WHITE,.4))
def s_dies(g,t,d,A):
    ts=A('September')-.2; ty=A('2020')-.2; t2=A('Two',0)-.12; tl=A('That')-.05; tw=A('weeks')-.05
    if t<ty:
        bg(g,b_street,900,(150,206,214),(236,240,214),(120,118,112)); m=ez((t-ts)/.6)
        with g.at(0,0):
            X=lp(960,-500,m); 
            if m<1:
                hq(g,X-300,900,650,t,face='happy'); 
                u=(t-A('most')+.35)/.35; bubble(g,X+300,360,840,270,(X-190,440),u)
                if u>.4: g.text('MOST LOCATIONS',X+300,310,78,INK,'b',a=cl(u-.4)); 
                if t>A('supported')-.1: g.text('SUPPORT IT',X+300,408,92,FOREST,'bu',a=cl((t-A('supported')+.1)/.2),maxw=760)
                for k in range(4): 
                    v=ob((t-.12-k*.13)/.4); 
                    if v>0: cshop(g,X+70+k*245,900,225*max(v,.01),seed=k)
        if m>0:
            X=lp(1920,0,m)
            for k in range(4):
                x=X+270+k*460; td=A('decide')-.3+k*.32; yes=k in(0,2); u=ez((t-td)/.25) if t>td else 0
                cshop(g,x,900,390,1,seed=k); apron(g,x+120,985,300,t=t+k,skin=k,la=20,ra=lp(20,150,u)-abs(math.sin(t*6))*10*u)
                # placa giratoria na frente de cada loja
                flip=abs(math.cos(u*math.pi)) if u<1 else 1
                g.line(x-60,985,x-60,860,INK,12)
                with g.at(x-60,800,0,1):
                    g.c.scale(max(flip,.04),1)
                    c=SUN if u<.5 else (FOREST if yes else RED); g.rect(-110,-64,220,128,INK,18); g.rect(-102,-56,204,112,c,14)
                    g.text('$4.99' if u<.5 or yes else 'NOPE',0,0,62,INK if u<.5 else WHITE,'bu',maxw=184)
            if m>.8: signplate(g,960,210,900,'YOUR STORE, YOUR CALL','SEPTEMBER 2018',u=ob((t-ts-.5)/.35))
    else:
        q=t-ty; bg(g,b_street,930,(255,170,90),(255,226,160),(104,84,92)); rays(g,960,430,WHITE,.09,t)
        cshop(g,960,930,560,1,seed=3); 
        lt=t-tl; ang=0; fall=0
        if lt>0: ang=math.sin(lt*7)*4*math.exp(-lt*1.2)+22*ob(lt/.6)*(lt>0)
        if t>tw+.15: f=(t-tw-.15); fall=min(1,(f/.38)**2)
        # letreiro pendurado
        dy=lp(-420,0,bnc((t-A('tried')+.45)/.7)); sx,sy=960,330
        if fall<=0: g.line(520,0,520,lp(-200,165,cl(dy/420+1)),INK,9)
        if t<tl: g.line(1400,0,1400,lp(-200,165,cl(dy/420+1)),INK,9)
        else: g.line(1400,0,1400+math.sin(t*8)*18,95,INK,9)
        if q>.2:
            with g.at(520,160+dy+fall*600,ang if fall==0 else lp(22,8,fall)):
                g.rect(-20+10,14,920,290,(0,0,0),30,.3); g.rect(-20,0,920,290,(40,30,60),30); g.rect(-6,14,892,262,SUN,20,1,8)
                if lt<=0 or math.sin(t*30)>.2 and fall==0: g.rect(-6,14,892,262,(255,120,70),20,.35)
                g.text('2 FOR $10' if t>t2 else '...',440,82,104,(255,246,214) if fall==0 else (150,140,160),'bu',maxw=820)
                for k in(0,1): 
                    if t>A('footlongs')-.25+k*.2: sub(g,235+k*410,222,350,84,sh=False,seed=k+2)
        if fall>=1:
            f=t-tw-.53; r=random.Random(3)
            for k in range(16): g.circ(960+r.uniform(-520,520)*(1+f),930-r.uniform(0,90)*min(1,f*4),r.uniform(20,60)*(1-cl(f/1.2)),(230,210,190),.7*(1-cl(f/1.2)))
        # calendario de folhas
        cx=240; cy=640
        if t<tl: calpage(g,cx,cy,270,'YEAR','2020',-3,cl(q/.2))
        else:
            n=min(14,1+int(14*cl(lt/max(.4,tw-tl)))); calpage(g,cx,cy,270,'DAY',str(n),-3)
            for k in range(1,14):
                tk=tl+(tw-tl)*k/14; f=t-tk
                if 0<f<.75: calpage(g,cx+f*(170+k*23)*(1 if k%2 else .4),cy-f*420+f*f*760,250,'DAY',str(k),-3+f*(200 if k%2 else -160),1-cl((f-.4)/.35))
        if t>tw: 
            stamp(g,1545,620,'2 WEEKS',88,(t-tw)/.25)

def b_noir(g):
    g.rect(0,0,W,H,(16,18,34)); r=random.Random(2)
    for j in range(25):
        for i in range(-1,18): g.rect(i*116+(j%2)*58,j*35,110,29,mx((30,32,54),(24,26,46),r.random()),3)
    g.grad(0,860,W,220,(34,34,54),(12,12,24)); g.rect(0,850,W,12,(10,10,20))
def s_killer(g,t,d,A):
    bg(g,b_noir); tm=A('Many')-.1; tg=A('greedy')-.45; tk=A('doing')-.2; tb=A('But')-.1; tn=A('whole')-.35
    dark=ez((t-tb)/.35); xs=[330,645,960,1275,1590]
    # sombra gigante atras (fileira de lojas) no fim
    if dark>0:
        for k in range(6): 
            u=ob((t-tb-.1-k*.07)/.4)
            if u>0: cshop(g,160+k*320,850,312,.6,seed=k,sy=u*1.5)
        g.rect(0,0,W,860,(14,16,50),0,.5*dark); g.glow(960,500,900,(120,140,255),.16*dark)
    # holofotes
    for k,x in enumerate(xs):
        on=ez((t-tm-k*.16)/.2)*(1-dark); sw=math.sin(t*1.6+k*1.3)*130*(1-on) if t<tm+k*.16 else 0
        a=(.07+.12*on)*(1-dark); X=x+sw; g.poly([(x-26,-10),(x+26,-10),(X+185,960),(X-185,960)],(255,240,190),a); g.oval(X-185,920,370,76,(255,240,190),a*1.5)
    # vitima no chao: contorno de giz
    for k,x in enumerate(xs):
        on=ez((t-tm-k*.16)/.25); lt=on*(1-dark); y=965; h=560
        step=(1-on)*0
        if on<=0: 
            with g.at(0,0): person(g,x,y-14,h*.96,skin=0,la=16,ra=16,t=t,sil=(5,6,14)); g.rect(x-10,y-h*.93,h*.14,h*.02,(5,6,14),5)
            eyes(g,x,y-14-h*.86,13,'shifty',t+k)
        elif dark>.45:
            person(g,x,y,h,la=16,ra=16,t=t+k,sil=(7,8,20)); g.rect(x,y-h*.945,h*.13,h*.022,(7,8,20),5); eyes(g,x,y-h*.9,13,'worry',t+k)
        else:
            apron(g,x,y,h,skin=(k*3+2)%4,la=16,ra=62+math.sin(t*10+k)*5*(t>tk),t=t+k,hair=[(50,34,28),(120,110,104),(30,24,24),(90,54,30),(60,50,50)][k])
            calc(g,x+h*.285,y-h*.62,88,['4.99','-RENT','-FOOD','-PAY','= ?'][int(t*4+k)%5] if t>tk else '0',6,1-dark)
    if t<tm: 
        g.text('WHO TURNED ON',960,110,74,CREAM,'bu',a=ez((t-.1)/.3)); 
        with g.at(960,235): 
            sub(g,0,0,520,100,t=t,sh=False); tag(g,310,-20,'$5',56,8+math.sin(t*4)*5,SUN)
    elif t<tg: big(g,'THE SHOP OWNERS',960,150,120,SUN,(t-tm-.35)/.4)
    elif t<tb:
        u=ob((t-tg)/.35); s=max(u,.01)
        if t<tk:
            with g.at(960,170,0,s):
                g.circ(-170,20,78,(150,110,64)); g.poly([(-205,-50),(-135,-50),(-150,-84),(-190,-84)],(150,110,64)); g.text('$',-170,26,90,SUN,'d'); g.text('GREED',150,10,120,CREAM,'bu'); 
            q=cl((t-A('greedy')-.1)/.25); g.curve([(660,250),(1330,90)],RED,24,1,q) if q>0 else 0
        else: big(g,'JUST MATH',960,160,150,LIME,(t-tk)/.4)
    else:
        if t>tn: big(g,'NOT THE WHOLE ANSWER',960,200,128,WHITE,(t-tn)/.35,maxw=1700)
        g.rect(0,0,W,H,(0,0,10),0,.0)

# ================= C5 =================
def _clay(n):
    """posicoes (x,chao,largura) das n lojas"""
    if n==1: return [(960,760,620)]
    if n==2: return [(510,760,520),(1410,760,520)]
    if n==4: return [(260+k*467,760,390) for k in range(4)]
    if n==8: return [(260+(k%4)*467,(505,955)[k//4],330) for k in range(8)]
    return [(135+(k%8)*236,(505,955)[k//8],196) for k in range(16)]
def _cper(n,i):
    """posicao/altura da pessoa i quando ha n lojas"""
    L=_clay(n); m=16//n; k=i//m; j=i%m; x,y,w=L[k]
    if n==1: return (x-520+(j%8)*148+(j//8)*66,850+(j//8)*105,300)
    if n==2: return (x-235+(j%4)*145+(j//4)*50,850+(j//4)*100,280)
    if n==4: return (x-135+j*90,850+(j%2)*50,250)
    if n==8: return (x-45+j*92,y+40,200)
    return (x-22,y+34,150)
def b_city(g):
    g.grad(0,0,W,H,(150,214,222),(214,236,220)); g.grad(0,760,W,320,(204,198,184),(168,160,150))
def b_blocks(g):
    g.grad(0,0,W,H,(190,212,196),(204,220,200))
    for y in(505,955): g.rect(0,y-8,W,80,(176,170,162)); g.rect(0,y-8,W,6,CREAM)
def s_crowd(g,t,d,A):
    ts=A('added')-.1; te=A('store')-.05; T=[lp(ts,te,k/3) for k in range(4)]
    tz=A('deal')-.3; tpk=A('packed')-.1; tth=A('thinned')-.15; tv=A('That',1)-.2; tk=A('killed')-.1
    cols=[BLUE,TOM,(120,90,170),(240,150,60),TEAL,(60,140,90)]
    if t<tv:
        st=sum(t>=q for q in T); n=2**st; u=ez((t-T[st-1])/.55) if st else 1; v=ez((t-T[2])/.5); z=ez((t-tz)/.7)
        # zoom final numa loja so
        fx,fy=_clay(16)[10][:2]; sc=lp(1,3.1,z)
        g.c.save(); g.c.translate(lp(0,960,z),lp(0,850,z)); g.c.scale(sc,sc); g.c.translate(-lp(0,fx,z),-lp(0,fy+34,z))
        bg(g,b_city)
        if v>0:
            with g.al(v): bg(g,b_blocks)
        L=_clay(n); P=_clay(max(1,n//2))
        for k in range(n):
            x,y,w=L[k]
            if st and u<1:
                if k%2==0 : px,py,pw=P[k//2]; x,y,w=lp(px,x,u),lp(py,y,u),lp(pw,w,u); cshop(g,x,y,w,seed=k)
                else:
                    f=cl((t-T[st-1])/.5); cshop(g,x,y-(1-bnc(f))*700,w,seed=k)
            else:
                cshop(g,x,y,w*(1 if st else ob((t+.3)/.5)),seed=k)
        for i in sorted(range(16),key=lambda i:_cper(n,i)[1]):
            x,y,h=_cper(n,i); wk=0
            if st:
                a=_cper(n//2,i); x,y,h=(lp(p,q,u) for p,q in zip(a,(x,y,h))); wk=1 if 0<u<1 else 0
            else:
                q=eo((t-.15-(i*7%16)*.115)/.8); wk=1-q; x+=(-1 if i%2 else 1)*(1-q)*1500
            hop=abs(math.sin(t*7+i))*10*(1-st/4) if not wk else 0
            person(g,x,y-hop,h,cols[i%6],i%4,la=(150 if i%3==0 and st<2 else 15),ra=15,t=t+i,walk=wk)
        if z>0: # fantasmas da multidao
            gh=ez((t-tpk)/.4)*(1-ez((t-tth)/.7)); 
            if gh>0:
                with g.al(gh*.62):
                    for i in range(14):
                        dx=(-1 if i%2 else 1)*(38+(i//2)*33); dr=ez((t-tth)/.8)*(60 if dx>0 else -60); person(g,fx-22+dx+dr,fy+30+(i%3)*5,140,sil=(250,252,255),t=t+i,la=15,ra=15)
        g.c.restore()
        if t<ts-.05:
            c=A('crowd',0)
            if t>c-.1: pill(g,960,90,'$5 NEEDS A CROWD',76,FOREST,WHITE,cl((t-c+.1)/.2)*cl((ts-t)/.2))
        elif z<=0 and st:
            pill(g,960,84,'THOUSANDS OF NEW U.S. STORES',64,INK,SUN,cl((t-ts)/.25))
        elif t>tpk and t<tth+.1: pill(g,960,90,'NEEDED: PACKED',72,FOREST,WHITE,cl((t-tpk)/.2))
        elif t>=tth+.1: pill(g,960,90,'GOT: ONE LONELY CUSTOMER' if 0 else 'GOT: THINNED OUT',72,RED,WHITE,cl((t-tth-.1)/.2))
    else:
        q=t-tv; bg(g,b_flat,(48,40,70),(20,18,38)); g.glow(960,520,900,(255,220,160),.25); u=eo(q/.45)
        with g.at(960,lp(1700,545,u),-1.5+math.sin(t)*.4):
            g.rect(-660+16,-450+20,1320,900,(0,0,0),12,.35); g.rect(-660,-450,1320,900,(252,246,230),12); g.rect(-630,-420,1260,840,FOREST,8,1,6)
            g.text('DEATH CERTIFICATE',0,-335,88,INK,'bu'); g.text('THE $5 FOOTLONG',0 if 0 else 0,-245,50,(110,100,96),'b')
            sub(g,0,-40,760,170,sh=False)
            for s in(-1,1):
                ex,ey=s*46,-120; g.circ(ex,ey,32,WHITE); [g.line(ex-15,ey-15*k,ex+15,ey+15*k,INK,9) for k in(-1,1)]
            g.curve([(-34,-52),(0,-74),(34,-52)],INK,8)
            g.text('CAUSE OF DEATH',0,130,56,INK,'b'); 0
        stamp(g,960,850,'A SPLIT CROWD',112,(t-tk)/.25,RED,-5); g.text('our analysis',960,1042,62,CREAM,'m',a=ez((t-tk-.5)/.4))
        if tk+.0<t<tk+.12: g.rect(0,0,W,H,WHITE,0,.35)

def s_avg(g,t,d,A):
    bg(g,b_flat,(250,226,170),(240,196,124)); t0=.25; t1=A('By')-.1; t2=A('twenty')+.0; tc=A('costs')-.2; tn=A("didn't")-.1
    u=eo((t-t0)/max(1,A('eighty')+.3-t0)); f=ez((t-t1)/max(.6,t2-t1)); val=480*u-60*f
    g.rect(0,900,W,180,(120,82,56)); g.rect(0,900,W,14,(170,120,84))
    # caixa registradora
    x=430; sh=math.sin(t*40)*4*(0<f<1)
    g.oval(x-330,880,660,50,(0,0,0),.25)
    g.grad(x-300,560,600,330,(24,112,84),(8,60,48),26); g.poly([(x-270,560),(x+270,560),(x+220,420),(x-220,420)],(18,92,70))
    for j in range(3):
        for i in range(6): g.circ(x-190+i*76,452+j*38,14,(SUN if (i+j)%4 else TOM) if not(int(t*9)%6==i and int(t*5)%3==j) else WHITE)
    g.rect(x-14,310,28,120,DST); g.rect(x-280,150,560,190,INK,24); g.rect(x-258,170,516,150,(20,50,42),14); g.text(f'${val:.0f}K',x+sh,246,132,mx(LIME,(255,130,100),f),'bu')
    dr=ez((t-t0)/.4); g.rect(x-280,700,560,150+30*dr,(200,206,214),12); g.rect(x-262,716,524,60,(60,50,44),8)
    for k in range(4): bill(g,x-195+k*130,742,112,0,'$')
    g.rect(x-280,776,560,74+30*dr,(150,160,172),12); g.rect(x-50,806,100,16,INK,8)
    if f>0:  # notas voando pra fora
        for k in range(12):
            p=(t-t1-k*.16)/1.3
            if 0<p<1: bill(g,x+100-p*(500+k*30)*(1 if k%2 else .55),720-math.sin(p*2.6)*(420+k*22)+p*90,120,p*300,'$',1-cl(p*3-2))
    # coluna de vendas (escala desde zero) x custos
    K=1.12; bx=1080; cx=1500; by=900; h=val*K; n=int(h/22)
    r=random.Random(3)
    for k in range(n): 
        dx=r.uniform(-6,6); g.rect(bx-130+dx,by-22*(k+1),260,21,(60,120,76),5); g.rect(bx-130+dx,by-22*(k+1),260,15,(150,204,150),5); g.rect(bx-26+dx,by-22*(k+1),52,17,CREAM,3)
    top=by-n*22
    g.text('SALES',bx,960 if 0 else 990,58,WHITE,'b')
    if u>=1 or t>t1: g.curve([(bx-170,by-480*K),(cx+170,by-480*K)],INK,4,.35)
    cs=[('RENT',.28,TOM),('PAY',.34,BLUE),('FOOD',.38,(240,140,50))]; y=by; hc=440
    for k,(nm,p,c) in enumerate(cs):
        v=(t-.05-k*.3)/.4
        if v>0:
            hh=hc*p; yy=y-hh-(1-bnc(v))*500; wob=math.sin(t*38)*3*(tc<t<tn+.3); g.grad(cx-140+wob,yy,280,hh-5,mx(c,WHITE,.15),mx(c,(0,0,0),.12),12); g.text(nm,cx+wob,yy+hh/2,60,WHITE,'b')
        y-=hc*p
    g.text('COSTS',cx,990,58,WHITE,'b')
    if t>1.6: eyes(g,cx,by-hc-26 if 0 else by-hc-40,24,'shifty' if t>tc else 'x',t)
    if t>t1: 
        g.arrow([(bx+185,by-480*K),(bx+185,by-450*K),(bx+185,by-420*K+4)],RED,14,f,34)
        
    if t>tn: 
        with g.at(cx+25,158,0,max(ob((t-tn)/.35),.01)): pill(g,0,0,'NOT SHRINKING',56,RED,WHITE)
    # ano
    yr=int(2012+7*f+.001); g.rect(bx-124,102,260,128,(0,0,0),20,.25); g.rect(bx-130,94,260,128,CREAM,18); g.rect(bx-122,102,244,112,FOREST,13); g.text(str(yr),bx,158,78,WHITE,'bu')
    if t<t1+9 and t>t0+1.6 and t<t1: pass

def b_quiet(g):
    b_flat(g,(26,58,54),(10,28,30)); 
    for k in range(17): g.rect(k*120,0,3,820,(0,0,0),0,.18)
    g.grad(0,820,W,260,(78,54,42),(40,28,24)); g.rect(0,800,W,26,(96,68,52))
def s_turn(g,t,d,A):
    tn=A('next')-.25; tc=A('closed')-.25; m=ez((t-tn)/.6); tm=A('more')-.2
    if m<1:
        with g.at(0,-H*m*1.0):
            bg(g,b_quiet); g.glow(960,430,620,(255,232,180),.42+.02*math.sin(t*5)); g.poly([(900,-20),(1020,-20),(1330,820),(590,820)],(255,240,200),.09)
            z=1+.04*ez(t/3)
            with g.at(960,400,0,z):
                g.rect(-226+12,-300+16,452,600,(0,0,0),10,.4); g.rect(-226,-300,452,600,(176,130,60),10); g.rect(-206,-280,412,560,(222,180,100),6); g.rect(-186,-260,372,520,(200,216,206),4)
                with g.clip(g.path([(-186,-260),(186,-260),(186,260),(-186,260)])): person(g,0,680,900,(60,72,96),0,(150,144,140),la=12,ra=12,t=0,tie=FOREST)
            with g.al(ez((t-.9)/.5)): 
                g.rect(600,846,720,176,(206,166,90),10); g.rect(612,858,696,152,(150,112,50),6,1,3); g.text('FRED DELUCA',960,908,72,INK,'b'); g.text('1947 - 2015',960,975,52,INK,'m')
            for s in(-1,1):  # velas
                x=960+s*520; g.rect(x-26,660,52,160,CREAM,8); g.rect(x-70,810,140,20,(176,130,60),8); fl=math.sin(t*11+s)*5; on=ez((t-.1-(s>0)*.3)/.4); g.glow(x,620,150,(255,190,90),.5*on)
                with g.at(x,656,fl,1,max(on,.01)): g.oval(-15,-62,30,62,(255,190,70)); g.oval(-8,-40,16,38,(255,246,200))
    if m>0:
        with g.at(0,H*(1-m)):
            bg(g,b_night,False); q=t-tn
            # duas linhas: o trem dos que fecham ultrapassa
            Xo=lp(700,1150,ez(q/3)); f=ez((t-tc+.35)/1.0); Xc=lp(lp(150,560,ez(q/2)),1330,f)
            for y,X,lab,on,c in((560,Xo,'OPENED',1,FOREST),(930,Xc,'CLOSED',0.,RED)):
                g.rect(0,y,W,14,(170,178,190)); g.rect(0,y+10,W,5,(90,96,110)); o=(t*(300 if on else 300+500*f*(1-f)*4))%120
                for k in range(-1,18): g.rect(k*120-o,y+14,64,22,(92,70,56),4)
                for k in range(3): 
                    xx=X-370-k*270; cshop(g,xx,y-34,236,on,closed=not on,seed=k); g.rect(xx-125,y-36,250,16,(60,66,84),6); [g.circ(xx+j*80,y-12,13,(30,32,42)) for j in(-1,1)]; g.rect(xx+125,y-32,30,8,(60,66,84))
                subtrain(g,X,y,480,t,1,on)
                if not on: g.rect(X-240,y-112,480,0,INK)
                if 1: pill(g,X,y-207,lab,58,c,WHITE,1)
            u=ob((q-.35)/.4); signplate(g,960,120,460,'2016',z=74,u=u)
            if t>A('first')-.1: g.hand('for the first time',1230,125,84,SUN,(t-A('first')+.1)/.5)

FL=[[(90,300),(420,300),(700,520),(1060,520),(1360,300),(1840,300)],[(90,760),(420,760),(820,400),(1200,400),(1500,640),(1840,640)],[(300,200),(300,560),(620,800),(1240,800),(1560,520),(1560,200)],[(90,530),(560,530),(860,700),(1300,700),(1840,470)],[(700,200),(700,420),(1000,800),(1000,830)],[(1180,200),(1180,560),(1420,800),(1840,800)]]
FC=[(66,190,140),(255,204,60),(236,104,72),(110,160,240),(190,130,230),(240,150,190)]
@functools.lru_cache(2)
def _dots():
    out=[];r=random.Random(12)
    for ln in FL:
        for (xa,ya),(xb,yb) in zip(ln,ln[1:]):
            D=math.hypot(xb-xa,yb-ya); n=int(D/52)
            for k in range(n):
                x,y=lp(xa,xb,k/n),lp(ya,yb,k/n)
                if all(math.hypot(x-p,y-q)>40 for p,q in out): out.append((x,y))
    r.shuffle(out); return out
def b_fmap(g):
    b_flat(g,(14,20,46),(8,12,30))
    for k in range(20): g.rect(k*100,0,2,H,WHITE,0,.03); g.rect(0,k*100,W,2,WHITE,0,.03)
    for ln,c in zip(FL,FC): [g.line(*a,*b,mx(c,(14,20,46),.55),16) for a,b in zip(ln,ln[1:])]
def s_fall(g,t,d,A):
    ev=[(A('Down')-.05,A('three')-.1,'357','2016'),(A('Then',0)-.05,A('eight',0)-.1,'866','2017'),(A('Then',1)-.05,A('more')-.05,'1,108','2018')]
    tt=A('Ten')-.1; to=A('Over')-.1; tg=A('gone')-.1; dots=_dots(); N=len(dots); dead=int(N*.31)
    bg(g,b_fmap); 
    # fracao apagada: proporcional ao total de lojas perdidas
    fr=.0; seq=[(ev[0][0],.6,357),(ev[1][0],.7,866),(ev[2][0],.8,1108),(tt,max(.8,to-tt+.5),8345-357-866-1108)]
    def dt(i):
        s=i/dead*8345
        for q,w,n in seq:
            if s<n: return q+w*s/n+.15
            s-=n
        return 99
    pulse=.5+.5*math.sin(t*3)
    for i,(x,y) in enumerate(dots):
        on=1.
        if i<dead:
            q=t-dt(i)
            if q>0:
                on=0 if q>.25 else (1 if int(q*30)%2 else .2)
                if q<.6: g.glow(x,y,130,RED,.9*(1-q/.6))
                if q<1.1: g.circ(x+math.sin(i)*18*q,y+q*q*240,13*(1-q/1.1)+1,(255,150,90),1-q/1.1)
        elif (i*7+int(t*4))%23==0: g.glow(x,y,40,SUN,.5)
        if on>0: g.circ(x,y,17,(90,70,30)); g.circ(x,y,12,mx((60,60,80),(255,230,140),on))
        else: g.circ(x,y,15,(30,34,54)); g.circ(x,y,15,(120,50,60),1,3)
    # linha do tempo
    g.grad(0,905,W,175,(8,12,30),(8,12,30)); g.rect(120,972,1680,12,(50,58,90),6)
    yp=0
    for k in range(10):
        q=ev[k][0] if k<3 else tt+(to-tt)*(k-3)/6.5; o=ez((t-q)/.25); x=140+k*182
        if o>0: yp=k
        station_dot(g,x,978,15,o,RED); g.text(str(2016+k),x,1034,42,mx((110,118,150),WHITE,o),'b')
    if t<ev[0][0]:
        pill(g,960,96,f'EACH LIGHT = ABOUT {round(27118/N,-1):.0f} STORES',52,INK,CREAM,cl(t/.3)*cl((ev[0][0]-t)/.2))
    for k,(q,qn,n,y) in enumerate(ev):
        e=ev[k+1][0] if k<2 else tt
        if q<=t<e: 
            g.rect(610,20,700,164,(8,12,30),30,.9); g.text(y,680,102,60,SUN,'bu','l') if 0 else 0
            g.text(y,730,102,58,SUN,'bu'); 
            if t>qn: big(g,'-'+n,1060,102,128,(255,96,84),(t-qn)/.25,maxw=420)
    if tt<=t<to: g.rect(510,20,900,164,(8,12,30),30,.9); big(g,'10 STRAIGHT YEARS',960,102,82,SUN,(t-tt)/.3,maxw=820)
    if t>=to:
        u=ez((t-to)/.35); g.rect(0,0,W,900,(6,8,24),0,.62*u); c=int(8345*eo((t-to)/1.0)); 
        with g.at(960,420,0,lp(.7,1,u)): g.text(f'-{c:,}',0,0,330,(255,96,84),'bu',sh=12,maxw=1500)
        g.text('AMERICAN SUBWAYS',960,650,78,WHITE,'b',a=u)
        if t>tg: big(g,'GONE',960,780,130,SUN,(t-tg)/.3)

JMC=ORG
def s_versus(g,t,d,A):
    t1=A('Jersey',0)-.15; tn=A('thirty-two')-.1; tf=A('less')-.2; ts=A('Subway',0)-.25; tb=A('But')-.15; tm=A('one',0)-.15; ta=A('average',1)-.2; tc=A('climbed')-.1; t49=A('four',1)-.1; to=A('One',1)-.15; t3=A('three')-.25
    if t<tb:
        g.grad(0,0,W,H,(255,226,176),(255,206,130)); m=ez((t-tf)/.5); g.grad(0,940,W,140,(120,82,56),(90,60,44)); g.rect(0,940,W,10,CREAM)
        # cada fachada = 400 lojas
        a=ob((t-t1+.6)/.5); xj=lp(960,430,m)
        def grid(x0,y0,cnt,cols,w,q0,step,col,nm,sd=0):
            for k in range(int(math.ceil(cnt))):
                v=(t-q0-k*step)/.4
                if v<=0: continue
                x=x0+(k%cols)*w*1.06; y=y0-(k//cols)*w*.9-(1-bnc(v))*600; fr=min(1,cnt-k)
                if fr<1: g.c.save(); g.c.clipRect(skia.Rect.MakeXYWH(x-w/2-2,y-w*1.0,w*fr+2,w*1.1),True)
                cshop(g,x,y,w,seed=k,col=col)
                if fr<1: g.c.restore()
        wj=lp(190,112,m); grid(xj-1.5*wj*1.06,934,round(3227/400),4,wj,.02,.17,JMC,'')
        if t>t1: pill(g,xj,120,"JERSEY MIKE'S",60,JMC,WHITE,cl((t-t1)/.2))
        if t>tn: big(g,'3,227',xj,250,130,INK,(t-tn)/.35,sh=0)
        if t<t1: g.text('THE RIVAL',960,120,90,INK,'bu',a=ez(t/.3))
        if m>0:
            wq=112; grid(1360-3.5*wq*1.06,934,round(18773/400),8,wq,tf+.42,.018,FOREST,'')
            if t>tf+.3: pill(g,1360,120,'SUBWAY',60,FOREST,WHITE,cl((t-tf-.3)/.2))
            if t>ts: big(g,'18,773',1360,250,130,INK,(t-ts)/.35,sh=0)
            if t>ts+.4: g.text('LESS THAN',xj,430,54,INK,'b',a=cl((t-ts-.4)/.2)); g.text('1/5',xj,530,120,RED,'bu',a=cl((t-ts-.4)/.2))
        g.text('one shop drawn = about 400 stores',960,1015,44,CREAM,'m')
    elif t<to:
        q=t-tb; b=bg(g,b_flat,(20,70,92),(10,34,58)); rays(g,960,900,WHITE,.03,t); g.rect(0,930,W,150,(40,48,66)); g.rect(0,930,W,10,CREAM)
        g.text('SALES PER STORE, PER YEAR',960,82,58,CREAM,'b',a=ez(q/.4))
        K=.47; uj=ez(q/max(1,A('four',0)+.35-tb)); us=eo((t-ta-.1)/.7); cb=ez((t-tc)/1.5); vs=420*us+70*cb
        for x,v,vm,col,nm,seen in((560,1370*uj,1370,JMC,"JERSEY MIKE'S",1),(1300,vs,490,FOREST,'SUBWAY',1)):
            if seen<=0: continue
            n=int(v*K/24); r=random.Random(int(x))
            with g.al(seen):
                for k in range(n):
                    y=930-24*(k+1); dx=r.uniform(-7,7); 
                    for j in(-1,1): g.rect(x+j*92-86+dx,y,172,23,(60,120,76),5); g.rect(x+j*92-86+dx,y,172,16,(150,204,150),5); g.rect(x+j*92-20+dx,y,40,19,CREAM,3)
                top=930-24*n; bob=math.sin(t*30)*3*(0<v<vm*.98); cshop(g,x,top+4+bob,220,seed=int(x)%4,col=col); g.text(nm,x,1005,56,WHITE,'b')
        if q>.3: 
            g.text(f'${1.37*uj:.2f}M',965,360,104,SUN,'bu')
        if t>ta+.1:
            y=930-vs*K-200; s=f'${vs:.0f}K' if t<t49 or cb<1 else '$490K'; 
            g.text(s,1690,790,110,SUN,'bu',maxw=330)
            if cb>0: g.arrow([(1690,710),(1690,670),(1690,630)],LIME,16,cb,40); g.hand('climbing back',1690,570,60,LIME,cb*1.5,'m')
        elif t<ta+.1: g.text('?',1300,640,170,SUN,'bu',a=.75+.25*math.sin(t*4))
        # moedas chovendo
        for k in range(9):
            for x,on in((560,0<uj<.97),(1300,us>0 and cb<.97)):
                p=(t*1.2+k/9)%1
                if on: coin(g,x+math.sin(k*5)*150,lp(130,900,p),24,'$',math.cos(t*8+k),GOLD,1-cl(p*4-3))
    else:
        q=t-to; bg(g,b_diag); fall=lambda q0: bnc((t-q0)/.5) if t>q0 else 0
        w1=fall(to+.1); ts3=[t3+k*.24 for k in range(3)]; n=sum(fall(z) for z in ts3)
        load=(1.37*w1-.49*n); ang=-load*6.5; ang+=math.sin(t*6)*1.2*math.exp(-max(0,t-ts3[2]-.3)*1.2)
        px,py=960,470; R_=520; g.poly([(px-34,py),(px+34,py),(px+70,960),(px-70,960)],FOREST); g.rect(px-240,950,480,40,DFOR,12); g.rect(0,990,W,90,(180,120,50))
        with g.at(px,py,ang): g.rect(-R_-20,-16,2*R_+40,32,INK,16)
        g.circ(px,py,40,SUN); g.circ(px,py,40,INK,1,8)
        for s in(-1,1):
            an=math.radians(ang); ex,ey=px+s*R_*math.cos(an),py+s*R_*math.sin(an); wd=230 if s<0 else 330; yy=ey+330
            for j in(-1,1): g.line(ex,ey,ex+j*wd,yy,INK,5)
            g.rect(ex-wd-20,yy,2*wd+40,26,STEEL,12); g.rect(ex-wd-20,yy+14,2*wd+40,12,DST,8)
            if s<0 and w1>0: cshop(g,ex,yy-(1-w1)*700,230,seed=2,col=JMC)
            if s>0:
                for k in range(3):
                    f=fall(ts3[k]); 
                    if f>0: cshop(g,ex+(k-1)*205,yy-(1-f)*700,196,seed=k)
        pill(g,440,110,"1 JERSEY MIKE'S",60,JMC,WHITE,cl((t-to-.2)/.2))
        if t>t3: pill(g,1480,110,'3 SUBWAYS',60,FOREST,WHITE,cl((t-t3)/.2))
        if t>A('nearly')-.1: big(g,'NEARLY',960,250,84,INK,(t-A('nearly')+.1)/.3,sh=0)
