"""Capitulo final (c6) e tela final"""
from sub import *
from cen0 import b_plat,flap,knife,moneyrain,b_map
W,H=1920,1080
def b_office(g):
    g.grad(0,0,W,H,(44,58,86),(26,34,56)); 
    for k in range(5):
        x=90+k*370; g.grad(x,90,280,480,(255,206,150),(240,140,110)); r=random.Random(k)
        for i in range(5): hh=r.uniform(80,300); g.rect(x+i*56,570-hh,50,hh,(70,60,96))
        g.rect(x,90,280,480,(20,26,44),0,1,14); g.rect(x+134,90,12,480,(20,26,44))
    g.grad(0,820,W,260,(92,58,44),(48,30,26)); g.rect(0,812,W,14,(130,86,62))
def b_day(g):
    g.grad(0,0,W,H,(150,214,232),(246,240,214)); r=random.Random(4)
    for k in range(24): hh=r.uniform(120,360); g.rect(k*84-10,760-hh,78,hh+20,(176,206,214))
    g.grad(0,770,W,310,(206,196,176),(160,150,136)); g.rect(0,770,W,10,(236,228,208))
def b_under(g):
    g.grad(0,0,W,330,(150,214,232),(230,238,220)); g.rect(0,330,W,20,(70,90,70)); g.grad(0,350,W,730,(56,44,52),(28,22,32)); r=random.Random(6)
    for _ in range(160): g.oval(r.uniform(0,W),r.uniform(370,H),r.uniform(6,26),r.uniform(5,14),(90,72,76),.35)
def s_roark(g,t,d,A):
    bg(g,b_office); tr=A('Roark')-.2; tn=A('nine')-.3
    g.text('2024',250,680,0.1,WHITE)
    cx=960; 
    with g.at(cx,930,0,1): hq(g,0,0,560,t,'worry' if t<tn else 'happy',label='SUBS HQ')
    x=lp(2150,1430,eo((t-.4)/1.1)); person(g,x,985,600,(38,44,64),0,(70,60,60),t=t,tie=(150,40,50),la=20,ra=20,walk=1 if t<1.4 else 0,flip=-1)
    if t>tr: g.rect(1220,990,440,74,INK,12); g.text('ROARK CAPITAL',1440,1027,52,SUN,'b',maxw=410)
    flap(g,330,250,'2024',130)
    tb=A('buying')-.1
    if t>tb: stamp(g,1070,740,'SOLD',130,(t-tb)/.22,RED,-10)
    if t>tn:
        q=(t-tn)/.5; X=lp(1300,560,eo(q)); 
        with g.at(430,760,-5,cl(ob(q),.01,1.1)):
            g.rect(-400+12,-150+16,800,300,(0,0,0),10,.35); g.rect(-400,-150,800,300,(222,240,222),10); g.rect(-380,-130,760,260,GREEN,6,1,5); g.text('PAY TO: THE OWNERS OF SUBWAY',-350,-92,32,INK,'m','l',maxw=700); g.text('$9.6 BILLION',0,10,104,FOREST,'bu',maxw=720); g.curve([(120,98),(180,70),(210,118),(260,80),(330,96)],BLUE,5,1,(t-tn-.7)/.8)
def pipe(g,pts,w,col=(150,160,176)): g.curve(pts,mx(col,(0,0,0),.4),w+12); g.curve(pts,col,w); g.curve(pts,WHITE,w*.18,.35)
def onpath(pts,u):
    L=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; s=u*sum(L)
    for (a,b),l in zip(zip(pts,pts[1:]),L):
        if s<=l: return lp(a[0],b[0],s/l),lp(a[1],b[1],s/l)
        s-=l
    return pts[-1]
