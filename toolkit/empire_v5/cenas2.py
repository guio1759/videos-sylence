"""Cenas do longo (16:9) — capitulos 4 a 6 e tela final"""
from act import *
from cenas1 import *
def printed(g,key,x,y,h,rot,src=None,cred=''):
    """foto real impressa, inteira, com borda branca e fita, sobre fundo desenhado"""
    im=photo(key); sr=skia.Rect.MakeXYWH(*src) if src else skia.Rect.MakeWH(im.width(),im.height()); w=h*sr.width()/sr.height()
    with g.at(x,y,rot):
        g.rect(-w/2-14,-h/2-6,w+48,h+44,(0,0,0),4,.3); g.rect(-w/2-20,-h/2-20,w+40,h+40,WHITE,3); g.img(im,-w/2,-h/2,w,h,sr); g.rect(-90,-h/2-44,180,50,(250,226,150),2,.85)
    return w
def b_lab(g):
    g.grad(0,0,W,H,(44,30,72),(20,14,38)); 
    for k in range(26): g.rect(k*80,0,2,820,WHITE,0,.05)
    for k in range(11): g.rect(0,k*80,W,2,WHITE,0,.05)
    g.grad(0,820,W,260,(80,60,110),(40,28,64)); g.rect(0,816,W,8,(120,94,160))
def s_concentrate(g,t,d,A):
    """barril pinga xarope -> agua, acucar, bolhas -> lata"""
    bg(g,b_lab); ts=A('concentrate')-.3; tb=A('Bottlers')-.1; tw=A('water',0,99); tu=A('sweetener',0,99); tc=A('bubbles',0,99)
    g.glow(420,480,420,GOLD,.25); g.rect(230,640,380,40,DST,8); g.rect(260,680,30,240,DST); g.rect(550,680,30,240,DST)
    barrel(g,420,640,430,t,'CONCENTRATE','secret')
    if t<tb: 
        if t<ts: 
            can(g,1200,900,420,RED); u=ob((t-.6)/.3); 
            if u>0: 
                with g.at(1200,690,0,u): g.line(-170,-170,170,170,GOLD,40); g.line(170,-170,-170,170,GOLD,40)
        else:
            g.hand('the flavor base',900,330,120,GOLD,(t-ts)/.6); g.arrow([(880,350),(760,380),(660,440)],GOLD,12,(t-ts-.3)/.4)
            for k in range(3): bill(g,900+((t*240+k*420)%1200),620+k*90+math.sin(t*3+k)*16,250,math.sin(t*2+k)*10)
    else:
        # tanque
        n=sum(t>x for x in (tw,tu,tc)); lv=.18+.22*ez((t-tb)/.5)+.2*ez((t-tw)/.5)+.16*ez((t-tu)/.5)
        g.curve([(560,600),(760,600),(800,480),(960,560)],DST,34); g.curve([(560,600),(760,600),(800,480),(960,560)],(110,50,28),18,u=ez((t-tb)/.5))
        g.rect(900,360,420,540,WHITE,40,.12); h=520*lv; g.rect(912,890-h,396,h,mx((90,40,24),(150,74,40),.5*(t>tw)),30)
        r=random.Random(1)
        for k in range(30 if t>tc else 6): q=(t*r.uniform(.4,1)+r.random())%1; g.circ(930+r.random()*360,880-q*h,r.uniform(4,11),(255,220,180),.7)
        g.rect(900,360,420,540,WHITE,40,.6,7)
        for (tt,lab,col,x) in ((tw,'WATER',(90,170,240),970),(tu,'SWEETENER',(250,250,250),1110),(tc,'BUBBLES',MINT,1250)):
            u=ob((t-tt)/.35)
            if u>0:
                with g.at(x,250-(1-u)*200): g.rect(-30,-40,60,110,col,14); 
                g.text(lab,x,150 if lab!='SWEETENER' else 100,40,col,'d')
                if t-tt<1.2: g.rect(x-12,320,24,890-h-320,col,10,.8)
        can(g,1600,900,400*ob((t-tb-.4)/.4)+1,RED,face='happy',t=t); g.arrow([(1340,800),(1400,780),(1470,780)],GOLD,14,(t-tb-.5)/.4)
        g.text('BOTTLER',1110,980,60,WHITE,'d')
def s_vsprofit(g,t,d,A):
    """dois cofrinhos: 13 x 29"""
    g.grad(0,0,W/2,H,(18,84,96),(8,40,50)); g.grad(W/2,0,W/2,H,(196,40,46),(110,14,26)); t1=A('kept')-.1; t2=A('twenty-nine')-.4; tb=A('billion',0,99)-.5
    tn=A('bottler')-.1; r=random.Random(5); tk2=A('Coca-Cola')-.2
    if t<t1: [bill(g,120+r.random()*1700,((r.random()*1300+t*420)%1400)-120,190,math.sin(t*3+k)*18) for k in range(16)]
    g.rect(0,0,W,120,(10,20,28),0,.55)
    truck(g,480+math.sin(t*1.3)*30,980,420,t,TEAL,1,'BOTTLER'); barrel(g,1440,990-(abs(math.sin((t-tk2)*6))*46 if tk2<t<t2+.3 else 0),330,t,'COCA-COLA','CO.')
    for x,v,tt,s in ((480,13,t1,150),(1440,29,t2,230)):
        u=eo((t-tt)/.9); n=int(v*u)
        for j in range(n): c=j%5-2; rr=j//5; coin(g,x+c*62,700-rr*50-abs(math.sin(t*2.4+c*.5+rr))*7-((1-cl((t-tt-j*.025)/.2))*120),30,'¢',1,GOLD)
        if t>tt: g.text(f'{v*u:.0f}¢',x,250,s,WHITE,'d',sh=8)
    g.text('OPERATING PROFIT PER $1 OF SALES, 2025',960,70,52,WHITE,'d')
    if t>tb:
        u=ob((t-tb)/.4)
        with g.at(960,520,-4,u): g.rect(-320,-120,640,240,INK,24); g.text('AFTER $5.4B',0,-45,68,GOLD,'d'); g.text('IN ADVERTISING',0,50,50,WHITE,'d')
