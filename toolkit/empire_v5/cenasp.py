"""Cenas 9:16 nativas dos shorts (1080x1920). Conteudo entre y=190 e 1390; legenda em ~1500"""
from act import *
from cenas2 import bottle,ring,printed,barrel_mini
import act
W,H=1080,1920
def pstore(g,dim=0):
    g.grad(0,0,W,H,(255,236,206),(236,196,150)); cols=[RED,TEAL,GREEN,(240,140,40),BLUE,(120,60,150)]
    for row in range(5):
        y=420+row*235; g.rect(0,y-216,W,216,(196,150,110))
        for k in range(17): can(g,36+k*66,y,150,cols[(k//4+row*2)%6],label='',sh=False)
        g.rect(0,y,W,30,(246,240,230)); [g.rect(50+k*280,y+2,90,24,GOLD,3) for k in range(4)]
    g.grad(0,1390,W,530,(224,206,186),(150,120,100))
    if dim: g.rect(0,0,W,H,(10,10,30),0,dim)
def pg(a,b): 
    def f(g): g.grad(0,0,g.W,g.H,a,b)
    return f
def pvint(g):
    g.grad(0,0,W,H,(246,222,176),(214,172,112)); r=random.Random(8)
    for _ in range(1400): g.circ(r.uniform(0,W),r.uniform(0,H),r.uniform(.6,2.4),(120,80,40),.16)
    g.rect(24,24,W-48,H-48,(130,80,46),0,.7,5)
BR=(130,40,34)
def s_tag(g,t,d,A):
    bg(g,pstore,.05); tn=A('Now')-.1; sh=math.sin(t*46)*10*math.exp(-abs(t-tn-.5)*7) if t>tn else 0; pack(g,500+sh,1370,760)
    if t<tn: tag(g,560+math.sin(t*2)*8,620,'$4.13',190,math.sin(t*2.6)*4,GOLD); pill(g,540,850,'NOV 2019',80,INK)
    else:
        f=cl((t-tn)/.8); 
        if f<1: tag(g,560-500*f,620+900*f*f,'$4.13',190,-70*f,GOLD)
        tag(g,575,600,'$6.85',184,math.sin(t*2.6)*4,RED,WHITE,ob((t-tn)/.45)); pill(g,540,850,'NOV 2026',80,INK,GOLD)
    g.text('U.S. average, 12 cans · BLS',540,1440,34,INK,'m')
def s_who(g,t,d,A):
    g.grad(0,0,W,H,(40,44,84),(10,12,30)); rays(g,540,700,GOLD,.10,t); g.text('WHO GOT IT?',540,330,120,WHITE,'d',maxw=960); 
    with g.at(540,560,-3,ob(t/.4)): g.text('$2.72',0,0,250,GOLD,'d',sh=10)
    balloon(g,190,870,110,t,'?',face='shifty'); can(g,430,1340,440,RED,face='shifty',t=t,label=''); truck(g,700,1340,330,t,TEAL,.3,''); eyes(g,650,1254,22,'shifty',t); barrel(g,890,1340,330,t+2,'RECIPE','','shifty') if False else barrel(g,900,1080,280,t+2,'RECIPE','','shifty')
def s_bal(g,t,d,A):
    g.grad(0,0,W,H,(130,206,232),(232,246,240)); from cenas1 import cloud
    for k in range(4): cloud(g,(k*400+t*20)%1500-200,260+k*260,1)
    r=lp(150,240,eo(t/1.2)); balloon(g,540,480,r,t); g.text('+31%',540,480+r*.55,r*.42,WHITE,'d'); u=ob((t-A('dollar')+.2)/.4)
    if u>0: 
        with g.at(540,1090,-3,u): g.text('$1.27',0,0,190,(90,64,170),'d',sh=6)
    if t>A('five')-.4: tag(g,560,1290,'$5.40',110,2,(120,90,210),WHITE,ob((t-A('five')+.4)/.4)); g.text('inflation-only price',540,1430,42,INK,'m')
def s_c12(g,t,d,A):
    g.grad(0,0,W,H,(255,226,170),(240,160,90)); rays(g,540,800,WHITE,.18,t); tw=A('twelve')-.3; u=ez((t-tw)/.6)
    can(g,300,1330,520,RED,label='',face='worry',t=t); 
    for k in range(100):
        y=300+k*10.2; dn=ez((t-tw-k*.04)/.4)*150 if k<12 else 0; g.rect(640-dn*1.6,y,330,8.6,(240,120,60) if k<12 else (120,180,124),2)
    g.text('$1',805,860,150,(40,86,50),'d'); 
    if t>tw+.3: 
        with g.at(330,560,-4,ob((t-tw-.3)/.4)): g.text('12¢',0,0,230,RED,'d',sh=8)
    g.text('of every bottler dollar',540,220,56,INK,'d',maxw=940)
def coins(g,x,y,n,u,w=260):
    for j in range(n):
        q=ob(u*3-j*.08)
        if q>0: yy=y-j*42-(1-q)*220; g.oval(x-w/2,yy-20,w,70,mx(GOLD,(0,0,0),.35)); g.oval(x-w/2,yy-30,w,70,GOLD); g.oval(x-w*.37,yy-20,w*.74,50,mx(GOLD,(0,0,0),.15),1,5)
def s_stack(g,t,d,A):
    bg(g,pg((238,232,216),(220,204,176))); t1=A('four')-.4; t2=A('thirteen')-.5
    g.text("BOTTLER'S PROFIT",540,230,72,INK,'d'); g.text('per $1 of sales',540,310,52,DST,'m'); truck(g,540,520,380,t,TEAL,.5,'BOTTLER')
    coins(g,300,1240,4,t-t1); coins(g,780,1240,13,t-t2); g.text('2019',300,1350,80,INK,'d'); g.text('2025',780,1350,80,INK,'d')
    if t>t1+.3: g.text('<4¢',300,990,130,INK,'d')
    if t>t2+.5: g.text('13¢',780,625,150,RED,'d')
def s_stair(g,t,d,A):
    g.grad(0,0,W,H,(255,170,120),(255,226,190)); rays(g,900,200,WHITE,.14,t); tf=A('forty')-.4; L=[12,8,10,5]; cum=0; bx,by=40,1390
    for k,p in enumerate(L):
        tt=.4+k*.55; u=ob((t-tt)/.4); hh=(cum+p)*15; x=70+k*235; h=hh*cl(u,0,1.1)
        if u>0: g.grad(x,1390-h,235,h+60,(212,70,60),(120,30,40)); g.rect(x,1390-h,235,14,CREAM); g.text(f'+{p}%',x+117,1390-h+66,72,WHITE,'d')
        q=ez((t-tt-.1)/.4)
        if q>0: bx,by=lp(bx,x+117,q),lp(by,1390-hh,q)-math.sin(q*math.pi)*60
        cum=(100+cum)*(100+p)/100-100
    barrel(g,bx,by,190,t,'RECIPE','','happy'); g.text('COKE, NORTH AMERICA',540,220,62,INK,'d'); g.text('price + mix, 2022 to 2025',540,290,46,INK,'m')
    if t>tf: 
        with g.at(430,520,-4,ob((t-tf)/.4)): g.text('+40%',0,0,210,RED,'d',sh=8)
    if t>A('same')-.2: pill(g,360,720,'DRINKS SOLD: ~0%',50,INK,GOLD,a=ez((t-A('same')+.2)/.3))
def s_end(g,t,d,A):
    g.grad(0,0,W,H,(34,40,72),(10,12,28)); rays(g,540,800,GOLD,.08,t); im=thumb(); u=ob(t/.45); w=960; h=540
    with g.at(540,640,-2+math.sin(t*1.5)*.8,cl(u,.01,1.05)): g.rect(-w/2-14,-h/2-14,w+28,h+28,WHITE,16); g.img(im,-w/2,-h/2,w,h)
    g.text('FULL VIDEO',540,1050,110,GOLD,'d'); g.text('ON THE CHANNEL',540,1170,84,WHITE,'d'); g.text('EMPIRE MATH',540,270,64,WHITE,'d')
@functools.lru_cache(1)
def thumb(): return skia.Image.open('/home/claude/em5/thumb.jpg')
def s_mini(g,t,d,A):
    bg(g,pstore,.15); t2=A('Twelve')-.2; p1=A('six')-.2; p2=A('seven')-.2; tl=A('look')-.2
    g.rect(0,770,W,40,(246,240,230)); g.rect(0,1390,W,40,(246,240,230)); g.rect(0,240,W,530,(10,10,30),0,.35); g.rect(0,810,W,580,(10,10,30),0,.35)
    for k in range(10): can(g,130+(k%5)*92,768 if k>4 else 610,150,(236,64,70),sh=False)
    for k in range(12): 
        u=ob((t-t2-k*.03)/.3); 
        if u>0: can(g,110+(k%6)*88,1388 if k>5 else 1190,190*cl(u,.01,1.1),RED,sh=False)
    if True: tag(g,825,560,'$6.94',82,3,GOLD,sc=1 if t<.3 else 1); 
    if t>p2: tag(g,850,1130,'$7.68',82,-3,GOLD,sc=ob((t-p2)/.35))
    if t>tl: stamp(g,540,400,'THE DEAL?',90,(t-tl)/.22,GREEN,-5)
    g.text('Walmart.com, October 2026',540,1460,34,INK,'m')
def s_fill(g,t,d,A):
    bg(g,pg((226,240,246),(150,184,204))); t1=A('seven')-.3; t2=A('regular')-.2
    for x,h,tt,oz,c in ((300,430,t1,'7.5 oz',(236,64,70)),(770,620,t2,'12 oz',RED)):
        w=h*.54; can(g,x,1330,h,c,label=''); lv=ez((t-tt)/.8); g.rect(x-w*.4,1330-h*.86,w*.8,h*.78,(40,26,24),12,.9); hh=h*.78*lv; g.rect(x-w*.4,1330-h*.08-hh,w*.8,hh,(120,56,30),12)
        for k in range(12): q=(t*.6+k*.17)%1; g.circ(x-w*.3+(k*37)%int(w*.6),1330-h*.08-q*hh,4+k%3,(235,190,150),.8) if hh>30 else None
        if t>tt: g.text(oz,x,1330-h-90,110,INK,'d',a=ez((t-tt)/.3))
    g.text('LOOK AGAIN',540,300,104,RED,'d',sh=6)
def s_oz(g,t,d,A):
    bg(g,pg((255,232,190),(246,190,120))); t1=A('hundred')-.3; t2=A('seventy-five')-.3; ts=A('seventy-four')-.3; th=A('half')-.3
    g.text('SODA IN THE BOX',540,240,76,INK,'d')
    for x,v,tt,l,c in ((300,144,t1,'12 REGULAR',RED),(780,75,t2,'10 MINI',(236,100,100))):
        u=eo((t-tt)/.9); h=v*6*u; g.rect(x-150,1290-144*6,300,144*6,INK,20,.10); g.rect(x-150,1290-h,300,h,c,20); 
        if t>tt: g.text(f'{v*u:.0f}',x,1290-h+90 if h>200 else 1200,120,WHITE,'d'); g.text('ounces',x,1290-h+170 if h>250 else 1260,46,WHITE,'m')
        g.text(l,x,1350,48,INK,'d')
    if t>ts: 
        with g.at(780,540,3,ob((t-ts)/.4)): g.text('save 74¢',0,0,76,GREEN,'d')
    if t>th: stamp(g,775,720,'HALF THE SODA',42,(t-th)/.22,RED,-4)
def s_per(g,t,d,A):
    g.grad(0,0,W,H,(190,32,42),(90,10,22)); rays(g,540,650,WHITE,.08,t); u=ob((t-A('seventy-five')+.4)/.45)
    can(g,540,1390,560,(236,64,70),label='MINI',face='shifty' ,t=t)
    if u>0:
        with g.at(540,480,-4,u): g.text('+75%',0,0,290,GOLD,'d',sh=12); g.text('PER OUNCE',0,200,96,WHITE,'d')
    if t>A('Those')-.2: pill(g,540,250,'9.3¢ vs 5.3¢ per fl oz',56,INK,WHITE,a=ez((t-A('Those')+.2)/.3))
def s_less(g,t,d,A):
    g.grad(0,0,W,H,(120,214,186),(60,150,140)); person(g,540,1380,900,RED,1,la=20,ra=112+math.sin(t*4)*8,t=t); can(g,862,690,170,(236,64,70),label='',sh=False)
    tn=A('cheaper')-.3
    if t<tn: g.text('LESS SODA?',540,300,110,INK,'d'); g.text('FINE.',540,420,110,INK,'d',a=ez((t-A('fine'))*4))
    else: stamp(g,540,380,'NOT CHEAPER',88,(t-tn)/.22,RED,-5)
def s_nick(g,t,d,A):
    bg(g,pvint); t59=A('1959'); e=ez((t-.8)/max(1,t59-.7)); g.text(str(int(lp(1886,1959,e))),540,370,260,BR,'d')
    with g.at(540,840,t*140): coin(g,0,0,300,'5¢',1,STEEL)
    if t>t59+.3: stamp(g,540,1270,'STILL 5¢',150,(t-t59-.3)/.22,RED,-6)
    else: g.text('ONE COKE',540,1270,90,BR,'d')
def s_law(g,t,d,A):
    g.grad(0,0,W,1240,(120,84,58),(86,56,38)); [g.rect(k*135,0,6,1240,(60,38,26),0,.5) for k in range(9)]; g.grad(0,1240,W,680,(92,54,34),(50,28,20)); pill(g,540,240,'1899',90,BR,CREAM); td=A('dollar')-.4; tn=A('never')-.1; u=ez(t/.8)
    for k in range(2): person(g,lp(-300,210+k*250,u),1370+k*20,620,((40,44,64),(84,60,44))[k],k*2,hat='fedora',tie=GOLD,la=20,ra=35+25*math.sin(t*3+k*2),t=t+k*2,walk=u<1)
    person(g,860,1370,620,(50,60,54),0,hair=(170,160,150),tie=BR,la=18,ra=50+18*math.sin(t*3),t=t,flip=-1)
    if t>td: bill(g,540,520,700*cl(ob((t-td)/.4),.01,1.1),-4+math.sin(t*2)*3)
    stamp(g,540,520,'NEVER COLLECTED',68,(t-tn)/.22,RED,-9)
def s_jug(g,t,d,A):
    bg(g,pvint); printed(g,'syrup',540,690,860,-3+math.sin(t)*.6,(60,100,1160,1420)); tag(g,560,1230,'92¢ / gallon',88,-2,GOLD,sc=ob((t-A('ninety-two')+.3)/.4)) if t>A('ninety-two')-.3 else None; stamp(g,540,560,'FOREVER',140,(t-A('Forever'))/.22,RED,-10)
def s_noex(g,t,d,A):
    bg(g,pvint); tn=A('nothing')-.2; ts=A('selling')-.3; g.text('STORE',270,250,70,BR,'d'); g.text('COCA-COLA',808,250,58,BR,'d'); g.rect(536,200,8,1160,BR,0,.6)
    u=ob((t-A('raised')+.2)/.4) if t>A('raised')-.2 else 0; tag(g,290,460,'10¢' if u else '5¢',104,-3,RED if u else GOLD,WHITE if u else INK,u or 1); person(g,270,1340,620,CREAM,0,hat='cap',la=30,ra=100+20*math.sin(t*5) if u else 20,t=t)
    if u: [coin(g,140+k*130,640-abs(math.sin(t*4+k))*60,46,'¢',1,GOLD) for k in range(3)]
    barrel(g,800,1340,430,t,'COCA-COLA','',face='happy' if t>ts else 'worry')
    if tn<t<ts: stamp(g,800,560,'+ $0',150,(t-tn)/.22,INK,-6)
    if t>ts:
        for k in range(int(cl((t-ts)/1.2)*12)+1): bottle(g,620+(k%4)*120,540+(k//4)*170,150)
        g.text('MORE COKES',800,1420-60,1,BR)
def s_adp(g,t,d,A):
    g.grad(0,0,W,H,(120,56,44),(70,30,28)); printed(g,'ad5c',540,770,1120,-1.5+math.sin(t)*.5); ring(g,708,1035,135,155,(t-A('five')+.2)/.5,GOLD,16); g.text('Coca-Cola ad, c. 1900 (public domain)',540,1430,34,CREAM,'m')
def s_coinp(g,t,d,A):
    bg(g,pvint); tc=A('seven')-.3; tn=A("didn't")-.2
    if t<A('vending')-.5:
        from cenas1 import contract
        contract(g,540,790,760,1000,-2+math.sin(t)*.8,'SYRUP AGREEMENT · 1899',9,seed=5); stamp(g,540,860,'REWRITTEN 1921',80,(t-A('rewritten')-.1)/.22,RED,-7)
        if t>A('nickel')-.3: [coin(g,140+k*160,1390-abs(math.sin(t*4+k))*70,66,'5¢',1,STEEL) for k in range(6)]
    elif t<tc:
        for r_,(y,s) in enumerate(((760,420),(1060,560),(1400,720))):
            for k in range(5): u=ob((t-A('vending')+.5-k*.06-r_*.1)/.35); machine(g,(k*s*.6-t*30)%(5*s*.6)-150,y+(1-u)*200,s*cl(u,.05,1.1),t) if u>0 else None
        pill(g,540,250,'NICKELS ONLY',90,BR,CREAM) if t<A('1953')-.2 else pill(g,540,250,'1953',110,INK,GOLD)
    else: rays(g,540,760,BR,.12,t); coin(g,540,760,380*ob((t-tc)/.4),'7.5¢',math.cos(max(0,.9-(t-tc))*7),(214,170,90)); g.text('A NEW COIN?',540,270,110,BR,'d')
    stamp(g,540,780,'NO.',300,(t-tn)/.22,RED,-12)
def s_vs(g,t,d,A):
    g.poly([(0,0),(W,0),(W,700),(0,1000)],(206,34,42)); g.poly([(0,1000),(W,700),(W,H),(0,H)],(30,80,180)); tf=A('five')-.4
    can(g,300,820,560,RED,8*math.sin(t*2),label='COKE'); can(g,790,1400,560,BLUE,-8*math.sin(t*2),label='PEPSI')
    with g.at(540,850,-8,1.0 if t<.2 else 1+.05*math.sin(t*6)): g.circ(0,0,130,INK); g.text('VS',0,0,140,GOLD,'d')
    if t>tf: 
        u=ob((t-tf)/.4)
        with g.at(790,430,-3,u): g.text('+5%',0,0,190,WHITE,'d',sh=8); g.text('price + mix',0,120,60,WHITE,'m')
        with g.at(290,1210,-3,u): g.text('+5%',0,0,190,WHITE,'d',sh=8); g.text('price',0,120,60,WHITE,'m')
def s_fall(g,t,d,A):
    g.grad(0,0,W/2,H,(206,34,42),(110,12,22)); g.grad(W/2,0,W/2,H,(30,80,180),(8,24,74)); t1=A('one')-.3; t2=A('three')-.3; g.text('HOW MUCH LESS THEY SOLD, 2025',540,240,42,WHITE,'d')
    for x,v,tt,c,n in ((270,1.0,t1,RED,'COKE'),(810,3.5,t2,BLUE,'PEPSI')):
        u=eo((t-tt)/.8); y=560+v*150*u; g.line(x-190,560,x+190,560,WHITE,6,.6); g.rect(x-130,560,260,v*150*u,WHITE,0,.16); can(g,x,y+190,300,c,label=n,sh=False,t=t)
        if t>tt: g.text(f'-{v*u:.1f}%' if v>1 else f'-{v*u:.0f}%',x,440,150 if v<2 else 130,GOLD,'d')
    g.text('all drinks, North America',540,1400,42,WHITE,'m',a=.85)
def s_same(g,t,d,A):
    g.grad(0,0,W,H,(255,204,92),(244,150,60)); person(g,300,1360,760,RED,0,la=20,ra=12,t=t); can(g,447,1115,160,RED,label='',sh=False); pq=ez((t-A('different'))/.5); can(g,985,1385,200,BLUE,math.sin(t*9)*5*pq,label='',sh=False); (g.line(915,1200,1050,1390,RED,20,pq),g.line(1050,1200,915,1390,RED,20,pq)); person(g,800,1360,760,BLUE,1,la=150+math.sin(t*9)*10,ra=20,t=t,flip=1); g.text('SIMILAR MOVE',540,300,88,INK,'d'); g.text('DIFFERENT ANSWER',540,430,70,DRED,'d',a=ez((t-A('different'))*4))
    if t>A('different'): g.hand('fine...',330,590,90,INK,(t-A('different'))/.3); g.hand('nope',760,560,110,DRED,(t-A('different')-.3)/.3)
def quote(g,t,c0,c1,suit,L,who,skin):
    n=who.split(',')[0]
    g.grad(0,0,W,H,c0,c1); [g.poly([(x-40,0),(x+40,0),(x+260,1400),(x-260,1400)],WHITE,.05) for x in (270,810)]; person(g,540,1500,760,suit[0],skin,tie=suit[1],la=30+16*math.sin(t*4),ra=40+18*math.cos(t*4),t=t); g.rect(300,1230,480,300,(110,64,46),14)
    q=min(x[3] for x in L)-.3
    if t<q: g.text(n.upper().replace(' CEO',''),540,420,110,WHITE,'d',maxw=940); g.text('CEO, TO INVESTORS',540,550,64,GOLD,'d')
    else: g.text('“',150,270,260,GOLD,'d')
    0; [g.text(s,540,y,z,WHITE,'d',a=ez((t-tt+.2)/.25),maxw=960) for s,y,z,tt in L]; g.text(who,540,1300,34,CREAM,'m',maxw=450)
def s_q1(g,t,d,A): quote(g,t,(170,26,36),(60,8,16),((30,40,70),RED),[('THE RIGHT',430,150,A('right')),('TO TAKE PRICE',590,110,A('take'))],'Coca-Cola CEO, Oct 27, 2026',2)
def s_q2(g,t,d,A): quote(g,t,(30,80,180),(8,24,74),((24,34,70),BLUE),[('WE DON’T',400,140,A("don't")),('FEEL GOOD',540,140,A('feel')),('about the beverage business',670,60,A('beverage'))],'PepsiCo CEO, Oct 8, 2026',2)
def s_upp(g,t,d,A):
    g.grad(0,0,W,H,(24,70,170),(8,24,74)); u=ez((t-.2)/1.6); [can(g,170+(k%5)*185,1390 if k>4 else 1110,270,BLUE,label='') for k in range(10)]; tag(g,560,lp(760,520,u),'PRICE',130,-4,GOLD); g.arrow([(140,830),(140,600),(140,330)],GOLD,30,u,80); stamp(g,560,300,'UP AGAIN',110,(t-A('again')+.2)/.22,RED,-4)
def s_two(g,t,d,A):
    g.grad(0,0,W,H,(255,224,170),(240,170,100)); rays(g,540,520,WHITE,.2,t); can(g,540,800,480,RED,label='',face='happy',t=t+.3); t1=-1; t2=-1; j1=abs(math.sin(cl((t-A('fills')+.1)/.7)*math.pi*2))*60; j2=abs(math.sin(cl((t-A('owns')+.1)/.7)*math.pi*2))*60
    g.text('WHO KEEPS MORE?',540,200,74,INK,'d')
    if t>t1: truck(g,lp(-300,270,eo((t-t1)/.5)),1330-j1,440,t,TEAL,.4,'BOTTLER'); g.arrow([(400,800),(300,880),(270,1010)],INK,12,(t-t1-.2)/.4,40)
    if t>t2: barrel(g,lp(1400,810,eo((t-t2)/.5)),1330-j2,360,t,'SECRET RECIPE','','shifty'); g.arrow([(680,800),(780,850),(810,930)],INK,12,(t-t2-.2)/.4,40)
def cent(g,x,y,n,u,cols=5,r=44):
    for j in range(n):
        q=ob(u*2.2-j*.06); 
        if q>0: coin(g,x+(j%cols-(cols-1)/2)*r*2.1,y-(j//cols)*r*2.1-(1-q)*160,r,'¢',1,GOLD)
def s_b13(g,t,d,A):
    bg(g,pg((18,84,96),(8,40,50))); tw=A('seventeen')-.3; tt=A('thirteen')-.4; truck(g,540,620,760,t,mx(TEAL,WHITE,.12),1,'BOTTLER')
    tk=A('trucks')-.2; tw0=A('warehouses')-.3
    if t<tk: g.text('COKE’S BIGGEST',540,900,80,WHITE,'d'); g.text('U.S. BOTTLER',540,1010,100,GOLD,'d')
    if tk<t<tw:
        [truck(g,((k*420+t*260)%1500)-200,1000+0*k,330,t,mx(TEAL,WHITE,.3),1,'') for k in range(3)]
        u=ob((t-tw0)/.4)
        if u>0:
            with g.at(540,1380,0,u): g.poly([(-420,-230),(0,-330),(420,-230)],GOLD); g.rect(-420,-230,840,230,DST); [g.rect(-370+k*200,-150,150,150,INK,6) for k in range(4)]; g.text('WAREHOUSE',0,-255,44,INK,'d')
    for k in range(7): 
        u=eo((t-tw-k*.06)/.35); 
        if u>0 and t<tt: person(g,120+k*140+(1-u)*(-900 if k<4 else 900),1340+(k%2)*30,440,[BLUE,GREEN,RED,GOLD][k%4],k%4,hat='cap' if k%2 else None,la=15,ra=20+100*(k%3==0),t=t+k)
    if tw<t<tt: g.text('17,000 WORKERS',540,790,90,WHITE,'d')
    if t>tt: cent(g,540,1330,13,t-tt); g.text('13¢',540,850,260,GOLD,'d',sh=10); g.text('of every $1 it takes in',540,1010,50,WHITE,'m')
def s_c29(g,t,d,A):
    bg(g,pg((196,36,44),(96,10,22))); tt=A('twenty-nine')-.4; tb=A('billion')-.5; tc=A('concentrate')-.6; tw=A('Worldwide')-.2
    if t<tw:
        g.rect(0,1330,W,26,DST)
        for k in range(8): x=(k*200+t*260)%1600-250; can(g,x,1332,240,STEEL if x<470 else RED,label='' if x<470 else 'COLA',sh=False)
        g.rect(500,800,80,250,(110,50,28)) if t>tc else None; g.poly([(470,1040),(610,1040),(560,1090),(520,1090)],DST)
    elif t<tt+.1:
        u=ob((t-tw)/.35); g.circ(540,1080,240*u,(80,160,230)); [g.oval(540-240*u*a,1080-240*u,480*u*a,480*u,WHITE,.5,6) for a in (.35,.75)]; [g.line(540-240*u*c,1080+dy*u,540+240*u*c,1080+dy*u,WHITE,6,.5) for dy,c in ((-110,.88),(0,1),(110,.88))]
    barrel(g,540,720,470,t,'CONCENTRATE','',"shifty")
    if t>tt: g.text('29¢',540,840,230,GOLD,'d',sh=10); cent(g,540,1370,29,t-tt,10,38)
    if t>tb: 
        with g.at(540,1045,-3,ob((t-tb)/.4)): g.rect(-430,-70,860,140,INK,20); g.text('after $5.4B in ads',0,0,76,WHITE,'d')
def s_comp(g,t,d,A):
    g.grad(0,0,W/2,H,(18,84,96),(8,40,50)); g.grad(W/2,0,W/2,H,(196,36,44),(96,10,22)); t2=A('double')-.3; g.text('PROFIT PER $1',540,215,80,WHITE,'d'); g.text('company-wide, 2025',540,290,44,WHITE,'m')
    for x,v,tt in ((270,13,0),(810,29,A('recipe')-.2)): u=eo((t-tt)/.7); h=v*23*u; g.rect(x-130,1130-h,260,h,GOLD,16); g.text(f'{v*u:.0f}¢',x,1130-h-80,120,WHITE,'d') if t>tt else None
    truck(g,270,1370,420,t,TEAL,.4,'BOTTLER'); barrel(g,810,1390,220,t,'RECIPE','','happy'); stamp(g,300,520,'2× +',150,(t-t2)/.22,RED,-6)
def s_empty(g,t,d,A):
    bg(g,pvint); rays(g,540,800,BR,.10,t); bottle(g,540,1330,980,empty=True); te=A('sell')-.2; g.hand('nothing in here',560,300,84,BR,(t-te)/.5); g.arrow([(760,350),(740,560),(590,760)],BR,14,(t-te-.2)/.4,44); tag(g,300,1160,'5¢',130,-8+math.sin(t*3)*3,GOLD)
def s_mach(g,t,d,A):
    bg(g,pvint); machine(g,540,1390,1150,t); q=(t-A('nickel')+.1)/.8; coin(g,lp(140,742,ez(q)),lp(900,770,ez(q)),70,'5¢',math.cos(q*8),STEEL) if q<1.1 else None
    if t>A('only')-.2: pill(g,540,1150,'NICKELS ONLY',84,BR,CREAM)
def s_dime(g,t,d,A):
    bg(g,pvint); td=A('dime')-.3; coin(g,290,620,200,'5¢',1,STEEL); g.arrow([(500,620),(560,590),(620,620)],BR,18,(t-td)/.3,50) if t>td else None; 
    if t>td: coin(g,800,620,200*ob((t-td)/.4),'10¢',1,(226,230,236))
    stamp(g,540,1050,'DOUBLE THE PRICE',66,(t-A('double'))/.22,RED,-5); g.text('NEXT COIN UP',540,300,90,BR,'d')
def s_nine(g,t,d,A):
    bg(g,pvint); te=A('empty')-.2; tn=A('nine')-.5; g.text('8 FULL + 1 EMPTY' if t>te else 'HIDE A BLANK',540,250,84,BR,'d')
    for k in range(9):
        x=270+(k%3)*270; y=690+(k//3)*350; u=ob((t-.3-k*.08)/.3); e=k==4
        if u>0: bottle(g,x,y,320*cl(u,.01,1.1),empty=e and t>te)
    ring(g,540,880,130,195,(t-tn)/.5); stamp(g,540,900,'NOTHING',130,(t-A('nothing'))/.22,RED,-7)
def s_math(g,t,d,A):
    bg(g,pg((250,240,218),(226,200,150))); L=[('9 nickels','45¢',.1),('8 Cokes','÷ 8',.7),('each Coke','5.6¢',A('five')-.2)]
    for k,(a,b,tt) in enumerate(L):
        u=ez((t-tt)/.3); g.text(a,110,400+k*260,66,INK,'m','l',a=u); g.text(b,970,400+k*260,150 if k<2 else 160,INK if k<2 else RED,'d','r',a=u)
    g.rect(110,790,860,8,INK); 
    if t>A('sign')-.6: tag(g,540,1200,'5¢',170,-3,GOLD,sc=ob((t-A('sign')+.6)/.4)); g.hand('sign never changes',330,1400-20,70,BR,(t-A('sign')+.2)/.5)
def s_coin6(g,t,d,A):
    bg(g,pvint); rays(g,540,760,BR,.12,t); tc=A('seven')-.4; coin(g,540,760,380,'7.5¢' if t>tc else '?',math.cos(max(0,.9-(t-tc))*7) if t>tc else math.cos(t*2),(214,170,90)); g.text('A BRAND NEW COIN',540,260,80,BR,'d'); stamp(g,540,780,'NO.',300,(t-A("didn't"))/.22,RED,-12)