def s_machine(g,t,d,A):
    t2=A('royalties')-.2; t3=A('company')-.1; t9=A('nine')-.3; th=A('How')-.15; to=A('Owners')-.1; tc=A('Headquarters')-.1; tr=A('rebates')-.4; t136=A('hundred',2,A('hundred',1,0)); t136=A('thirty-six')-.5; tt=A('triple')-.1
    if t<t3:   # lojas encolhem, royalties encolhem
        bg(g,b_day); q=ez((t-.7)/1.6); n=9
        for i in range(n):
            on=1-ez((t-.5-i*.16)/.25) if i%2 else 1; s=1 if i%2==0 else 1-.45*ez((t-.6-i*.16)/.5); shop(g,120+i*210,930,185*s,on,seed=i,closed=on<.1)
        big(g,'STORES',480,190,90,FOREST,(t-.2)/.35,sh=0); a=ez((t-.9)/.5); g.arrow([(480,260),(480,330),(480,430)],RED,22,a,56)
        big(g,'ROYALTIES',1420,190,90,FOREST,(t-t2)/.35,sh=0); a=ez((t-t2-.3)/.5); g.arrow([(1420,260),(1420,330),(1420,430)],RED,22,a,56) if t>t2 else None
        return
    if t<th:
        q=t-t3; bg(g,b_map); g.glow(960,600,900,SUN,.18); u=ez(q/1.5); w=1500; x=210
        hq(g,960,520,400,t,'happy'); moneyrain(g,t,12,300,1620,-100,560,7,420)
        g.rect(x-12,600,w+24,184,INK,20); g.rect(x,612,w,160,(70,84,120),12)
        g.grad(x,612,w*(689/925)*u,160,LIME,(120,190,60),12); 
        if u>.5: g.text('$689M PROFIT',x+w*.372,692,92,INK,'bu',a=ez(u*3-1.5),maxw=1000)
        if t>t9:
            v=ez((t-t9)/.4); g.arrow([(x+4,860),(x+w*.5,860),(x+w*v,860)],WHITE,10,1,30); big(g,'$925M REVENUE',960,950,96,WHITE,(t-t9-.2)/.35)
            if t>1e9: pass
        return
    # corte da maquina: donos embaixo, matriz em cima
    bg(g,b_under); hq(g,960,336,262,t,'happy'); q=t-th
    if t<to: big(g,'HOW?',420,170,170,FOREST,q/.3,sh=0)
    xs=[250,620,1300,1670]
    for i,x in enumerate(xs):
        shop(g,x,930,270,1,seed=i,t=t); ap=ob((t-to-i*.15)/.4)
        if ap>0: apron(g,x+165,990,230*cl(ap,.01,1.05),skin=i%4,t=t+i,ra=20)
    g.rect(0,930,W,8,(120,96,90))
    if t>to:
        for i,(w1,tm) in enumerate((('RENT',A('rent')),('CREW',A('crew')))):
            if t>tm-.15 and t<t136:
                for x in xs:
                    v=ob((t-tm+.15)/.35)
                    with g.at(x-60+i*135,625,(-4,4)[i],cl(v,.01,1.1)): g.rect(-62,-34,124,68,CREAM,8); g.rect(-62,-34,124,68,RED,8,1,5); g.text(w1,0,0,36,RED,'bu',maxw=104)
        if t<tc-.1: big(g,'OWNERS RUN THE STORES',960,440,72,WHITE,(t-to)/.35)
    if t>tc:
        for i,x in enumerate(xs):
            pts=[(x,560),(x,500),(960+(-60 if x<960 else 60),500),(960+(-60 if x<960 else 60),345)]; g.c.save(); pipe(g,pts,30); g.c.restore()
            for k in range(3):
                u=((t-tc)*.55+k/3+i*.07)%1; px,py=onpath(pts,u); coin(g,px,py,24,'8¢',1,GOLD)
        if t<tr: big(g,'8% OF SALES',960,1022,72,SUN,(t-tc-.2)/.35)
    if t>tr:
        v=eo((t-tr)/.9); 
        for i,(lab,c) in enumerate((('BREAD',BURN),('DRINKS',BLUE))):
            sx=-1 if i==0 else 1; X=960+sx*lp(1500,560,eo((t-tr-i*.2)/.9))
            with g.at(X,322): g.c.scale(-sx,1); truck(g,0,0,330,t,c,.6 if v<1 else .05,'')
            g.text(lab,X-sx*-0+(sx*48),232,44,WHITE,'bu',maxw=190)
        if t>tr+.8:
            for k in range(5):
                u=((t-tr)*.8+k/5)%1
                for sx in(-1,1): coin(g,960+sx*lp(400,90,u),200-130*math.sin(u*math.pi),26,'$',math.cos(t*6+k),LIME)
        if t<t136: big(g,'SUPPLIER REBATES',960,1022,66,LIME,(t-tr-.2)/.35)
        else:
            g.rect(330,390,1260,520,(14,16,30),26,1); g.text('SUPPLIER REBATES',960,440,54,WHITE,'bu')
            a=eo((t-t136)/.8); hh=300*a; g.rect(1130,820-hh,240,hh,LIME,10); g.text(f'${136.5*a:.0f}M',1250,820-hh/2,64,INK,'bu',maxw=225) if a>.5 else None
            g.rect(550,820-98,240,98,(120,150,180),10); g.text('$45M',670,771,60,INK,'bu'); g.text('2021',670,848,40,WHITE,'b'); g.text('2025',1250,848,40,WHITE,'b')
            if t>tt: big(g,'x3',960,640,170,SUN,(t-tt)/.35)