def s_stairs(g,t,d,A):
    """barril sobe uma escada de precos"""
    bg(g,b_sky,(255,170,120),(255,226,190)); rays(g,1700,150,WHITE,.12,t); L=[(12,'2022',A('twelve')),(8,'2023',A('eight')),(10,'2024',A('ten')),(5,'2025',A('five'))]; tf=A('forty')-.4
    cum=0; bx,by=200,930; X0=330
    g.rect(0,930,X0,150,(120,60,50))
    for k,(p,y,tt) in enumerate(L):
        u=ob((t-tt+.25)/.4); hh=(cum+p)*16; x=X0+k*330; h=hh*cl(u,0,1.1)
        if u>0: g.grad(x,930-h,330,h+150,(212,70,60),(120,30,40)); g.rect(x,930-h,330,14,CREAM); g.text(f'+{p}%',x+165,930-h+80,92,WHITE,'d'); g.text(y,x+165,1030,50,WHITE,'d')
        q=ez((t-tt+.05)/.45)
        if q>0: bx,by=lp(bx,x+165,q),lp(by,930-hh,q)-math.sin(q*math.pi)*70
        cum=(100+cum)*(100+p)/100-100
    if t<L[0][2]-.25: by-=abs(math.sin(t*5))*60; [g.rect(X0+k*330,930-(v)*16,330,v*16+150,(120,30,40),0,.10+.05*math.sin(t*4-k)) for k,v in enumerate((12,21,33,40))]
    barrel(g,bx,by,180,t,'RECIPE','',face='happy' if t>.5 else 'shifty')
    g.text('COCA-COLA NORTH AMERICA: PRICE + MIX',80,80,46,INK,'d','l')
    if t>tf:
        with g.at(520,330,-4,ob((t-tf)/.45)): g.text('+40%',0,0,270,RED,'d',sh=10); g.text('in 4 years',0,170,70,INK,'d')
def s_flatline(g,t,d,A):
    b=t; g.grad(0,0,W,H,(16,46,44),(6,20,24)); 
    for k in range(20): g.rect(k*100,0,1.5,H,MINT,0,.10)
    for k in range(11): g.rect(0,k*100,W,1.5,MINT,0,.10)
    T=[A('two'),A('one'),A('Flat'),A('one',1)]; V=[2,-1,0,-1]; tz=A('zero')-.3; ts=A('Same')-.1; tk=A('fair')-.4
    pts=[(120,560)]; x=120
    for k in range(4):
        u=ez((t-T[k]+.15)/.5); 
        if u>0: 
            x0=200+k*300; pts+=[(lp(x0,x0+60,u),560),(lp(x0,x0+120,u),560-V[k]*70*u),(lp(x0,x0+190,u),560)]
            g.text(('+2%','-1%','0%','-1%')[k],x0+120,560-(V[k]*70 if V[k] else 0)+(-90 if V[k]>=0 else 90),84,WHITE,'d',a=u); g.text(str(2022+k),x0+120,860,50,MINT,'d',a=u)
    e=pts[-1][0]; 
    if t>tz: e=lp(e,1800,ez((t-tz)/.6)); pts.append((e,560))
    g.curve(pts,MINT,12); g.circ(pts[-1][0],pts[-1][1],20,WHITE); g.glow(pts[-1][0],pts[-1][1],80,MINT,.6)
    g.text('DRINKS SOLD (NORTH AMERICA VOLUME)',120,110,60,WHITE,'d','l')
    if t>tz: g.text('= 0%',1560,420,130,WHITE,'d',a=ez((t-tz-.3)/.3))
    if t>ts:
        q=t-ts; g.rect(0,0,W,H,(8,20,24),0,.88*ez(q*3)); u=ob(q/.4); pack(g,520,800,420*cl(u,.01,1.1),RED); pack(g,1400,800,420*cl(u,.01,1.1),RED); g.text('2021',520,880,64,WHITE,'d'); g.text('2025',1400,880,64,WHITE,'d'); g.text('=',960,690,200,WHITE,'d')
        tm=A('forty',0)-.2
        for i,(x,n) in enumerate(((520,10),(1400,14))):
            for j in range(n):
                w=ob((t-tm-j*.05)/.25); 
                if w>0: g.oval(x-90,470-j*26-(1-w)*200,180,48,mx(GOLD,(0,0,0),.35)); g.oval(x-90,462-j*26-(1-w)*200,180,48,GOLD)
        if t>tm+.7: g.text('+40% PER DRINK',960,1000,84,GOLD,'d',a=ez((t-tm-.7)/.3)); 
    if t>tk:
        u=ob((t-tk)/.4); g.rect(0,905,W,175,(6,16,20)); g.rect(0,1050,W,8,MINT,0,.6)
        for k in range(16):
            x=(k*150-(t-tk)*190)%2400-200; can(g,x,1050,(118,92)[k%2],(RED,GOLD,MINT,(236,100,100))[k%4],label='',sh=False) if k%3 else bottle(g,x,1050,130,(60,110,80))
        with g.at(960,300,-2,u): g.rect(-320,-140,640,280,CREAM,16); g.text('TO BE FAIR',0,-75,56,RED,'d'); g.text('includes a shift to pricier',0,10,42,INK,'m'); g.text('products, not only price tags',0,70,42,INK,'m')
def s_mic(g,t,d,A):
    g.grad(0,0,W,H,(26,34,56),(8,10,22)); tq=A('equity')-.5; tr=A('right')-.15; tp=A('price',0,99)-.1
    for k in range(3): x=300+k*660; g.poly([(x-40,0),(x+40,0),(x+330,1080),(x-330,1080)],(200,220,255),.06)
    r=random.Random(int(t*7)); [g.glow(r.uniform(100,1820),r.uniform(880,1000),130,WHITE,.7) for _ in range(1)] if t<tq else None
    for k in range(16): px=60+k*122; g.circ(px,1010+(k%2)*24,56,(14,18,34)); g.rect(px-76,1052+(k%2)*24,152,80,(14,18,34),40)
    u=1-ez((t-tq)/.5)*.0
    if t<tq:
        g.rect(700,560,520,400,(120,70,50),16); g.rect(680,540,560,50,(150,92,66),10); person(g,960,900,620,(30,40,70),2,tie=RED,la=30+math.sin(t*5)*14,ra=40+math.cos(t*4)*20,t=t); g.rect(700,600,520,360,(120,70,50),16); g.text('INVESTOR CALL',960,740,40,CREAM,'d'); g.text('OCT 27, 2026',960,820,48,GOLD,'d')
        for k in range(4): g.line(860+k*66,560,900+k*40,470,DST,8); g.circ(900+k*40,464,18,INK)
    else:
        g.text('“',250,330,420,RED,'d',a=ez((t-tq)*4)); L=[('THE EQUITY',tq+.1,330,120,WHITE),('AND THE',tr-.5,470,80,(200,210,230)),('RIGHT',tr,620,230,GOLD),('TO TAKE PRICE',tp-.6,810,150,WHITE)]
        for s,tt,y,z,c in L:
            q=(t-tt)/.3
            if q>0:
                with g.at(960,y,0,lp(1.4,1,eo(q))): g.text(s,0,0,z,c,'d',a=cl(q),sh=6)
        g.hand('Henrique Braun, CEO, Coca-Cola',760,950,60,MINT,(t-tp)/.8)
