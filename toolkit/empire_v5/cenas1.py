"""Cenas do longo (16:9) — capitulos 0 a 3. s_<nome>(g,t,d,A): t = tempo na cena, A(palavra,n) = quando ela e dita"""
from act import *
import act
W,H=1920,1080
# ---------- fundos ----------
def b_grad(g,c0,c1): g.grad(0,0,g.W,g.H,c0,c1)
def b_store(g,dim=0):
    """corredor de supermercado com prateleiras de latas"""
    g.grad(0,0,W,H,(255,236,206),(236,196,150)); r=random.Random(4)
    for k in range(9): g.rect(k*230-40,24,150,20,WHITE,8); g.glow(k*230+35,40,150,(255,255,230),.5)
    cols=[RED,TEAL,GREEN,(240,140,40),BLUE,(120,60,150)]
    for row in range(3):
        y=330+row*215; g.rect(0,y-196,W,196,(196,150,110)); 
        for k in range(30):
            c=cols[(k//5+row*2)%6]; can(g,40+k*66,y,150,c,label='',sh=False)
        g.rect(0,y,W,30,(246,240,230)); g.rect(0,y+22,W,8,(190,180,170))
        for k in range(6): g.rect(60+k*330,y+2,90,24,GOLD,3); g.rect(74+k*330,y+10,60,6,INK,3)
    g.grad(0,790,W,290,(224,206,186),(176,150,126))
    for k in range(-6,16): g.poly([(k*200+200,790),(k*200+208,790),(k*330-380,1080),(k*330-396,1080)],WHITE,.35)
    if dim: g.rect(0,0,W,H,(10,10,30),0,dim)
def b_line(g):
    """parede de reconhecimento com regua em centavos"""
    g.grad(0,0,W,H,(58,70,92),(30,36,54)); 
    for k in range(9): 
        y=850-k*92; g.rect(0,y,W,3,WHITE,0,.28); g.text(f'${k}',50,y-22,30,WHITE,'m','l',a=.55); g.text(f'${k}',W-50,y-22,30,WHITE,'m','r',a=.55)
        g.rect(0,y-46,W,1.5,WHITE,0,.14)
    g.grad(0,850,W,230,(80,84,100),(40,44,58)); g.rect(0,846,W,8,(20,24,36))
def b_brick(g):
    g.grad(0,0,W,H,(120,56,44),(84,36,32)); r=random.Random(2)
    for j in range(32):
        for i in range(-1,18): g.rect(i*116+(j%2)*58,j*35,110,29,mx((150,72,54),(112,48,40),r.random()),3)
    g.grad(0,920,W,160,(74,64,60),(40,34,34))
def b_sky(g,a=(130,206,232),b=(232,246,240)): 
    g.grad(0,0,W,H,a,b)
def cloud(g,x,y,s,a=.9):
    for dx,dy,r in ((-70,10,50),(-20,-16,66),(44,-4,56),(92,16,40)): g.circ(x+dx*s,y+dy*s,r*s,WHITE,a)
    g.rect(x-110*s,y+12*s,232*s,46*s,WHITE,22*s,a)
def b_paper(g,col=(250,240,218)):
    g.grad(0,0,W,H,col,mx(col,(200,160,110),.25)); r=random.Random(9)
    for _ in range(900): g.circ(r.uniform(0,W),r.uniform(0,H),r.uniform(.6,2),(120,90,60),.14)
def b_room(g,wall=(70,96,100),floor=(120,76,52),y=800):
    g.grad(0,0,W,y,mx(wall,WHITE,.12),wall); g.grad(0,y,W,H-y,floor,mx(floor,(0,0,0),.4)); g.rect(0,y-26,W,26,mx(wall,(0,0,0),.35))
def b_ware(g):
    g.grad(0,0,W,H,(96,108,126),(58,66,84))
    for k in range(7): g.poly([(k*320-60,0),(k*320-20,0),(k*320+130,250),(k*320+110,250)],(40,46,62)); 
    g.rect(0,240,W,22,(40,46,62))
    for j in range(2):
        for i in range(8):
            x=30+i*240; y=560+j*250; g.rect(x,y-150,200,150,[(178,128,82),RED,(200,150,100),TEAL][(i+j)%4]); g.rect(x+80,y-150,40,150,(220,190,140),0,.6)
        g.rect(0,560+j*250,W,18,GOLD)
    g.grad(0,828,W,252,(120,116,112),(70,68,72))

# ---------- C0 ----------
def s_hook(g,t,d,A):
    bg(g,b_store); z=1+.10*ez(t/d); tn=A('This')-.1
    with g.at(960,560,0,z):
        g.c.translate(-960,-560); g.glow(960,650,620,(255,250,220),.55)
        shake=math.sin(t*46)*10*math.exp(-abs(t-tn-.55)*7) if t>tn else 0
        pack(g,930+shake,900,640)
        u=ob((t-tn)/.5)
        if t<tn+.1:  # preco velho pendurado, no quadro 0
            tag(g,960+math.sin(t*2)*6,330,'$4.13',150,math.sin(t*2.3)*3,GOLD); pill(g,960,480,'NOVEMBER 2019',44,INK)
        else:
            f=cl((t-tn)/.9); g_y=330+900*f*f; 
            if f<1: tag(g,960-460*f,g_y,'$4.13',150,-70*f,GOLD)
            tag(g,960,330,'$6.85',190,math.sin(t*2.3)*3*u,RED,WHITE,max(u,.01)); 
            if u>.5: pill(g,960,500,'NOVEMBER 2026',44,INK,a=cl(u))
    if t>tn+.9:
        g.hand('same 12 cans',1400,985,96,INK,(t-tn-.9)/.6)
    if t<tn: g.hand('average 12-pack of soda, U.S.',60,1010,54,INK,(t-1.4)/.8)
def s_gap(g,t,d,A):
    g.grad(0,0,W,H,(30,34,66),(12,14,34)); rays(g,960,600,(255,190,50),.07,t); tq=A('who')-.2
    for i,(p,h,col,x) in enumerate((('$4.13',4.13,GOLD,560),('$6.85',6.85,RED,1360))):
        k=92; hh=h*k*eo((t-i*.25)/.7); g.rect(x-150,880-hh,300,hh,col,12); g.rect(x-150,880-hh,70,hh,WHITE,12,.16); g.text(p,x,880-hh-60,96,WHITE,'d',a=cl(t*3)); g.text(('2019','2026')[i],x,940,56,WHITE,'m')
    if t>.9:
        u=ez((t-.9)/.6); y0=880-6.85*92; y1=880-4.13*92; g.line(710,y1,lp(710,1210,u),y1,WHITE,5,.7)
        g.rect(1210,y0,300,(y1-y0)*u,WHITE,10,.9); 
        if u>.8: g.text('+$2.72',1360,(y0+y1)/2,66,RED,'d')
        with g.clip(g.path([(1210,y0),(1510,y0),(1510,y0+(y1-y0)*u),(1210,y0+(y1-y0)*u)])):
            pass
    if t>tq:
        u=ez((t-tq)/.35); g.rect(0,0,W,H,(10,10,24),0,.72*u); m=ob((t-tq)/.5)
        with g.at(960,470,0,m): g.text('$2.72',0,0,330,GOLD,'d',sh=14)
        g.text('WHO GOT IT?',960,740,130,WHITE,'d',a=ez((t-tq-.25)/.3))
        r=random.Random(3)
        for k in range(26):
            an=r.uniform(0,6.28); v=r.uniform(200,900); q=t-tq; x=960+math.cos(an)*v*q; y=470+math.sin(an)*v*q+500*q*q
            if q<1.8: coin(g,x,y,26,'¢',math.cos(q*9+k),GOLD)
SUS=[('INFLATION',430),('THE CAN',800),('THE TRUCKS',1180),('THE RECIPE',1560)]
def suspects(g,t,vis=(1,1,1,1),face='shifty',dim=(0,0,0,0),y=880):
    for i,(n,x) in enumerate(SUS):
        u=vis[i]
        if u<=0: continue
        yy=y+(1-ob(u))*500
        if i==0: balloon(g,x,yy-430,140,t,face=face)
        if i==1: can(g,x,yy,430,RED,face=face,t=t+1,label='')
        if i==2: 
            with g.at(x,yy): truck(g,0,0,360,t,TEAL,.3,''); eyes(g,-54,-96,23,face,t+2)
        if i==3: barrel(g,x,yy,370,t+3,'SECRET RECIPE','',face)
        g.rect(x-128,yy+26,256,62,INK,10); g.text(n,x,yy+57,34,WHITE,'b',maxw=236); g.circ(x-128,yy+26,30,GOLD); g.text(str(i+1),x-128,yy+26,36,INK)
def s_lineup(g,t,d,A):
    bg(g,b_line); ts=[A('Inflation'),A('aluminum'),A('company'),A('company',1)]
    g.text('THE SUSPECTS',960,86,90,WHITE,'d',a=ez(t*3))
    suspects(g,t,[cl((t-x+.1)/.45) for x in ts])
    fl=[t-x for x in ts]; 
    for q in fl:
        if .3<q<.5: g.rect(0,0,W,H,WHITE,0,.5*(1-(q-.3)/.2))
def s_wall(g,t,d,A):
    bg(g,b_brick); te=A('exact')-.3; 
    g.glow(960,400,900,(255,220,150),.35)
    x0=960; a=ez((t-te)/1.0) if t>te else 0
    # letreiro pintado na parede aparecendo sob o pincel
    if t<te:
        u=ez(t/.4); suspects_dark(g,t,u)
    else:
        w=1200*a
        with g.clip(g.path([(360,140),(360+w,140),(360+w,640),(360,640)])):
            g.rect(360,140,1200,500,(196,40,40),20,.92); g.rect(384,164,1152,452,CREAM,14,1,8); g.text('DRINK COLA',960,270,118,CREAM,'d'); g.text('5¢',960,470,300,GOLD,'d',sh=8)
        if a<1: person_painter(g,360+w,t)
        else:
            person(g,1640,930,420,TEAL,2,hat='cap',la=20,ra=80,t=t)
            q0=te+1.15
            if t>q0:
                n=int(lp(1886,1959,cl((t-q0)/max(1,A('years')-q0)))); pill(g,960,770,f'{n}',110,INK,GOLD)
                g.hand('still five cents',1120,800,84,GOLD,(t-A('seventy')-.6)/.5)
def suspects_dark(g,t,u):
    g.rect(0,0,W,H,(10,10,24),0,.55)
    for i,(n,x) in enumerate(SUS):
        g.glow(x,650,240,GOLD,.18+.12*math.sin(t*3+i))
        if i==0: balloon(g,x,470,130,t,label='?',col=(30,34,54))
        if i==1: can(g,x,900,400,(30,34,54),label='?')
        if i==2: truck(g,x,900,330,t,(30,34,54),.2,'?')
        if i==3: barrel(g,x,900,350,t,'?','?',col=(30,34,54))
    k=int(t*2.2)%4; x=SUS[k][1]; g.arrow([(x,150),(x,210),(x,290)],GOLD,16,1,46); g.text('ONE OF THEM...',960,90,80,WHITE,'d')
def person_painter(g,x,t):
    g.line(x+30,1000,x+150,120,(150,110,70),14); g.line(x+130,1000,x+230,120,(150,110,70),14)
    for k in range(9): g.line(x+42+k*12,930-k*92,x+142+k*10,930-k*92,(150,110,70),12)
    person(g,x+120,700,380,TEAL,2,hat='cap',la=95+math.sin(t*12)*25,ra=30,t=t); g.line(x-6,480+math.sin(t*12)*40,x+30,470+math.sin(t*12)*40,CREAM,16)
def contract(g,x,y,w,h,rot,title,n=9,hl=None,u=0,txt=None,seed=1):
    paper(g,x,y,w,h,rot)
    with g.at(x,y,rot):
        g.text(title,0,-h/2+w*.11,w*.075,INK,'s',maxw=w*.84); g.rect(-w*.4,-h/2+w*.18,w*.8,4,INK)
        lines(g,-w*.4,-h/2+w*.25,w*.8,n,(h-w*.42)/n,seed=seed,h=w*.018)
        if hl is not None:
            yy=-h/2+w*.25+hl*(h-w*.42)/n; g.rect(-w*.43,yy-w*.03,w*.86*ez(u),w*.08,(255,226,60),6,.9)
            if txt: g.text(txt,0,yy+w*.01,w*.062,INK,'m',maxw=w*.8,a=ez(u*2-1))
def s_line1(g,t,d,A):
    g.grad(0,0,W,H,(60,40,36),(24,16,20)); g.glow(960,480,900,(255,210,140),.4); z=1+1.1*ez((t-A('one')+.2)/1.6)
    with g.at(960,560,0,z):
        g.c.translate(-960,-560); contract(g,960,560,760,940,-2+t*.4,'BOTTLING AGREEMENT',11,5,(t-A('one')+.1)/.7,'who gets paid when the price goes up')
    u=(t-A('line'))/.5
    if u>0: g.hand('this line',210,250,170,RED,u); g.arrow([(560,300),(680,330),(720,440)],RED,14,(t-A('line')-.4)/.4)

# ---------- capitulos: volta a fila de suspeitos ----------
def chap(n,title,sub):
    def f(g,t,d,A):
        bg(g,b_line); x=SUS[n-1][1]; suspects(g,t); g.rect(0,0,W,H,(6,8,22),0,.80*ez(t/.4))
        z=ez((t-.1)/.6); X=lp(x,1360,z); s=lp(1,1.75,z)
        g.poly([(X-60,-20),(X+60,-20),(X+420,1000),(X-420,1000)],(255,240,190),.16); g.oval(X-420,900,840,120,(255,240,190),.22)
        with g.at(X,950,0,s):
            if n==1: balloon(g,0,-330,130,t,face='worry')
            if n==2: can(g,0,0,410,RED,face='worry',t=t,label='')
            if n==3: truck(g,0,0,400,t,TEAL,.3,''); eyes(g,-62,-110,26,'worry',t)
            if n==4: barrel(g,0,0,390,t,'SECRET RECIPE','','shifty')
        u=eo((t-.25)/.5); x0=lp(-900,130,u); g.text(f'SUSPECT {n}',x0,380,70,GOLD,'d','l'); g.text(title,x0,520,170,WHITE,'d','l',sh=10,maxw=860); g.hand(sub,x0+6,680,76,GOLD,(t-.8)/.6)
    return f
s_chap1=chap(1,'INFLATION','"everything went up"'); s_chap2=chap(2,'THE CAN','"blame aluminum"'); s_chap3=chap(3,'THE TRUCKS','"I just deliver"'); s_chap4=chap(4,'THE RECIPE','"no comment"')
def casefile(g,t,n,s,u,note,un):
    b=cached(b_paper,W,H,(214,178,124)); g.c.drawImage(b,0,0); g.rect(120,90,1680,920,(196,152,92),24); g.rect(150,60,520,80,(196,152,92),16); g.text(f'CASE FILE No. {n}',410,104,44,INK,'b')
    paper(g,560,560,680,760,-3)
    with g.at(560,560,-3):
        g.rect(-290,-330,580,520,(120,140,160),6); 
        for k in range(5): g.rect(-290,-310+k*100,580,3,WHITE,0,.4)
        with g.clip(g.path([(-290,-330),(290,-330),(290,190),(-290,190)])):
            if n==1: balloon(g,0,-90,165,t,face='worry')
            if n==2: can(g,0,190,460,RED,face='worry',t=t,label='')
            if n==3: truck(g,0,130,520,t,TEAL,0,''); eyes(g,-80,-10,34,'worry',t)
        g.text(SUS[n-1][0],0,280,80,INK,'d',maxw=560)
    paper(g,1330,520,760,560,2); 
    with g.at(1330,520,2): lines(g,-320,-200,640,7,62,seed=n)
    stamp(g,1330,500,s,100 if len(s)<11 else 84,u); g.hand(note,1010,900,88,INK,un)
def s_stamp1(g,t,d,A): casefile(g,t,1,'HALF THE JOB',(t-A('half'))/.25,'$1.27 of the $2.72',(t-A('half')-.6)/.6)
def s_stamp2(g,t,d,A): casefile(g,t,2,'ACCOMPLICE',(t-A('accomplice'))/.25,'not the mastermind',(t-A('not'))/.7)
def s_stamp3(g,t,d,A):
    if t<A('But')-.1: casefile(g,t,3,'TOOK A CUT',(t-A('some'))/.25,'13¢ of every dollar',(t-A('money')-.1)/.5)
    else:
        q=t-A('But')+.1; g.grad(0,0,W,H,(40,20,60),(12,8,26)); rays(g,960,560,(255,190,50),.10,t); u=ob(q/.6)
        g.glow(960,600,620,GOLD,.45); barrel(g,960,lp(1700,930,u),640,t,'???','',col=(24,20,40)); g.text('THE ONE THING IT CAN\'T LIVE WITHOUT',960,120,70,WHITE,'d',a=ez(q*2),maxw=1500)

# ---------- C1 inflacao ----------
def s_shelfavg(g,t,d,A):
    g.grad(0,0,W,H,(24,66,96),(12,34,60)); r=random.Random(11); n=60; cols=[RED,TEAL,GREEN,(240,140,40),(120,60,150),BLUE]
    for k in range(n):
        x=80+(k%12)*160; y=250+(k//12)*150; u=ob((t-.2-r.random()*2.2)/.4)
        if u>0: 
            with g.at(x,y,0,u): 
                g.rect(-50,-36,100,60,(250,240,220),5); g.poly([(-60,-36),(-46,-66),(46,-66),(60,-36)],RED); g.rect(-16,-14,32,38,TEAL)
    tm=A('averages'); tb=A('Every')-.1
    if t>tm:
        u=ez((t-tm)/1.6); g.rect(0,0,W,H,(10,24,46),0,.6*u)
        for k in range(n):
            x=80+(k%12)*160; y=250+(k//12)*150; q=ez((t-tm-r.random()*.6)/.9); 
            if 0<q<1: tag(g,lp(x,960,q),lp(y,540,q),f'${5.6+r.random()*2.6:.2f}',30,r.uniform(-20,20))
        v=ob((t-tm-1.0)/.5); 
        if v>0: tag(g,960,520,'$6.85',210,-2,RED,WHITE,v); g.text('U.S. AVERAGE · 12 CANS · NOV 2026',960,750,50,WHITE,'m',a=cl(v))
    if t>tb:
        for k in range(6):
            u=ob((t-tb-k*.12)/.4)
            if u>0: can(g,460+k*200,1050+(1-u)*300,220,cols[k],label=['COLA','LEMON','ROOT','ORANGE','GRAPE','DIET'][k])
    g.rect(0,0,W,130,(8,20,38),0,.8); g.text('U.S. BUREAU OF LABOR STATISTICS',960,66,54,WHITE,'b')
def s_balloon(g,t,d,A):
    bg(g,b_sky); 
    for k in range(5): cloud(g,(k*460+t*18)%2300-180,170+(k*97)%330,1+.2*(k%3))
    t31=A('thirty-one')-.8; t5=A('five')-.2; r=lp(150,330,eo((t-.6)/max(.6,t31)))
    x=620; y=430
    balloon(g,x,y,r,t); 
    # cesta com lata
    pct=31*eo((t-.8)/1.8)
    g.text(f'+{pct:.0f}%',x,y+r*.55,r*.42,WHITE,'d')
    pack(g,x+math.sin(t*2)*10,y+r*2.3+130,300)
    if t<A('So')-.2: g.hand('all prices, Nov 2019 → Nov 2026'.replace('→','to'),1010,300,68,INK,(t-1.6)/.8); 
    if t>A('simply')-1.0:
        q=t-A('simply')+1.0; g.rect(1130,170,640,760,CREAM,24,cl(q*2)); g.text('IF SODA JUST',1450,250,58,INK,'d'); g.text('KEPT PACE',1450,325,58,INK,'d')
        tag(g,1450,480,'$4.13',90,-2,GOLD); g.text('× 1.31',1450,610,70,DST,'d',a=ez((t-A('would'))/.3)); 
        if t>t5: tag(g,1450,780,'$5.40',140,2,(120,90,210),WHITE,ob((t-t5)/.4))
def s_race(g,t,d,A):
    bg(g,b_sky,(255,204,120),(255,238,200)); g.grad(0,820,W,260,(92,160,96),(50,110,70))
    ta=A('Soda')-.1; t66=A('sixty-six')-.4
    # pista vertical: balao x foguete-lata
    for k in range(8): y=850-k*76; g.rect(300,y,1320,3,INK,0,.16); g.text(f'+{k*10}%',250,y,40,INK,'m','r',a=.7)
    u1=eo((t-ta)/1.0); y1=850-31*7.6*u1; balloon(g,680,y1-210,130,t); g.text('+31%',900,y1,90,(120,90,210),'d','l') if u1>.3 else None; g.line(560,y1,860,y1,(120,90,210),10)
    u2=ez((t-t66+.6)/1.1); y2=850-(31*u1+35*u2)*7.6
    if t>ta: 
        fl=random.Random(int(t*30)).uniform(.7,1.2)
        g.poly([(1295,y2+10),(1365,y2+10),(1330,y2+10+150*fl*(1-.8*(t>t66+1)))],(255,150,30)); can(g,1330,y2+20,230,RED,sh=False); g.poly([(1268,y2-222),(1392,y2-222),(1330,y2-300)],GOLD)
        g.line(1210,y2,1450,y2,RED,10)
        if u2>.3: g.text(f'+{31*u1+35*u2:.0f}%',1470,y2,150,RED,'d','l',maxw=400)
    if t<ta: tag(g,960,480,'$6.85',240,math.sin(t*3)*2,RED,WHITE,ob(t/.4))
    if t>t66+.9: stamp(g,960,960,'SODA LEFT INFLATION BEHIND',74,(t-t66-.9)/.25,RED,-2)
def s_split(g,t,d,A):
    bg(g,b_paper); g.text('YOUR EXTRA $2.72',960,110,84,INK,'d'); ta=A('dollar')-.2; tb=A('That')-.1; u=ez((t-ta)/.8); v=ez((t-tb)/.8)
    x0,w=260,1400; f=1.27/2.72; gap=60*u
    # nota gigante cortada
    for (a,b,dx,col,p) in ((0,f,-gap/2,(150,196,150),u),(f,1,gap/2,(150,196,150),v)):
        xs=x0+w*a+dx; ww=w*(b-a)
        with g.clip(g.path([(xs,280),(xs+ww,280),(xs+ww,760),(xs,760)])):
            g.rect(x0+dx,290,w,460,col,16); g.rect(x0+dx+34,324,w-68,392,(70,120,80),10,1,12); g.circ(x0+w/2+dx,520,130,(190,220,186)); 
            if u<.3: g.text('$2.72',x0+w/2+dx,520,110,(50,96,60),'d')
        if a==0 and u>0: g.rect(xs,290,ww,460,(120,90,210),16,.82*u); g.text('$1.27',xs+ww/2,480,150,WHITE,'d',a=u); g.text('INFLATION',xs+ww/2,620,66,WHITE,'d',a=u)
        if a>0 and v>0: g.rect(xs,290,ww,460,RED,16,.88*v); g.text('$1.45',xs+ww/2,480,170,WHITE,'d',a=v); g.text('UNEXPLAINED',xs+ww/2,620,66,WHITE,'d',a=v)
    if 0<u<1: 
        sx=x0+w*f; yy=lp(240,800,u)
        with g.at(sx,yy,180): 
            o=16+14*math.sin(t*30); g.line(0,0,-o,130,DST,18); g.line(0,0,o,130,DST,18); g.circ(-o-14,160,30,RED,1,14); g.circ(o+14,160,30,RED,1,14)
    g.hand('$4.13 at inflation = $5.40',280,860,72,(90,64,170),(t-ta-1)/.7); 
    if v>.6: g.hand('$5.40 to $6.85',1080,860,72,RED,(t-tb-.8)/.6)
def s_year(g,t,d,A):
    bg(g,b_paper,(236,244,232)); n=int(52*ez(t/2.2)); 
    for k in range(52):
        x=140+(k%13)*128; y=300+(k//13)*170; u=ob((t-k*.04)/.3)
        if u>0: pack(g,x-6,y,92*u,RED if k%2 else (240,90,70),0,'')
    tq=A('hundred')-.3
    if t>tq:
        u=ob((t-tq)/.45); g.rect(0,0,W,H,(20,40,30),0,.84*cl(u)); 
        with g.at(960,500,-3,u): g.text('+$140',0,0,330,GOLD,'d',sh=12)
        g.text('A YEAR, ONE PACK A WEEK',960,760,72,WHITE,'d')
BLS=[.336,.326,.327,.334,.343,.352,.366,.349,.333,.347,.354,.363,.349,.351,.341,.336,.338,.345,.347,.344,.345,.361,.361,.373,.381,.373,.398,.385,.392,.397,.400,.394,.394,.411,.402,.407,.397,.387,.396,.399,.404,.419,.436,.431,.440,.449,.456,.478,.477,.473,.489,.506,.531,.514,.529,.526,.541,.544,.537,.559,.551,.537,.550,.551,.573,.554,.564,.551,.567,.613,.581,.573,.593,.563,.564,.577,.583,.576,.567,.551,.541,.582,.572,.583,.581,.558,.579,.565,.567,.569,.559,.549,.548,.611,.593,.603,.590,.574,.612,.606,.603,.591,.596,.571]
def s_chart(g,t,d,A):
    g.grad(0,0,W,H,(18,40,60),(8,18,34)); X=lambda k:200+k*1560/103; Y=lambda p:930-(p-3.5)*165
    for p in (4,5,6,7): g.rect(200,Y(p),1560,2,WHITE,0,.2); g.text(f'${p}',165,Y(p),46,WHITE,'m','r',a=.8)
    for y in range(2019,2027): g.text(str(y),X((y-2018)*12-3),985,38,WHITE,'m',a=.7)
    t1=A('early')-.2; t2=A('January')-.2; t3=A('stuck')-.4
    k=33+0*t; e=lp(0,33,ez(t/max(t1,.8))); e=e if t<t1+1.2 else lp(33,69,ez((t-t1-1.2)/max(.5,t2-t1-.9))); e=e if t<t3 else lp(69,103,ez((t-t3)/1.6)); n=int(e)
    pts=[(X(i),Y(BLS[i]*12)) for i in range(n+1)]; fr=e-n
    if n<103: pts.append((X(e),Y(12*lp(BLS[n],BLS[n+1],fr))))
    if len(pts)>1: g.poly([(X(0),930)]+pts+[(pts[-1][0],930)],RED,.35); g.curve(pts,RED,10)
    if t>t3: v=ez((t-t3)/.8); g.rect(X(69),Y(7.4),(X(103)-X(69))*v,Y(6.45)-Y(7.4),GOLD,10,.22); g.text('THE HIGH SHELF',X(77),Y(7.4)-112,50,GOLD,'d',a=v)
    x,y=pts[-1]; can(g,x,y+4+math.sin(t*8)*3,130,RED,sh=False)
    if t>t1: tag(g,X(33)+10,Y(4.93)+130,'$4.93',58,0,GOLD,sc=ob((t-t1)/.4),sub='JAN 2021')
    if t>t2+.5: tag(g,X(69)-250,Y(7.36)+20,'$7.36',84,0,RED,WHITE,ob((t-t2-.5)/.4),sub='JAN 2024')
    g.text('AVERAGE PRICE OF A 12-PACK OF SODA',200,70,52,WHITE,'d','l'); g.text('Source: BLS average price data (12 cans)',1760,1040,28,WHITE,'r','r',a=.6)
def s_brand(g,t,d,A):
    bg(g,b_store,.35); ta=A('Five')-.1; tb=A('Nine')-.1
    g.rect(0,60,W,130,INK,0,.85); g.text('NAME BRANDS, FULL PRICE',960,125,84,WHITE,'d')
    pack(g,560,880,480,RED); pack(g,1380,880,480,BLUE); 
    for k in range(4):
        u=ob((t-A('four')+.3-k*.13)/.35); x=420+k*360
        if u>0:
            with g.at(x,300,0,u): g.rect(-62,-40,124,84,CREAM,6); g.poly([(-76,-40),(-60,-76),(60,-76),(76,-40)],[RED,TEAL,GREEN,GOLD][k]); g.rect(-18,-4,36,48,TEAL)
    if t>ta: tag(g,560,505,'$5.18',120,-3,GOLD,sc=ob((t-ta)/.35)); g.text('2020',560,960,70,WHITE,'d',sh=5)
    if t>tb: tag(g,1380,505,'$9.79',150,3,RED,WHITE,ob((t-tb)/.35)); g.text('2025',1380,960,70,WHITE,'d',sh=5); g.arrow([(790,600),(930,520),(1060,540)],GOLD,16,(t-tb)/.4,50)
    g.text('FinanceBuzz, 4 large grocery chains',960,1040,32,WHITE,'m',a=.85)

# ---------- C2 lata ----------
def s_canpress(g,t,d,A):
    """fabrica: rolo de aluminio -> prensa -> latas; numero sobe"""
    bg(g,b_ware); ph=(t*1.25)%1; press=abs(math.sin(ph*math.pi))**6
    g.rect(0,800,W,50,(40,46,62)); 
    for k in range(-1,24): x=(k*90+t*112)%2100-90; g.circ(x,826,18,DST)
    r=190; 
    with g.at(250,540,t*70): g.circ(0,0,r,STEEL); [g.circ(0,0,r-20*k,DST,1,3) for k in range(1,9)]; g.circ(0,0,30,INK)
    g.poly([(250,350),(250+6,344),(760,770),(740,790)],STEEL)
    g.rect(720,220,280,220,TEAL,14); g.text('PRESS',860,300,56,WHITE,'d'); y=440+260*press; g.rect(820,430,80,y-420,DST); g.rect(750,y,220,60,INK,10)
    for k in range(7): x=900+((k*190+t*112)%1330)-60; can(g,x,802,190,(214,220,228) if x<1250 else RED,label='' if x<1250 else 'COLA',sh=False)
    g.rect(1180,520,170,290,(60,70,90),12); g.text('PAINT',1265,600,42,GOLD,'d')
    for k,(px,c) in enumerate(((420,BLUE),(1050,GREEN),(1640,(230,140,50)))): person(g,px,1050,300,c,k,hat='cap',la=20,ra=70+40*math.sin(t*4+k),t=t+k)
    ta=A('Aluminum'); tt=A('tariffs')-.2; tp=A('forty-three')-.5
    if t>tt: 
        with g.at(470,170,-6,ob((t-tt)/.4)): g.rect(-220,-60,440,120,GOLD,14); g.text('+ TARIFF',0,0,68,INK,'d')
    if t>tp:
        u=ez((t-tp)/1.2); g.rect(1080,110,780,400,(8,14,30),24,.92); g.text(f'+{43*u:.0f}%',1470,240,210,RED,'d'); g.text('ALUMINUM CAN PRICES SINCE JAN 2020',1470,390,38,WHITE,'m')
        g.text('BLS producer price index, Aug 2026',1470,470,28,WHITE,'r',a=.8)
def s_dissect(g,t,d,A):
    g.grad(0,0,W,H,(230,240,244),(170,190,204)); u=ez((t-.5)/1.2); sh=60*u
    for k in range(-2,20): g.rect(k*110,0,2,H,TEAL,0,.10); g.rect(0,k*64,W,2,TEAL,0,.10)
    x=960; g.oval(x-260,930,520,60,(0,0,0),.2)
    # vista explodida: tampa / liquido / corpo
    liq=skia.Path(); 
    g.grad(x-190,430+sh,380,470-sh,(110,50,28),(60,24,18),30); 
    for k in range(18): q=(t*.5+k*.13)%1; g.circ(x-150+(k*67)%300,880-q*(430-sh),5+k%4*2,(230,170,120),.7)
    g.rect(x-200-230*u,340,190,560,RED,20); g.rect(x+10+230*u,340,190,560,DRED,20); g.text('CO',x-105-230*u,560,90,CREAM,'d'); g.text('LA',x+105+230*u,560,90,CREAM,'d')
    g.oval(x-170,300-150*u,340,70,STEEL); g.oval(x-140,310-150*u,280,46,DST); g.oval(x-40,318-150*u,80,22,WHITE)
    if u>.7:
        a=ez((u-.7)*4); g.hand('the can',330,300,86,RED,a); g.arrow([(450,345),(470,400),(520,440)],INK,9,a); g.hand('the drink',1380,250,86,TEAL,a); g.arrow([(1420,300),(1250,420),(1090,560)],TEAL,9,a)
    v=ob((t-A('money'))/.4)
    if v>0: tag(g,960,965,'?? ¢',92,-3,GOLD,sc=v)
def s_books(g,t,d,A):
    bg(g,b_room,(66,48,44),(110,70,46),760); g.glow(960,300,900,(255,200,120),.4); g.rect(160,760,1600,60,(150,96,58),10); g.rect(200,820,60,260,(110,66,40)); g.rect(1660,820,60,260,(110,66,40))
    u=ez((t-.4)/.9); bx=960; 
    for k in (-1,1):
        with g.at(bx,740): 
            w=560*(1 if k<0 else abs(lp(-1,1,u))); s=k if k<0 else (1 if u>.5 else -1)
            col=(252,246,230) if (k<0 or u>.5) else DRED
            g.poly([(0,0),(s*w,-30),(s*w,-470),(0,-440)],col); 
            if col!=DRED: [g.rect(min(s*40,s*w*.9),-400+j*42,max(1,w*.82),9,(170,160,146),4) for j in range(9)]
            elif u<.5: g.text('ANNUAL REPORT',s*w/2,-240,46*abs(w/560)+.1,GOLD,'d',maxw=w*.8+1)
    g.line(960,740,960,300,(120,90,70),8)
    m=ez((t-1.1)/1.2); mxx=lp(400,1200,m)+math.sin(t*2)*24; my=520+math.cos(t*2.6)*18; g.line(mxx+110,my+110,mxx+230,my+240,INK,34); g.circ(mxx,my,140,(200,230,240),.35); g.circ(mxx,my,140,INK,1,20)
    tn=A('not')-.2
    if t>tn:
        with g.at(960,170,-2,ob((t-tn)/.4)): g.rect(-560,-80,1120,160,INK,20); g.text('NOT COCA-COLA',0,0,98,WHITE,'d')
def s_map(g,t,d,A):
    """estrada com 14 placas; nome da empresa; clientes"""
    bg(g,b_sky,(250,190,130),(255,232,196)); tf=A('Fourteen')-.2; ts=A('sixty')-.2; tw=A('Two')-.1
    for k in range(6): x=(k*420-t*60)%2520-300; g.poly([(x,800),(x+240,470),(x+520,800)],mx((190,120,110),(230,160,130),k%2*.6))
    g.grad(0,790,W,290,(120,150,96),(70,100,66)); g.rect(0,850,W,130,(66,66,78)); 
    for k in range(14): g.rect((k*170-t*430)%2380-170,909,90,12,GOLD,4)
    n=14
    for k in range(n):
        x=(k*230-t*150)%3220-200; u=ob((t-tf-k*.05)/.3)
        if u>0: g.rect(x-7,640,14,200,(120,90,70)); 
        if u>0:
            with g.at(x,620,0,u): g.poly([(-70,-44),(60,-52),(74,40),(-60,52)],GREEN); g.text(f'STATE {k+1}',0,0,30,WHITE,'b')
    truck(g,960,960,620,t,TEAL,1,'BOTTLER')
    if t<tw:
        g.rect(300,60,1320,190,INK,24,.92); g.text('COCA-COLA CONSOLIDATED',960,130,82,WHITE,'d',maxw=1240); g.text('largest U.S. Coke bottler · separate company',960,205,42,GOLD,'m')
        if t>tf: pill(g,640,340,'14 STATES',64,GREEN); 
        if t>ts: pill(g,1240,340,'60 MILLION PEOPLE',64,RED)
    else:
        u=ob((t-tw)/.4); g.rect(360,50,1200,400,CREAM,28,cl(u)); g.text('36%',960,190,230*cl(u,.01,1),RED,'d'); g.text('of its bottles and cans go to',960,330,46,INK,'m'); g.text('WALMART + KROGER',960,400,68,INK,'d')
def s_doc(g,t,d,A):
    bg(g,b_room,(50,58,70),(70,50,40),900); g.glow(960,500,900,(255,220,160),.35); paper(g,960,lp(1500,570,eo(t/.6)),1240,900,-1.2); y=lp(1500,570,eo(t/.6))
    with g.at(960,y,-1.2):
        g.text('FORM 10-K · FISCAL 2025',0,-370,40,DST,'m'); g.text('COCA-COLA CONSOLIDATED, INC.',0,-300,54,INK,'s'); g.rect(-540,-260,1080,4,INK)
        L=[('Input costs… including aluminum cans, plastic','Input'),('bottles… and excluding concentrate, represent','bottles'),('approximately 20% of total cost of sales.','approximately')]
        for k,(s,w) in enumerate(L):
            u=(t-A(w)+.1)/1.6; 
            if k==2 and u>.3: g.rect(-530,-150+k*100-42,ez((u-.3)*1.6)*990,84,(255,226,60),6,.85)
            nn=int(len(s)*cl(u*1.3)); g.text(s[:nn],-520,-150+k*100,40,INK,'mono','l')
        lines(g,-520,270,1040,4,38,seed=3)
    u=(t-A('twenty'))/.3
    if u>0:
        with g.at(828,626,-4): q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(-80,-50,160,100),-200,359*cl(u)); g.c.drawPath(q,g.p(RED,1,9))
def s_dollar12(g,t,d,A):
    """maquina de fatiar o dolar: 12 centavos caem na lata"""
    g.grad(0,0,W,H,(255,226,170),(246,180,110)); rays(g,960,430,WHITE,.18,t); tw=A('twelve')-.3; tj=A('Even')-.1; tn=A('nickel')-.3
    x0,w=260,1400; u=ez((t-tw)/.6); g.rect(x0-20,180,w+40,360,(90,60,40),24); 
    ww=w/100
    for k in range(100):
        dn=0; 
        if k<12: dn=ez((t-tw-k*.05)/.5)*320
        col=(150,196,150) if k>=12 else (240,120,60); g.rect(x0+k*ww+1,200+dn,ww-2,320 if not dn else lp(320,150,cl(dn/320)),col,3)
    if t<tw: g.text('ONE DOLLAR',960,360,150,(50,96,60),'d')
    else: g.text('88¢: everything else',x0+w*.56,360,90,(50,96,60),'d')
    can(g,x0+90,1010,300,RED,label='CANS'); can(g,x0+250,1010,240,TEAL,label='SWEET')
    if t>tw+.4: 
        with g.at(860,790,-3,ob((t-tw-.4)/.4)): g.text('12¢',0,0,250,RED,'d',sh=8)
        g.hand('cans, bottles, sweetener, etc.',640,985,54,INK,(t-tw-.8)/.6)
    if t>tj:
        q=t-tj; v=ob((t-tn)/.4); g.rect(1190,600,560,400,CREAM,24,ez(q*2)); g.text('12¢ × 43%',1470,680,72,INK,'d',a=ez(q*2)); 
        if v>0: coin(g,1470,850,110,'5¢',math.cos(max(0,1.2-(t-tn))*6),STEEL)
    g.text('our math from the FY2025 10-K',1860,1045,30,INK,'r','r',a=.7)
def s_scale(g,t,d,A):
    bg(g,b_room,(40,84,92),(96,70,56),860); t1=A('can')+.1; th=A('hundred'); t2=A('two')-.3; te=A('eighty',0,99)-.3
    a=0; a-=13*ez((t-t1)/max(.6,A('million')-t1)) if t>t1 else 0; a+=30*ez((t-t2)/.8) if t>t2 else 0; a=cl(a,-14,17)
    g.poly([(860,940),(1060,940),(990,420),(930,420)],GOLD); g.rect(780,930,360,40,mx(GOLD,(0,0,0),.3),10)
    L=620; ra=math.radians(a); lx,ly=960-L*math.cos(ra),420-L*math.sin(ra); rx,ry=960+L*math.cos(ra),420+L*math.sin(ra); g.line(lx,ly,rx,ry,mx(GOLD,(0,0,0),.25),26); g.circ(960,420,36,RED)
    for (x,y,lab,u,col,s) in ((lx,ly,'EXTRA COSTS',ob((t-t1)/.4),DST,f'${135*cl((t-t1)/max(.6,A("million")-t1-.1)):.0f}M'),(rx,ry,'HIGHER PRICES',ob((t-t2)/.4),GREEN,'$215M')):
        g.line(x,y,x-150,y+210,INK,5); g.line(x,y,x+150,y+210,INK,5); g.poly([(x-190,y+210),(x+190,y+210),(x+120,y+262),(x-120,y+262)],mx(GOLD,(0,0,0),.15))
        if u>0:
            with g.at(x,y+208,0,cl(u,.01,1.2)):
                if lab=='EXTRA COSTS': [can(g,-90+k*60,0,120,STEEL,label='',sh=False) for k in range(4)]
                else: [g.rect(-130+6*(k%2),-26*(k+1),260,23,(120,180,124),4) for k in range(7)]
            g.text(s,x,y+330,100,WHITE,'d',sh=6); g.text(lab,x,y+405,40,WHITE,'b')
    g.text('ONE BOTTLER, 2025',960,90,70,WHITE,'d')
    if t>te: stamp(g,960,720,'+$80M',120,(t-te)/.25,GREEN,-4)

# ---------- C3 caminhoes ----------
def s_truckrun(g,t,d,A):
    bg(g,b_ware); tq=A('seventeen')-.3; td=A("let's")-.2; r=random.Random(5)
    truck(g,lp(-500,560,eo(t/1.4)),1010,820,t,TEAL,1-ez((t-1)/.6),'BOTTLER')
    cols=[BLUE,GREEN,RED,(230,140,50),TEAL]
    for k in range(9):
        u=ez((t-tq-k*.06)/.4); 
        if u>0: person(g,1010+k*98,1000+(k%2)*46+(1-u)*300,330,cols[k%5],k%4,hat='cap' if k%2 else None,la=15,ra=20+130*(k%3==0)*abs(math.sin(t*3+k)),t=t+k)
    if t>tq: g.text('17,000 WORKERS',1370,540,80,WHITE,'d',sh=6,a=ez((t-tq)/.3))
    if t>td: q=t-td; bill(g,lp(2100,1000,eo(q/.7)),250+math.sin(q*4)*20,560,math.sin(q*3)*8)
def s_dollarflow(g,t,d,A):
    """dolar entra por cima, tubos levam 60 / 27 / 13"""
    g.grad(0,0,W,H,(34,60,74),(14,28,40)); T=[A('Sixty')-.2,A('Twenty-seven')-.2,A('thirteen')-.3]; X=[430,1010,1530]; col=[(240,140,60),(80,160,230),(255,200,60)]; V=[60,27,13]; N=['MAKE + BUY','SELL + DELIVER','PROFIT']
    bill(g,960,lp(-200,120,ob(t/.5)),420); g.poly([(720,220),(1200,220),(1040,330),(880,330)],DST); g.rect(880,330,160,40,DST)
    for k in range(3):
        g.curve([(960,370),(960,470),(X[k],430),(X[k],560)],mx(DST,(0,0,0),.35),64); g.curve([(960,370),(960,470),(X[k],430),(X[k],560)],mx(DST,(0,0,0),.1),44)
        g.rect(X[k]-190,560,380,440,WHITE,30,.10); 
        u=ez((t-T[k])/1.1); h=380*u*(V[k]/60)**.62; g.rect(X[k]-176,986-h,352,h,col[k],20)
        if t>T[k]: g.text(f'{V[k]*u:.0f}¢',X[k],986-h/2 if h>150 else 986-h-70,112,INK if h>150 else GOLD,'d')
        if 0<t-T[k]<1.2:
            for j in range(7):
                q=((t-T[k])*1.3-j*.12); 
                if 0<q<1: b=q; x=(1-b)**3*960+3*(1-b)**2*b*960+3*(1-b)*b*b*X[k]+b**3*X[k]; y=(1-b)**3*370+3*(1-b)**2*b*470+3*(1-b)*b*b*430+b**3*560; coin(g,x,y,24,'¢',math.cos(t*10+j),GOLD)
        g.rect(X[k]-190,560,380,440,WHITE,30,.7,6); g.text(N[k],X[k],1038,44,WHITE,'d')
    if t>A('before')-.1: g.hand('before interest + taxes',1530,612,46,WHITE,(t-A('before')+.1)/.6,'m')
def s_then4(g,t,d,A):
    bg(g,b_paper,(238,232,216)); ta=A('2019')-.2; tl=A('less')-.2; tb=A('three')-.4; tf=A('fair')-.4
    k=0 if t>tf else 0
    for i,(v,y,x,tt) in enumerate(((3.75,'2019',560,tl),(13.2,'2025',1360,.2))):
        u=ob((t-tt)/.5); 
        n=int(math.ceil(v))
        if u>0:
            for j in range(n):
                q=ob((t-tt-j*.05)/.3); 
                if q>0: g.oval(x-150,860-j*36-(1-q)*200,300,74,mx(GOLD,(0,0,0),.35)); g.oval(x-150,850-j*36-(1-q)*200,300,74,GOLD); g.oval(x-110,860-j*36-(1-q)*200,220,54,mx(GOLD,(0,0,0),.15),1,5)
            g.text('<4¢' if i==0 else '13¢',x,850-n*36-66,140,RED if i else INK,'d')
        g.text(y,x,985,80,INK,'d')
    if t<tl: g.text('?',560,700+math.sin(t*3)*16,260,DST,'d')
    g.text("BOTTLER'S PROFIT PER $1 OF SALES",960,70,62,INK,'d')
    truck(g,960+math.sin(t)*6,930,300,t,TEAL,.4,'BOTTLER')
    if t>tb and t<tf: stamp(g,960,560,'3.5×',130,(t-tb)/.25)
    if t>tf: 
        u=ez((t-tf)/.4); g.rect(640,230,500,250,CREAM,24,u); g.rect(640,230,500,250,INK,24,u,6); g.text('SALES ALSO GREW',890,295,42,INK,'d',a=u,maxw=440); g.text('+50%',890,395,110,GREEN,'d',a=ez((t-A('fifty')+.2)/.3))