def s_fair(g,t,d,A):
    bg(g,b_day); t2=.9; tf=A('fifteen')-.4; tr=A('Revenue')-.1; tc=A('Costs')-.1; t7=A('seven')-.3; tb=A('fair')-.3; tp=A('fewer')-.4; td=A('five')-.5
    if t<tb:
        hq(g,300,960,620,t,'happy'); X0=560; g.rect(X0,110,1280,900,CREAM,26); g.rect(X0,110,1280,900,FOREST,26,1,8)
        g.text('INSIDE HEADQUARTERS',X0+640,185,62,INK,'bu'); y0=850; k=520/972
        g.text('revenue',X0+640,y0-420,46,(110,126,150),'m',a=ez((t-.5)/.4)*(1-ez((t-tr+.2)/.2)))
        B=[('2025',925,689,.0,X0+930),('2023',972,15,t2,X0+370)]
        for yr,rev,pr,tt,x in B:
            a=eo((t-tt)/.7)
            if a<=0: continue
            pa=1 if yr=='2025' else ez((t-tf)/.4)
            H_=rev*k*a; g.rect(x-150,y0-H_,300,H_,(150,166,190),8); h2=max(12,pr*k)*a; g.rect(x-150,y0-h2,300,h2,GREEN if yr=='2025' else BURN,8); g.text(yr,x,y0+62,60,INK,'bu',a=cl(a))
            if a>.6 and pa>.3: g.text(f'${pr}M',x,y0-h2/2 if yr=='2025' else y0-h2-44,66,WHITE if yr=='2025' else BURN,'bu'); 
            if a>.6 and yr=='2025' : g.text('profit',x,y0-h2/2+58,40,WHITE,'m')
        if t>tr and t<tc: 
            a=ez((t-tr)/.4); g.curve([(X0+200,y0-972*k),(X0+1100,y0-925*k)],BLUE,12,1,a); g.text('REVENUE: NOT UP',X0+640,y0-972*k-52,52,BLUE,'bu',a=a)
        if t>tc:
            a=ez((t-tc)/.6); 
            for x,c0,rev,s_ in ((X0+370,957,972,'$957M'),(X0+930,236,925,'$236M')):
                g.rect(x-150,y0-rev*k,300,c0*k*a,(226,70,66),8); 
                if a>.7: g.text(s_,x,y0-rev*k+c0*k/2,64,WHITE,'bu')
            g.text('COSTS',X0+640,y0-972*k-62,58,RED,'bu',a=a); g.text('our math: revenue minus profit',X0+640,y0+118,40,(110,100,96),'m',a=a)
            if t>t7: 
                g.arrow([(X0+540,420),(X0+650,520),(X0+760,470)],RED,14,ez((t-t7)/.4),34); big(g,'-$700M',X0+650,600,84,RED,(t-t7-.2)/.35,sh=0,maxw=225)
        return
    q=t-tb; hx=620; hq(g,hx,930,510,t,'worry' if t<tp else 'happy'); g.text('TO BE FAIR...',960,170,80,FOREST,'bu',a=ez(q/.3)*(1-ez((t-tp)/.2)))
    if t>td:
        dr=bnc((t-td)/.8); y=lp(-300,740,dr); g.curve([(hx+110,870),(1000,900+20*math.sin(t*3)),(1200,y+120)],(70,74,90),18); g.circ(1370,y,215,(40,44,60)); g.circ(1300,y-80,60,WHITE,.12); g.text('DEBT',1370,y-60,76,WHITE,'bu'); g.text('$5B+',1370,y+50,110,(255,110,96),'bu')
    if t>tp:
        with g.at(960,180,0,cl(ob((t-tp)/.4),.01,1.1)): g.rect(-560,-90,1120,180,INK,20); g.rect(-560,-90,1120,180,SUN,20,1,8); g.text('FEWER, BETTER STORES',0,-18,72,WHITE,'bu',maxw=1040); g.text("the company's plan",0,52,44,SUN,'m')