def s_mic2(g,t,d,A):
    tb=A('But')-.1
    if t<tb:
        bg(g,b_sky,(150,214,224),(236,248,236)); g.grad(0,860,W,220,(92,160,96),(50,110,70)); y=440+math.sin(t*2)*16; balloon(g,640,y,170,t,face='happy'); can(g,1280,y+190,360,RED,face='happy',t=t,sh=False)
        with g.at(1280,y-230): g.line(-60,60,0,-20,INK,5); g.line(60,60,0,-20,INK,5); balloon(g,0,-110,90,t,'',col=RED)
        pill(g,960,900,'2026: SODA +4% vs PRICES +3.7%',64,INK,GOLD,a=ez((t-A('inflation'))/.3)); g.text('12 months to November · BLS',960,1010,36,WHITE,'m',a=ez((t-A('inflation'))/.3))
    else:
        q=t-tb; g.grad(0,0,W,H,(120,84,50),(50,32,20)); rays(g,960,520,(255,220,160),.10,-t); g.text('REWIND',960,110,90,CREAM,'d',a=.5+.5*math.sin(t*8)); yr=int(lp(2026,1886,ez(q/max(1,d-tb-.6)))); 
        g.circ(960,560,330,(60,38,24)); g.circ(960,560,330,GOLD,1,16)
        for k in range(12): a=k*math.pi/6; g.line(960+math.cos(a)*290,560+math.sin(a)*290,960+math.cos(a)*315,560+math.sin(a)*315,GOLD,8)
        for l,s,wd in ((200,9,16),(280,40,8)): a=-t*s/2; g.line(960,560,960+math.cos(a)*l*.95,560+math.sin(a)*l*.95,CREAM,wd)
        g.rect(700,460,520,200,INK,26,.9); g.text(str(yr),960,560,170,GOLD,'d')

# ---------- C5 niquel (vintage) ----------
def b_vint(g): 
    g.grad(0,0,W,H,(246,222,176),(222,184,126)); r=random.Random(8)
    for _ in range(1400): g.circ(r.uniform(0,W),r.uniform(0,H),r.uniform(.6,2.4),(120,80,40),.16)
    g.rect(30,30,W-60,H-60,(130,80,46),0,.7,5); g.rect(46,46,W-92,H-92,(130,80,46),0,.5,2)
def s_nickel(g,t,d,A):
    """moeda rola pela linha do tempo 1886 -> 1959"""
    bg(g,b_vint); tw=A('wars')-.5; td=A('Depression')-.4; tr=A('rival')-.4; t59=A('1959')-.1; e=ez((t-.4)/max(1,t59-.2))
    g.rect(140,800,1640,14,(110,64,36),7); X=lambda y:180+(y-1886)*21.3
    for y in range(1890,1960,10): g.rect(X(y)-3,790,6,34,(110,64,36)); g.text(str(y),X(y),865,40,(110,64,36),'m')
    x=lp(X(1886),X(1959),e); r=120; 
    with g.at(x,800-r,(x-180)/r*57.3): coin(g,0,0,r,'5¢',1,STEEL)
    g.text(str(int(lp(1886,1959,e))),960,190,220,(130,40,34),'d'); 
    for (tt,s,y0,xx) in ((tw,'WAR I',1914,X(1916)),(tw+.35,'WAR II',1939,X(1943)),(td,'DEPRESSION',1929,X(1930)),(tr,'RIVAL COLAS',1950,X(1953))):
        u=ob((t-tt)/.35)
        if u>0: 
            yy=560 if 'WAR' in s else (420 if s[0]=='D' else 290)
            with g.at(xx,yy,-3,u): g.line(0,60,0,800-yy,(110,64,36),5); g.rect(-g.tw(s,50,'d')/2-26,-46,g.tw(s,50,'d')+52,92,(130,40,34),10); g.text(s,0,0,50,CREAM,'d')
    if t>t59: rays(g,960,470,(130,40,34),.07*ez((t-t59)*2),t)
    if t>t59+.2 and t<tw: stamp(g,960,470,'STILL 5¢',120,(t-t59-.2)/.25,(130,40,34),-5)
def b_office(g):
    g.grad(0,0,W,820,(120,84,58),(86,56,38)); 
    for k in range(13): g.rect(k*160,0,6,820,(60,38,26),0,.5)
    g.grad(0,820,W,260,(92,54,34),(50,28,20)); g.rect(1240,110,360,420,(60,38,26),8); g.grad(1262,132,316,376,(170,210,220),(240,226,190)); g.rect(1412,132,14,376,(60,38,26)); g.rect(1262,310,316,14,(60,38,26)); g.glow(1420,330,520,(255,230,170),.35)
    g.rect(180,150,300,380,(60,38,26),6); g.rect(204,174,252,332,CREAM); g.text('5¢',330,340,130,(150,30,34),'d')