def s_ruler(g,t,d,A):
    bg(g,b_plat); g.rect(0,0,W,H,(8,30,34),0,.35); t7=A('seven')-.4; tg=A('October')-.3; tw=A('twelve')-.4; tu=A('under')-.4; to=A('over')-.3
    x0,x1=230,1690; vx=lambda v: x0+(v-4)/(18-4)*(x1-x0); y=690
    g.rect(110,120,1700,860,(12,40,44),30,.88)
    g.text('PRICE OF A FOOTLONG',960,185,64,WHITE,'bu'); g.rect(x0-20,y,x1-x0+40,26,CREAM,13)
    for v in range(4,19,2): g.rect(vx(v)-2,y-14,4,54,CREAM); g.text(f'${v}',vx(v),y+78,44,CREAM,'b')
    px=vx(lp(5,7.87,ez((t-1.0)/max(.5,t7-.6)))); L=lp(300,440,(px-vx(5))/(vx(7.87)-vx(5)))
    ghost=t>tg
    if not ghost:
        g.curve([(vx(5),y+13),(px,y+13)],SUN,26); sub(g,min(max(px,480),900),470+math.sin(t*2)*5,560,face='happy',t=t); tag(g,px+20,y-70,f'${lp(5,7.87,ez((t-1.0)/max(.5,t7-.6))):.2f}',72,0,SUN)
        g.hand('2008 price + inflation (CPI)',1010,330,64,SUN,(t-1.2)/.8)
        if t>t7+.5: big(g,'$7.87',1400,470,170,SUN,(t-t7-.5)/.35)
    else:
        g.curve([(vx(5),y+13),(vx(7.87),y+13)],SUN,26); tag(g,vx(7.87),y-70,'$7.87',56,0,SUN)
        g.text('inflation only',vx(7.87)-15,y-150,40,SUN,'m')
        if t<tu:
            g.text('one price guide, October 2026',960,265,44,CREAM,'m',a=ez((t-tg)/.3)); sub(g,1200,440,640,150,face='worry' if t>tw else 'happy',t=t)
            if t>tw: k=ob((t-tw)/.4); g.curve([(vx(7.87),y+13),(lp(vx(7.87),vx(12.99),cl(k)),y+13)],BURN,26); tag(g,vx(12.99),y-70,'$12.99',76,0,BURN,WHITE,k); g.text('TURKEY',1200,560+0*t,1,WHITE)
        else:
            a=vx(8.69); b=lp(a,vx(17.39),ez((t-tu-.2)/max(.4,to-tu))); g.text('one price guide, October 2026',960,265,44,CREAM,'m'); g.curve([(a,y+13),(b,y+13)],RED,26)
            for i,(v,s) in enumerate(((8.69,'$8.69'),(17.39,'$17.39'))):
                if (i==0) or b>=vx(17.3): g.text(s,vx(v)-(90 if i else -40),y+150,64,WHITE,'bu')
            n=5
            for k in range(n):
                X=lp(620,1500,k/(n-1)); 
                if b>X-60 or k==0: sub(g,X,440+math.sin(t*3+k)*8,190+k*14,62+k*17,seed=k+2,sh=False)
def s_menu(g,t,d,A):
    tf=A('Fifteen')-.1; to=A('owner')-.4; tp=A('price')-.3; tx=A('foot')-.6
    if t<tp:
        bg(g,b_kitchen); g.rect(190,90,1540,680,(30,24,24),24); g.rect(190,90,1540,680,(120,84,56),24,1,16); g.text('UNDER $5',960,170,96,SUN,'bu')
        for k in range(15):
            i,j=k%5,k//5; u=ob((t-.35-k*.09)/.3)
            if u>0:
                with g.at(350+i*305,330+j*155,0,cl(u,.01,1.1)): sub(g,-20,0,128,68,seed=k,sh=False); g.circ(80,-34,40,SUN); g.text('<$5',80,-34,34,INK,'b')
        if t>to:
            apron(g,1690,1070,430,skin=0,la=60,ra=20,t=t); u=ob((t-to-.3)/.4)
            if u>0:
                with g.at(980,880,0,cl(u,.01,1.1)): g.rect(-430,-95,860,190,WHITE,40); g.poly([(400,-20),(600,-40),(400,40)],WHITE); g.text('A "NONPROFIT" OFFER',0,-14,64,RED,'bu',maxw=790); g.text('one owner, to Restaurant Business, 2026',0,52,34,INK,'m')
        return
    q=t-tp; bg(g,b_plat); g.rect(0,0,W,H,(8,12,30),0,.5); u=ob(q/.4); g.glow(500,420,420,SUN,.5)
    with g.at(500,430,math.sin(t*2)*3,cl(u,.01,1.1)): tag(g,0,0,'$4.99',130,0,SUN)
    g.text('SURVIVED',500,700,90,LIME,'bu',a=ez((q-.5)/.3))
    c=t-tx; L=760; x=1400
    if c<0: sub(g,x,430,L,190); ruler(g,x-L/2,560,L,12,60)
    else:
        sub(g,x,430,L,190,cut=(0,.5)); ruler(g,x-L/2,560,L,12,60,.5)
        if c<1.4:
            with g.at(x+190+c*300,430+1100*c*c-200*c,c*90): sub(g,-190,0,L,190,cut=(.5,1),sh=False)
            with g.at(x+190+c*160,590+1100*c*c-150*c,-c*120): g.rect(-190,-30,380,60,SUN,6)
        big(g,"DIDN'T",x,760,100,(255,96,84),(c-.35)/.35)