def s_lawyers(g,t,d,A):
    bg(g,b_office); t0=A('two')-.4; td=A('dollar',0,99)-.4; tn=A('never',0,99)-.2; te=A('economist',0,99)-.3; u=ez((t-t0)/1.2)
    person(g,1420,930,560,(50,60,54),0,hair=(170,160,150),tie=(150,30,34),la=30+20*math.sin(t*3),ra=20,t=t,flip=-1)
    g.rect(1120,700,700,60,(130,76,44),8); g.rect(1160,760,620,260,(100,56,32),6)
    leave=ez((t-te-1.6)/1.6)*900 if t>te else 0
    for k in range(2): person(g,lp(-200,420+k*250,u)-leave,960+k*20,560,((40,44,64),(84,60,44))[k],k*2,hat='fedora',tie=GOLD,la=20,ra=35+25*math.sin(t*3+k*2) if not leave else 15,t=t+k*2,walk=(u<1)*(t>t0) or leave>0,flip=-1 if leave else 1)
    if t<td: pill(g,440,130,'1899',90,(150,30,34),CREAM); 
    if t>A('bottles',0,99)-.2 and t<td: 
        q=ob((t-A('bottles',0,99)+.2)/.35); g.circ(960,300,150*q,CREAM); g.circ(850,440,22*q,CREAM); g.circ(815,490,12*q,CREAM); bottle(g,960,410,220*q)
    if t>td and t<te: 
        q=t-td; bill(g,960,250,460*ob(q/.4),-4+math.sin(t*2)*3); 
        if t>tn: stamp(g,960,250,'NEVER COLLECTED',74,(t-tn)/.25,(170,24,30),-8)
    if t>te:
        q=ob((t-te)/.4); g.rect(640,130,1020,200*cl(q),CREAM,30); 
        if q>.8: g.text('“…you probably want them to leave.”',1150,205,42,INK,'s'); g.text('Andrew Young, economist (NPR)',1150,280,36,(130,40,34),'m')
def ring(g,x,y,rx,ry,u,col=RED,w=12):
    if u>0: q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(x-rx,y-ry,rx*2,ry*2),-160,359*cl(u)); g.c.drawPath(q,g.p(col,1,w))
def bottle(g,x,y,h,col=(120,60,36),empty=False):
    """garrafa antiga generica de lateral reta; y = base"""
    w=h*.3; q=skia.Path(); q.moveTo(x-w/2,y);q.lineTo(x-w/2,y-h*.55);q.quadTo(x-w/2,y-h*.7,x-w*.18,y-h*.78);q.lineTo(x-w*.18,y-h*.95);q.lineTo(x+w*.18,y-h*.95);q.lineTo(x+w*.18,y-h*.78);q.quadTo(x+w/2,y-h*.7,x+w/2,y-h*.55);q.lineTo(x+w/2,y);q.close()
    g.c.drawPath(q,g.p((150,196,180) if empty else col,.55 if empty else 1)); g.c.drawPath(q,g.p((210,236,220),.9,h*.014)); g.rect(x-w*.22,y-h,w*.44,h*.07,GOLD,4)
    if not empty: g.rect(x-w*.46,y-h*.46,w*.92,h*.24,CREAM); g.text('COLA',x,y-h*.34,h*.1,(150,30,34),'d',maxw=w*.8)
    g.rect(x-w*.36,y-h*.52,w*.08,h*.44,WHITE,3,.4)
def s_forever(g,t,d,A):
    bg(g,b_paper,(226,190,140)); t9=A('ninety-two')-.3; tf=A('Forever')-.1
    w=printed(g,'syrup',430,540,820,-3+math.sin(t)*.4,(60,100,1160,1420)); g.text('Early Coca-Cola syrup jug',430,1030,32,INK,'m')
    contract(g,1310,560,860,920,2,'SYRUP AGREEMENT · 1899',9,3,(t-t9)/.5,'92¢ per gallon',seed=5)
    stamp(g,1310,760,'FOREVER',170,(t-tf)/.22,RED,-10)