def s_lesson(g,t,d,A):
    ta=A('Ask',1)-.2; tb=A('Because')-.2; cam=ez((t-ta)/1.0)
    with g.at(0,0):
        g.c.translate(-W*cam*.92,0); g.c.save(); 
        g.c.drawImage(cached(b_day,W,H),0,0); g.c.drawImage(cached(b_kitchen,W,H),W,0); g.c.restore()
        # cliente e a oferta boa demais
        for k in range(10): rays(g,1000,470,SUN,.06,t) if k==0 else None
        g.rect(560,150,900,330,INK,24); g.rect(560,150,900,330,SUN,24,1,12); g.text('AMAZING DEAL!',1010,235,86,WHITE,'bu',maxw=820); g.text('$5',1010,378,170,SUN,'bu')
        for k in range(18):
            if int(t*6+k)%2: g.circ(590+k*50,172,9,WHITE); g.circ(590+k*50,458,9,WHITE)
        for i in range(4): person(g,240+i*170,960,390,[BLUE,TOM,(120,80,160),BURN][i],i,t=t+i,la=150 if i%2 else 30,ra=30 if i%2 else 140)
        sub(g,1230,760,560,150,seed=2); g.rect(900,820,1060,260,FOREST); g.rect(880,800,1100,30,CREAM,8)
        g.rect(W-20,0,70,H,(120,90,70)); g.rect(W+4,0,20,H,(160,124,96))
        # atras do balcao
        X=W+900; apron(g,X,1070,760,skin=2,la=48,ra=58,t=t); g.rect(X-520,880,1200,200,(170,178,188)); g.rect(X-540,860,1240,34,(214,220,226),8)
        with g.at(X+40,770,-6): 
            g.rect(-95,-120,190,240,INK,18); g.rect(-75,-100,150,60,(196,230,180),6); n=int(t*5); g.text(['4.99','-2.00','-.40','-RENT','0.86','0.31'][n%6] if t<tb+2.2 else '???',0,-70,40,INK,'mono')
            for i in range(9): g.rect(-72+(i%3)*50,-22+(i//3)*44,40,34,SUN if (n%9)==i else STEEL,6)
        r=random.Random(3)
        for k in range(7): 
            a=ob((t-ta-.5-k*.18)/.35)
            if a>0:
                with g.at(X-(620 if k<4 else -330)+(k%4)*(105 if k<4 else 130)*(1 if k<4 else 1),(810,740,820,760)[k%4],r.uniform(-14,14),cl(a,.01,1)): g.rect(-90,-50,180,100,CREAM,6); g.text(['RENT','FOOD','POWER','PAYROLL','CARDS','ROYALTY','REPAIRS'][k],0,0,36,RED,'b',maxw=160)
    if t<ta: 
        th=A('how')-.1; 
        if t>th: big(g,'HOW CAN THEY AFFORD IT?',960,80,76,INK,(t-th)/.35,sh=0)
    else: big(g,"WHO CAN'T?",960,130,170,RED,(t-ta-.35)/.35,sh=8,st=12,sc=WHITE)
def s_ask(g,t,d,A):
    bg(g,b_plat); g.rect(0,0,W,H,(8,30,34),0,.30); C_=[('$12.99?','TAMPA'),('$8?','OMAHA'),('$15?','L.A.'),('$6.99?','DALLAS'),('$11?','BOSTON')]
    sub(g,960,820,1100,280,face='happy',t=t); tp=A('price')-.3; tc=A('city')-.2
    for k,(p,c) in enumerate(C_):
        x=250+k*355; y=330+(k%2)*170+math.sin(t*2+k)*10; u=ob((t-.25-k*.22)/.35)
        if u>0:
            with g.at(x,y,0,cl(u,.01,1.1)): g.rect(-155,-85,310,170,WHITE,34); g.poly([(-40,80),(30,80),(-50,130)],WHITE); g.text(p,0,-22,66,FOREST if t<tp or int(t*4+k)%2 else BURN,'bu',maxw=280); g.text(c,0,46,48,INK,'b') if t>tc-.6 else g.text('...',0,44,40,DST,'b')
    big(g,'YOUR LAST FOOTLONG?',960,140,100,SUN,t/.35)
def s_end(g,t,d,A):
    bg(g,b_plat); g.rect(0,0,W,H,(8,30,34),0,.72)
    for x,s in ((500,'NEXT STOP'),(1420,'KEEP RIDING')):
        g.text(s,x,130,72,SUN,'bu'); g.rect(x-380,180,760,428,WHITE,20,.08); g.rect(x-380,180,760,428,SUN,20,1,8)
    station_dot(g,500,394,60,1,SUN); station_dot(g,1420,394,60,1,SUN); g.rect(560,413,800,24,SUN,0,.0)
    x=((t*260)%2700)-500; rails(g,770); subtrain(g,x,770,460,t,1)
    g.rect(0,836,W,244,(10,18,30)); g.text('EMPIRE MATH',960,885,64,WHITE,'bu'); g.text('Music: “Cheery Monday”, “Tiki Bar Mixer”, “Samba Isobel”, “Fresh Air” by Kevin MacLeod (incompetech.com), CC BY 4.0. Other tracks: CC0.',960,950,36,(200,206,214),'m',maxw=1760)
    g.text('Original illustrations. Subway and other names belong to their owners; no affiliation. An explanation, not financial advice.',960,1005,28,(160,170,180),'m',maxw=1760)