def s_nogain(g,t,d,A):
    """loja sobe o preco; cofrinho da Coca vazio; so xarope paga"""
    bg(g,b_vint); td=A('dime')-.3; tn=A('nothing')-.3; ts=A('only')-.1; tw=A('sell',0,99)-.3
    # balcao
    g.rect(120,300,620,640,(150,60,50),14); 
    for k in range(7): g.poly([(100+k*96,300),(196+k*96,300),(190+k*94,400),(106+k*94,400)],CREAM if k%2 else (190,40,44))
    g.text('SODA SHOP',430,350,1,CREAM); g.rect(180,430,500,300,(70,40,30),8); person(g,430,790,380,CREAM,0,hat='cap',la=50+30*math.sin(t*3),ra=110,t=t); g.rect(110,700,640,60,(120,70,40),6); g.rect(130,760,600,180,(110,50,42)); bottle(g,240,700,130); bottle(g,640,700,130)
    dime=t>td; tag(g,430,850,'10¢' if dime else '5¢',110,-3,RED if dime else GOLD,WHITE if dime else INK,ob((t-td)/.35) if dime and t<td+.5 else 1)
    # cofre da empresa
    g.rect(1200,330,560,610,(60,40,70),26); g.rect(1230,360,500,550,(90,64,104),20); g.text('COCA-COLA GETS',1480,430,37,CREAM,'d'); 
    if t<ts:
        v='$0' if t>tn else '...'; g.text(v+' EXTRA' if t>tn else v,1480,640,110,GOLD,'d',maxw=460)
        if dime: 
            for k in range(3):
                q=((t-td)*.7+k*.33)%1; coin(g,lp(760,1130,q),560-math.sin(q*math.pi)*120,34,'5¢',1,STEEL,1-q)
            g.line(1130,420,1130,760,RED,16); g.text('BLOCKED',980,800,64,RED,'d') if t>tn else None
    else:
        n=int(cl((t-tw)/1.4)*20) if t>tw else 3
        g.text('PAID PER GALLON',1480,510,38,WHITE,'d')
        for k in range(n): barrel_mini(g,1290+(k%5)*95,622+(k//5)*84)
        for k in range(4 if t>tw else 1): q=((t-ts)*.6+k*.25)%1; bottle(g,lp(1130,800,q),640-math.sin(q*math.pi)*90,120)
        if t>tw: g.hand('sell more Cokes!',800,250,100,(150,30,34),(t-tw)/.6)
def barrel_mini(g,x,y): g.rect(x-34,y-66,68,70,GOLD,10); g.rect(x-34,y-50,68,8,(110,64,36)); g.rect(x-34,y-18,68,8,(110,64,36))
def s_adphoto(g,t,d,A):
    ts=A('Signs')-.1; tt=A('trays')-.1; tb=A('whole')-.1; ti=A('If')-.1; bg(g,b_brick)
    z=ez(t/d); w=printed(g,'ad5c',470,560,900,-2)
    g.arrow([(960,900),(830,900),(735,790)],GOLD,14,(t-.7)/.4,46); g.hand('5¢, right on the ad',900,975,84,GOLD,(t-.6)/.7); g.text('Coca-Cola ad, c. 1900 · public domain, via Wikimedia Commons',1860,1045,28,CREAM,'r','r',a=.8)
    for tt_,x,y,k in ((ts,1130,230,0),(tt,1580,270,1),(tb,1360,600,2)):
        u=ob((t-tt_)/.35)
        if u<=0: continue
        with g.at(x,y,(-4,5,0)[k],u):
            if k==0: g.rect(-180,-110,360,220,(196,36,42),16); g.rect(-164,-94,328,188,CREAM,10,1,6); g.text('5¢',0,0,150,GOLD,'d')
            if k==1: g.circ(0,0,150,STEEL); g.circ(0,0,128,(196,36,42)); g.text('5¢',0,0,120,CREAM,'d')
            if k==2: g.rect(-340,-150,680,330,(150,120,96)); g.rect(-300,-110,600,190,(196,36,42)); g.text('COLA 5¢',0,-15,96,CREAM,'d'); [g.rect(-300+j*130,100,80,80,(60,50,50)) for j in range(5)]
    if t>ti: 
        with g.at(1370,850,-3,ob((t-ti-.6)/.35)): tag(g,0,0,'10¢',80,0,CREAM); g.line(-150,-70,150,70,RED,18); g.line(150,-70,-150,70,RED,18)
def s_vending(g,t,d,A):
    bg(g,b_vint); tr=A('rewritten')-.3; tn=A('nickel')-.2; tv=A('vending')-.4; tm=A('Most')-.1
    if t<tv:
        contract(g,560,560,680,860,-3,'SYRUP AGREEMENT',9,seed=5); 
        q=ez((t-tr)/.5); 
        if q>0: g.line(300,300,300+520*q,300+480*q,RED,20); stamp(g,560,640,'REWRITTEN 1921',74,(t-tr-.4)/.22,(130,40,34),-8)
        if t>tn-.8:
            r=random.Random(6)
            for k in range(46): 
                u=ob((t-tn+.8-k*.03)/.3); 
                if u>0: coin(g,r.uniform(1000,1840),r.uniform(130,960),r.uniform(36,70)*u,'5¢',1,STEEL)
    else:
        q=t-tv; cam=q*46; 
        for row,(y,s,sp) in enumerate(((560,240,.4),(760,340,.7),(1020,520,1.1))):
            for k in range(14): 
                x=(k*s*.62-cam*sp)+60; u=ob((q-k*.05-row*.12)/.35)
                if u>0 and -200<x<2100: machine(g,x,y+(1-u)*200,s*cl(u,.05,1.1),t,'5¢ ONLY')
        g.rect(0,40,W,150,INK,0,.85); g.text('ABOUT 400,000 MACHINES BY 1950',960,115,66,GOLD,'d')
        if t>tm:
            v=(t-tm)/.4; coin(g,960,560,230*ob(v),'5¢',math.cos(max(0,1-v)*5),STEEL); g.text('NICKELS ONLY',960,880,120,WHITE,'d',st=10,a=cl(v))
def s_ike(g,t,d,A):
    """dois cacadores de costas ao entardecer; moeda de 7,5 centavos; carimbo NO"""
    g.grad(0,0,W,700,(244,150,96),(255,220,160)); g.circ(1380,440+t*9,130,(255,244,210)); g.glow(1380,470,420,(255,240,190),.6)
    for c,y0,a,f in (((176,110,96),600,60,300),((120,76,78),700,46,210),((64,44,56),800,30,150)):
        g.poly([(0,1080)]+[(x,y0+a*math.sin(x/f+y0)) for x in range(0,1960,40)]+[(1920,1080)],c)
    tc=A('coin')-.3; t7=A('seven')-.3; te=A('President')-.3; tt=A('Treasury')-.1; r=random.Random(3)
    for k in range(5): x=(300+k*70+t*70)%2200; y=230+k*26+math.sin(t*7+k)*8; f=math.sin(t*8+k)*14; g.curve([(x-26,y-f),(x,y),(x+26,y-f)],(60,40,50),6)
    td=A('dime',0,99)
    for x,s,hat in ((520,520,'fedora'),(800,540,'cap')): person(g,x,1010,s,sil=(26,18,30),hat=hat,la=20,ra=12 if x<600 else 24,t=t)
    g.line(420,980,300,560,(26,18,30),14); g.line(900,980,1010,560,(26,18,30),14)
    if t<A('So')-.1: tag(g,300,230,'5¢',110,0,GOLD); g.arrow([(480,230),(560,200),(640,230)],INK,14,(t-.5)/.4,44); tag(g,860,230,'10¢',160,0,RED,WHITE,ob((t-.7)/.35)); g.text('+100%',860,400,84,DRED,'d',a=ez((t-1)/.3))
    elif t<tc: pill(g,1380,250,'1953',110,INK,GOLD)
    if t>A('boss',0,99) and t<te: g.hand("Coke's boss",330,430,64,INK,(t-A('boss',0,99))/.4)
    if t>te: g.hand('the President',720,420,64,INK,(t-te)/.4)
    if t>tc:
        u=ob((t-tc)/.4); coin(g,1440,470,220*u,'7.5¢' if t>t7 else '?',math.cos(max(0,.9-(t-tc))*7),(214,170,90)); g.text('NEW COIN',1440,770,80,CREAM,'d',st=8,sc=(64,44,56),a=cl(u))
    stamp(g,1440,480,'NO.',220,(t-tt-.2)/.22,RED,-12)
def s_blank(g,t,d,A):
    bg(g,b_vint); te=A('empty')-.2; tn=A('nine')-.6; tg=A('nothing')-.2; machine(g,380,1000,860,t); 
    for k in range(9):
        x=820+(k%5)*215 if k<5 else 930+(k-5)*215; y=520 if k<5 else 960; u=ob((t-.6-k*.1)/.35); e=k==6
        if u>0: bottle(g,x,y,330*cl(u,.01,1.1),empty=(e and t>te))
        if e and t>tn: ring(g,x,y-165,120,200,(t-tn)/.5)
    q=(t-A('Put'))/.7
    if 0<q<1.4: coin(g,lp(700,505,ez(q)),lp(500,430,ez(q)),40,'5¢',math.cos(q*8),STEEL)
    if t>tg: stamp(g,1250,330,'NOTHING. SORRY.',92,(t-tg)/.22,RED,-6)
    g.text('1951 idea, described by Levy & Young',1840,1040,28,(110,64,36),'m','r')

# ---------- C6 contrato ----------
def s_chap6(g,t,d,A):
    bg(g,b_line); u=ez(t/.5); g.rect(0,0,W,H,(6,8,22),0,.75); g.glow(1330,560,620,GOLD,.35)
    contract(g,1330,570+(1-u)*600,600,800,3+math.sin(t)*1.0,'THE CONTRACT',9,5,(t-A('contract')-.1)/.4,seed=2); m=t*1.2; g.circ(1330+math.cos(m)*90,640+math.sin(m*1.3)*70,130,(200,230,240),.25); g.circ(1330+math.cos(m)*90,640+math.sin(m*1.3)*70,130,GOLD,1,18); g.line(1420+math.cos(m)*90,730+math.sin(m*1.3)*70,1530+math.cos(m)*90,850+math.sin(m*1.3)*70,GOLD,28)
    x0=lp(-900,120,eo((t-.1)/.5)); g.text('THE NEW',x0,360,150,WHITE,'d','l',sh=8,maxw=860); g.text('CONTRACT',x0,540,150,WHITE,'d','l',sh=8,maxw=860); g.hand('the last clue',x0,690,84,GOLD,(t-.8)/.6)
def s_newdeal(g,t,d,A):
    """painel de controle: preco do concentrado mexe com 3 alavancas"""
    bg(g,b_lab); L=[('PRICE',A('charges')-.3,RED),('CHANNEL',A('sells')-.3,(80,160,230)),('SIZE',A('size')-.3,MINT)]; tf=A('frozen')-.3
    n=sum(t>x[1] for x in L); lv=.25+sum(.22*ez((t-x[1])/.5) for x in L)
    # termometro/tanque do preco do concentrado
    barrel(g,1500,950,560,t,'CONCENTRATE','PRICE'); g.rect(1250,240,70,700,WHITE,35,.18); g.rect(1260,930-680*lv,50,680*lv,GOLD,25); g.text('$',1285,930-680*lv-50,80,GOLD,'d')
    if t<L[0][1]:
        q=ez(t/.4)*(1-ez((t-tf-.7)/.5)); g.rect(1190,300,680,680,(190,230,250),40,.55*q); g.text('FROZEN',1530,480,120,(8,40,90),'d',a=q)
        if tf+.5<t<tf+1.4: 
            r=random.Random(2)
            for k in range(24): a=r.uniform(0,6.28); v=(t-tf-.5)*900*r.uniform(.4,1); g.poly([(1530+math.cos(a)*v,600+math.sin(a)*v),(1560+math.cos(a)*v,640+math.sin(a)*v),(1510+math.cos(a)*v,650+math.sin(a)*v)],(220,244,255),.9)
    for k,(s,tt,c) in enumerate(L):
        x=220+k*330; g.rect(x-130,300,260,640,(30,22,50),24); g.rect(x-14,380,28,430,DST,14); u=ob((t-tt)/.45); y=lp(760,430,u); g.rect(x-70,y-34,140,68,c,18); g.rect(x-50,y-5,100,10,WHITE,5,.6)
        g.text(s,x,880,36,WHITE if t>tt else DST,'d'); 
        if t>tt: g.glow(x,y,160,c,.35)
    ic=t>L[2][1]
    g.text('WHAT MOVES THE PRICE OF THE SYRUP',640,170,54,WHITE,'d',maxw=1080); g.text('“incidence-based pricing” · bottler 10-K',640,1010,36,GOLD,'m')
def s_lever(g,t,d,A):
    """lado a lado: contrato velho x novo; preco sobe, moeda bloqueada x moeda cai"""
    g.grad(0,0,W/2,H,(206,164,108),(150,108,64)); g.grad(W/2,0,W/2,H,(210,48,52),(120,16,28)); t0=A('nothing')-.3; tn=A('new')-.4; tg=A('share')-.3; ta=A('hidden')-.2; pu1=ez((t-A('price')+.2)/.6); pu2=ez((t-A('price',1)+.2)/.6)
    for i,(cx,ttl,c) in enumerate(((480,'OLD DEAL · 1899',INK),(1440,'NEW DEAL · TODAY',WHITE))):
        if i and t<tn: g.rect(W/2,0,W/2,H,(20,10,20),0,.8); g.text('?',1440,560,400,WHITE,'d',a=.2); continue
        g.text(ttl,cx,90,66,c,'d'); pu=pu2 if i else pu1; y=lp(620,300,pu); g.rect(cx-330,180,24,700,INK,12,.4); tag(g,cx-120,y,'PRICE',64,0,GOLD); g.arrow([(cx-318,840),(cx-318,700),(cx-318,y)],c,14,1,40)
        barrel(g,cx+170,880,340,t,'COCA-COLA','',face=('worry' if i==0 else 'happy'))
        if i==0 and t>t0: stamp(g,cx+20,960,'+ $0',110,(t-t0)/.22,INK,-5)
        if i==1 and t>tg:
            for k in range(12): q=((t-tg)*.9+k/12)%1; coin(g,cx+170+math.sin(k*2.4)*130,lp(120,540,q),32,'¢',math.cos(t*8+k),GOLD,cl((1-q)*4))
            g.text('+ MORE',cx+20,970,120,GOLD,'d',sh=6)
    g.rect(W/2-5,0,10,H,CREAM)
    if t>ta: 
        q=ob((t-ta)/.4)
        with g.at(960,500,-3,q): contract(g,0,0,520,620,0,'ANNUAL REPORT',8,3,(t-ta-.3)/.4,'incidence-based pricing'); g.text('it’s public',0,250,60,RED,'h')
def s_minican(g,t,d,A):
    bg(g,b_store,.25); g.rect(0,880,W,200,(246,240,230)); g.rect(0,880,W,14,(190,180,170)); t1=A('shelf')-.3; t2=A('ten')-.2; p1=A('sixty-eight')-.8; p2=A('ninety-four')-.6; th=A('half')-.3; tp=A('seventy-five')-.4
    for k in range(12): 
        u=ob((t-t1-k*.04)/.3); 
        if u>0: can(g,200+(k%6)*110,(880 if k>5 else 660),210*cl(u,.01,1.1),RED,sh=False)
    for k in range(10):
        u=ob((t-t2-k*.04)/.3); 
        if u>0: can(g,1220+(k%5)*104,(880 if k>4 else 710),155*cl(u,.01,1.1),(236,64,70),sh=False)
    if t>p1: tag(g,470,985,'$7.68',100,0,GOLD,sc=ob((t-p1)/.35))
    if t>p2: tag(g,1430,985,'$6.94',100,0,GOLD,sc=ob((t-p2)/.35))
    if t<th: g.rect(0,40,W,130,INK,0,.85); g.text('WALMART.COM, OCTOBER 2026',960,105,64,WHITE,'d')
    if t>th:
        g.rect(0,40,W,350,INK,0,.93); u=ez((t-th)/.7); g.text('SODA INSIDE',120,100,44,GOLD,'d','l'); g.rect(120,140,800*u,70,RED,10); g.text('144 oz',940,175,54,WHITE,'d','l',a=u); g.rect(120,240,800*75/144*u,70,(236,100,100),10); g.text('75 oz',140+800*75/144,275,54,WHITE,'d','l',a=u)
        if t>tp: 
            with g.at(1590,215,-3,ob((t-tp)/.4)): g.text('+75%',0,-20,170,GOLD,'d'); g.text('per ounce',0,90,54,WHITE,'d')
def s_buyfive(g,t,d,A):
    bg(g,b_store,.2); g.rect(0,900,W,180,(120,100,90)); tb=A('buy')-.2; t3=A('three')-.2; tf=A('Five')-.1; ts=A('still')-.4; tu=A('buy',1)-.4; carry=t>tu
    g.rect(300,40,1320,190,RED,20); g.text('BUY 2  GET 3 FREE',960,118,110,WHITE,'d',maxw=1220); g.text('Kroger stores, November 2024',960,205,34,CREAM,'m')
    if t<tb+.2: tag(g,960,560+math.sin(t*3)*14,'SALE',210,math.sin(t*2.6)*7,GOLD,sc=ob(t/.4)*(1-ez((t-tb)/.2))+.001)
    for k in range(5):
        tt=tb if k<2 else t3; u=bnc((t-tt-k*.08)/.5); 
        if t>tt: 
            x=300+k*330; y=lp(-100,880,u); pack(g,x,y,270,RED if k<2 else GREEN,0); 
            if t>tt+.6 and k>1: g.text('FREE',x,y-218,66,GOLD,'d',sh=5)
    if t>tf and t<ts: 
        with g.at(960,440,-3,ob((t-tf)/.4)): g.rect(-420,-110,840,220,INK,24,.92); g.text('5 packs ≈ $20',0,0,82,GOLD,'d')
    if t>ts: tag(g,960,440,'$4 each',150,-3,GOLD,sc=ob((t-ts)/.4)); 
    if carry: g.hand('if you carry five home',620,1000,92,GOLD,(t-tu)/.7)
def s_pepsi(g,t,d,A):
    """latas azuis: preco +5, vendas -3,5; CEO"""
    g.grad(0,0,W,H,(30,80,180),(8,24,74)); t5=A('five')-.3; ts=A('three')-.3; tc=A('CEO')-.6; tu=A('day')-.3
    if t<tc:
        tq=A('Ask')-.1; g.text('PEPSICO BEVERAGES, NORTH AMERICA 2025',960,90,56,WHITE,'d'); n=14
        if t<t5: 
            with g.at(960,400,-3,ob(t/.35)): g.text('CAN YOU PUSH BACK?' if t<tq else 'ASK PEPSI.',0,0,130 if t<tq else 190,GOLD,'d',sh=8,maxw=1600)
        for k in range(n):
            gone=k==n-1 and t>ts+.3; x=170+k*122; can(g,x,900-abs(math.sin(t*3+k*.45))*22+(ez((t-ts-.3)/.6)*500 if gone else 0),230,BLUE,40*ez((t-ts-.3)/.6) if gone else 0,label='')
        g.rect(0,900,W,180,(6,18,54)); 
        for x,s,l,tt,c,dr in ((540,'+5%','PRICE',t5,GOLD,-1),(1380,'-3.5%','VOLUME',ts,(255,120,120),1)):
            u=ob((t-tt)/.4)
            if u>0:
                with g.at(x,400,0,u): g.text(s,0,0,210,c,'d',sh=8); g.text(l,0,150,60,WHITE,'d')
                g.arrow([(x+(370 if dr<0 else 440),400-dr*90),(x+(370 if dr<0 else 440),400),(x+(370 if dr<0 else 440),400+dr*90)],c,22,(t-tt)/.4,60)
    else:
        for k in range(3): x=300+k*660; g.poly([(x-40,0),(x+40,0),(x+330,1080),(x-330,1080)],(200,220,255),.07)
        person(g,430,1000,640,(24,34,70),2,tie=BLUE,la=20,ra=30+20*math.sin(t*4),t=t); L=[('“We don’t feel good',A('don\'t',0,99) if A('don\'t',0,99)<90 else tc+1,330),('about the beverage',A('beverage',0,99),440),('business.”',A('business',0,99),550)]
        for s,tt,y in L: g.text(s,720,y,92,WHITE,'b','l',a=ez((t-tt+.2)/.25))
        g.text('Ramon Laguarta, PepsiCo CEO · Oct 8, 2026',720,650,40,(170,200,255),'m','l',a=ez((t-tc-1.2)/.4))
        if t>tu: 
            with g.at(1250,840,-3,ob((t-tu-.5)/.4)): g.rect(-480,-90,960,180,GOLD,20); g.text('SODA PRICES: UP AGAIN',0,0,74,INK,'d',maxw=880)
def s_verdict(g,t,d,A):
    bg(g,b_line); T=[A('half')-.2,A('can')-.1,A("bottler's")-.1,A('recipe')-.1]; tst=A('store')-.8; S=['~HALF','SMALL PIECE','PROFIT ×3.5','4 YEARS RUNNING']; m=ez((t-tst)/.6)
    with g.at(-m*210,0): suspects(g,t,face='worry')
    g.text('$2.72',960,120,150,GOLD,'d',sh=6)
    for i,(n,x) in enumerate(SUS):
        if t>T[i]: stamp(g,x-m*(210+(70 if i==3 else 0)),(238,392,690,450)[i],S[i],(60,40,44,32)[i],(t-T[i])/.22,RED,-4)
    if t>A('public')-.5 and t<T[1]: g.hand('exact split: not public',960,235,70,WHITE,(t-A('public')+.5)/.5,'m')
    if t>T[3]+.3: g.text('price + mix, 2022–2025',1560-m*210,1010,30,(200,206,220),'m')
    if t>tst:
        x=1700; u=ob((t-tst)/.5); y=880+(1-u)*400; g.rect(x-160,y-380,320,380,(230,214,190),8); g.rect(x-180,y-420,360,80,GREEN,8); g.text('STORE',x,y-380,56,WHITE,'d'); g.rect(x-50,y-180,100,180,(60,50,50),6); g.rect(x-140,y-290,110,80,(255,226,150)); g.rect(x+30,y-290,110,80,(255,226,150)); g.text('?',x,y-520,200,WHITE,'d',a=.6+.4*math.sin(t*5)); g.rect(x-128,906,256,62,INK,10); g.text('CASE OPEN',x,937,36,GOLD,'b')
def s_lesson(g,t,d,A):
    tw=A('Ask',0)-.1; t9=A('1899')-.2; tt=A('Today')-.2
    g.grad(0,0,W,H,(255,204,92),(244,150,60)); rays(g,960,600,WHITE,.16,t)
    if t<tw:
        with g.at(960,470+math.sin(t*3)*8,math.sin(t*2)*3): tag(g,0,0,'$ ↑',260,0,RED,WHITE) if False else tag(g,0,0,f'${4.13+2.72*ez(t/2.2):.2f}',230,0,RED,WHITE)
        g.text('DON\'T JUST ASK',960,150,90,INK,'d'); g.text('WHAT GOT MORE EXPENSIVE',960,850,90,INK,'d',a=ez((t-A('what'))/.3))
    elif t<t9:
        q=t-tw; g.text('ASK',960,170,130,INK,'d'); 
        for s,y,z,tt_ in (('WHO GETS PAID MORE',430,150,A('who')),('WHEN IT DOES',610,150,A('when'))): 
            with g.at(960,y,0,lp(1.3,1,eo((t-tt_)/.3))): g.text(s,0,0,z,DRED,'d',a=ez((t-tt_+.1)/.2),maxw=1600)
        for k in range(9): coin(g,200+k*190,900+abs(math.sin(t*4+k))*-70,54,'¢',math.cos(t*3+k),GOLD)
    else:
        for i,(x,y1,s,tt_) in enumerate(((480,'1899','NOBODY AT COKE',A('nobody')),(1440,'TODAY','ALMOST EVERYBODY',A('almost')))):
            if i and t<tt: continue
            g.rect(x-420,180,840,760,CREAM if i==0 else INK,30); g.text(y1,x,280,100,DRED if i==0 else GOLD,'d')
            for k in range(4):
                on=i==1 and t>tt_+k*.12; px=x-270+k*180; person(g,px,770,330,(130,120,110) if not on else [RED,TEAL,BLUE,GREEN][k],k,la=165*ob((t-tt_-k*.12)/.3) if on else 12,ra=165*ob((t-tt_-k*.12)/.3) if on else 12,t=t+k,legs=INK if i==0 else (90,84,110))
                if on: coin(g,px,390-abs(math.sin(t*5+k))*26,38,'$',1,GOLD)
            g.text(s,x,860,58,INK if i==0 else WHITE,'d',a=ez((t-tt_+.1)/.2),maxw=780)
def s_ask(g,t,d,A):
    bg(g,b_store,.45); tp=A('price')-.2; pack(g,960,820,640,RED); tag(g,960,380,'$ ? ? ?',210,math.sin(t*2)*4,GOLD,sc=ob(t/.4)); r=random.Random(4)
    N=['Ohio: $ ?','Texas: $ ?','New York: $ ?','Iowa: $ ?','Florida: $ ?']
    for k,s in enumerate(N):
        u=ob((t-tp-k*.18)/.35); x,y=[(330,300),(1590,330),(300,620),(1610,640),(960,150)][k]
        if u>0:
            with g.at(x,y+math.sin(t*2+k)*8,0,u): w=g.tw(s,48,'m')+70; g.rect(-w/2,-46,w,92,WHITE,40); g.poly([(-20,40),(24,40),(0,76)],WHITE); g.text(s,0,0,48,INK,'m')
    g.rect(0,930,W,110,INK,0,.85); g.text('YOUR PRICE + YOUR CITY IN THE COMMENTS',960,985,58,GOLD,'d')
MUS=''
def s_end(g,t,d,A):
    bg(g,b_line); g.rect(0,0,W,H,(8,8,20),0,.6); g.text('NEXT CASE',500,150,84,GOLD,'d'); 
    g.rect(110,250,780,440,WHITE,20,.08); g.rect(110,250,780,440,GOLD,20,1,8); g.rect(1030,250,780,440,WHITE,20,.08); g.rect(1030,250,780,440,GOLD,20,1,8); g.text('WATCH NEXT',1420,150,84,WHITE,'d')
    can(g,500,670,320,RED,face='shifty',t=t,label=''); coin(g,1420,470,130,'5¢',math.cos(t*1.5),STEEL)
    g.text('EMPIRE MATH',960,800,90,WHITE,'d'); g.text('Music by Kevin MacLeod (incompetech.com), CC BY 4.0:',960,900,32,(200,200,214),'m'); g.text(MUS,960,945,30,(200,200,214),'m',maxw=1700); g.text('Photos: public domain, via Wikimedia Commons. This is an explanation, not financial advice.',960,1000,28,(160,160,176),'m')
