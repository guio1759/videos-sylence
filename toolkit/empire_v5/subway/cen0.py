"""Abertura (c0) e placas de capitulo (stop1..6)"""
from sub import *
W,H=1920,1080
def b_plat(g):
    b_tiles(g,TILE,(200,198,186),54); g.rect(0,0,W,70,FOREST); g.rect(0,70,W,12,SUN); g.rect(0,830,W,14,SUN); g.grad(0,844,W,96,(190,186,174),(150,146,136)); g.rect(0,940,W,140,(34,32,40))
    for k in range(5): x=130+k*415; g.grad(x-34,82,68,762,(16,96,72),(8,58,46),0,True)
def flap(g,x,y,s,z,u=1.,old=None,col=INK,tc=SUN):
    """painel de abas (partidas): troca cada caractere girando"""
    w=z*.86; n=len(s); x0=x-(n-1)*w/2
    for i,ch in enumerate(s):
        q=cl(u*1.6-i*.15); c=ch; sy=1
        if old and q<1: c=old[i] if q<.5 else ch; sy=abs(math.cos(q*math.pi))
        with g.at(x0+i*w,y,0,1,max(sy,.05)):
            g.rect(-w*.46,-z*.72,w*.92,z*1.44,col,z*.1); g.text(c,0,0,z,tc,'bu'); g.rect(-w*.46,-2,w*.92,4,(0,0,0),0,.6)
def knife(g,x,y,h,rot=0):
    with g.at(x,y,rot):
        g.poly([(-h*.09,0),(-h*.09,-h*.62),(h*.09,-h*.62),(h*.09,-h*.05)],STEEL); g.poly([(-h*.09,0),(-h*.09,-h*.62),(-h*.02,-h*.62),(-h*.02,-h*.01)],WHITE,.6); g.rect(-h*.075,-h,h*.15,h*.4,(70,40,30),h*.04); [g.circ(0,-h*(.7+k*.1),h*.018,GOLD) for k in range(3)]
def s_hook(g,t,d,A):
    bg(g,b_plat); tl=A('Last'); ts=A('six')-.25; z=1+.07*ez(t/d)
    with g.at(960,540,0,z):
        g.c.translate(-960,-540)
        flap(g,960,215,'2026',170,(t-tl+.1)/.7,'2008') if t>tl-.1 else flap(g,960,215,'2008',170)
        L=1250; y=640; cu=t-ts; b=1+.012*math.sin(t*3)
        g.glow(960,600,760,(255,236,150),.7)
        if cu<0:
            sub(g,960,y,L*b,310,seed=1); u=eo((t-.55)/1.1); ruler(g,335,790,1250,12,92,u)
            if t<tl: tag(g,1530,430,'$5',170,8+math.sin(t*2.6)*4,SUN,INK,1); 
            f=A('foot',0,2.6)-.15
            if f<t<tl+.2: big(g,'12 INCHES',960,975,96,SUN,(t-f)/.35,sh=6,st=8)
            if t>tl: 
                q=cl((t-tl-.1)/.6); tag(g,1530-200*0,430+900*q*q,'$5',170,8-60*q,SUN,INK); 
                q2=A('five',1,99)-.1 if A('five',1,99)<90 else tl+1.4
                if t>q2: tag(g,1500,430,'$4.99',130,-6+math.sin(t*2.6)*4,BURN,WHITE,ob((t-q2)/.4))
            if ts-.55<t: kq=(t-ts+.55)/.55; knife(g,960,lp(-60,700,kq*kq),620,lp(-20,0,kq))
        else:
            sh=math.sin(t*60)*14*math.exp(-cu*7); s1=eo(cu/.5)
            sub(g,960-24*s1+sh,y,L,310,seed=1,cut=(0,.5)); 
            if cu<1.3: 
                with g.at(1310+cu*640,y-160*cu+1100*cu*cu,cu*85): sub(g,-312,0,L,310,seed=1,cut=(.5,1),sh=False)
            ruler(g,335,790,1250,12,92,.5); g.rect(335+625,780,8,112,RED)
            tag(g,1500,430,'$4.99',130,-6+math.sin(t*2.6)*4,BURN,WHITE); 
            if cu<.5: knife(g,960,700-900*(cu/.5)**2,620)
            r=random.Random(2)
            for k in range(26):
                an=r.uniform(-2.9,-.2); v=r.uniform(300,900); xx=960+math.cos(an)*v*cu; yy=y+math.sin(an)*v*cu+900*cu*cu
                if cu<1.4: g.oval(xx,yy,22,15,[LETT,TOM,CHE,BREAD][k%4])
            if cu>.25: big(g,'6 INCHES',1300,700,120,RED,(cu-.25)/.35,sh=6,st=9,sc=WHITE)
    if t<tl: pass
def s_lights(g,t,d,A):
    bg(g,b_night,False); tn=A('seven')-.2; te=A('two')-.35
    cols=9; rows=3
    n=0; k0=729*ez((t-tn)/2.2) if t<te else 729
    for j in range(rows):
        for i in range(cols):
            idx=(i*7+j*5)%27; off=.7+idx*.17; on=1-ez((t-off)/.18) if idx<22 else 1
            fl=.35*(.5+.5*math.sin(t*50+idx)) if 0<t-off+.35<.35 else 0
            x=70+i*222+(j%2)*40; y=500+j*225; shop(g,x,y,196,max(0,on-fl),seed=j,t=t)
    if t<te:
        g.rect(0,0,W,262,(8,12,30),0,.82*ez((t-tn+.3)/.3))
        if t>tn: big(g,f'-{int(k0)}',620,130,200,(255,96,84),1,sh=8); g.text('U.S. STORES',1240,92,72,WHITE,'bu'); g.text('in one year, 2025',1240,180,56,SUN,'m')
    else:
        q=t-te; g.rect(0,0,W,H,(8,12,30),0,.86*ez(q/.25)); day=int(q/.42)
        big(g,'2 STORES A DAY',960,170,140,SUN,q/.3)
        with g.at(960,560): 
            g.rect(-150,-170,300,330,CREAM,16); g.rect(-150,-170,300,90,RED,16); g.text('DAY',0,-124,54,WHITE,'bu'); g.text(str(day+1),0,38,170,INK,'bu')
            fr=(q%.42)/.42; g.c.save(); g.c.translate(0,-80); g.c.scale(1,max(.02,1-fr)); g.rect(-150,0,300,236*(1 if fr<.98 else 0),(240,232,214),0,1-fr); g.c.restore()
        for s_ in (-1,1):
            on=1-ez(((q%.42)-.1)/.14); shop(g,960+s_*560,860,420,on,t=t,seed=day%3)
        g.text('net, on average',960,960,68,WHITE,'m',a=ez(q*2))
def moneyrain(g,t,n,x0,x1,y0,y1,seed=1,v=420):
    r=random.Random(seed)
    for k in range(n):
        x=r.uniform(x0,x1); p=r.uniform(0,1); y=y0+((t*v/(y1-y0)+p)%1)*(y1-y0); bill(g,x+math.sin(t*2+k)*22,y,110,math.sin(t*3+k)*28)
def s_profit(g,t,d,A):
    bg(g,b_night,False); tm=A('six')-.3; tq=A('So')-.15; gr=ob((t-A('company')+.2)/.7)
    for i in range(8): 
        x=110+i*245
        if 3<=i<=4: continue
        shop(g,x,900,205,0,closed=True,seed=i)
    g.rect(0,896,W,184,(26,28,48)); h=560+120*ez((t-.8)/3)
    g.glow(960,600,720,SUN,.35*cl(gr)); 
    if t>tm-.4: moneyrain(g,t,26,660,1260,-120,1000,4,520)
    hq(g,960,960,h,t,'happy',label='HQ')
    if t<tq:
        if t>tm:
            v=689*eo((t-tm)/1.8); g.rect(0,60,560,330,(8,12,30),0,.0); big(g,f'${v:.0f}M',370,250,170,LIME,(t-tm)/.35); g.text('reported profit, 2025',370,372,48,WHITE,'m')
            big(g,'-729',1560,250,170,(255,96,84),(t-tm-.8)/.35); g.text('U.S. stores, 2025',1560,372,48,WHITE,'m',a=ez((t-tm-.8)/.3))
    else:
        q=t-tq; g.rect(0,0,W,H,(8,10,26),0,.55*ez(q/.3)); 
        th=A('How')-.1; big(g,'STORES: DARK',390,240,86,(255,120,100),q/.35,maxw=600); big(g,'HQ: FINE',1500,240,86,LIME,(q-1.0)/.35)
        if t>th: g.rect(0,0,W,H,(8,10,26),0,.5*ez((t-th)/.2)); big(g,'HOW?',960,560,380,SUN,(t-th)/.35,sh=16)
ST=[(330,720),(790,480),(1250,720),(1640,480)]
def b_map(g):
    g.grad(0,0,W,H,(18,30,58),(10,16,38)); r=random.Random(5)
    for k in range(30): g.rect(k*70,0,2,H,WHITE,0,.04)
    for k in range(18): g.rect(0,k*66,W,2,WHITE,0,.04)
    for c,p in (((92,120,190),[(0,260),(420,260),(700,540),(1920,540)]),((150,90,170),[(200,1080),(200,820),(620,400),(620,0)]),((70,140,130),[(1080,0),(1080,320),(1500,740),(1500,1080)])): g.curve(p,c,16,.28)
def s_board(g,t,d,A):
    bg(g,b_map); tw=[A('invented')-.3,A('paid')-.4,A('killed')-.4]; ta=A('starts')-.2; pts=[(-80,720)]+ST[:1]+ST[1:3]+[(1640,720),(2100,720)]
    P=[(-60,640),(380,640),(620,640),(960,640),(1200,640),(1540,640),(2000,640)]
    if t<ta:
        u=ez(t/.9); g.curve([(-60,760),(2000,760)],WHITE,40,.9,u); g.curve([(-60,760),(2000,760)],SUN,24,1,u)
        X=[400,960,1520]; L=['WHO INVENTED IT','WHO GOT PAID','WHO KILLED IT']
        ks=[(0,-420),(tw[0],400),(tw[1],960),(tw[2],1520),(ta,1560)]; x=-420
        for (a,b),(c,e) in zip(ks,ks[1:]):
            if t>=a: x=lp(b,e,ez((t-a-(c-a)*.25)/max(.1,(c-a)*.75)))
        for i,xx in enumerate(X):
            q=ob((t-tw[i])/.4); station_dot(g,xx,760,30,1 if q>.5 else .1)
            if q>0:
                with g.at(xx,290,0,cl(q,.01,1.1)):
                    g.rect(-245,-190,490,400,(8,14,34),24,.75); 
                    if i==0: apron(g,0,150,300,t=t,ra=100); g.circ(150,-100,46,SUN); g.text('$5',150,-100,46,INK,'bu'); g.glow(150,-100,110,SUN,.4)
                    if i==1:
                        for k in range(3): coin(g,-130+k*130,-30+math.sin(t*4+k)*16,58,'$',math.cos(t*3+k),GOLD)
                        g.text('?',0,120,110,WHITE,'bu')
                    if i==2: person(g,0,170,320,sil=(4,6,16),hat='fedora',t=t); g.glow(0,-60,200,RED,.35)
                g.text(L[i],xx,560,52,WHITE,'bu',a=cl(q),maxw=480)
        subtrain(g,x,745,430,t,1); g.text('THE $5 LINE',960,960,80,SUN,'bu',a=ez(t*2))
    else:
        q=t-ta; bg(g,b_night,False); g.glow(960,600,500,(255,190,90),.25); fl=.55+.45*(math.sin(t*23)>.2)*(math.sin(t*7)>-.5); ts=A('strange')-.4
        z=1+.16*ez(q/4.5)
        with g.at(960,700,0,z):
            g.c.translate(-960,-700); shop(g,960,930,620,.5*fl,t=t); person(g,1420,960,360,(232,120,50),0,t=t,la=20,ra=160 if t>ts else 30)
        if t<ts: big(g,'A FAILING SHOP',960,150,120,WHITE,q/.35)
        else: big(g,'ONE STRANGE DECISION',960,150,110,SUN,(t-ts)/.35); big(g,'?',1420,480,200,SUN,(t-ts-.2)/.35)
def stop(n,name,s2,kind=0):
    def f(g,t,d,A):
        bg(g,b_plat); u=(t-.25)/.45; signplate(g,960,330,1250,name,s2,z=130,u=ob(u) if u>0 else .01,num=str(n))
        x=lp(-900,960,eo((t-.1)/max(.9,d*.62))); 
        if t>d*.8: x+=(t-d*.8)**2*900
        rails(g,985,t,0); g.rect(0,830,W,14,SUN)
        r=random.Random(n)
        for k in range(7): person(g,150+k*280,935,250,[BLUE,TOM,(120,80,160),GOLD,GREEN,BURN,SLATE][(k+n)%7],k%4,t=t+k,la=18,ra=18+(60 if (k+n)%5==0 else 0))
        subtrain(g,x,985,1150,t,1 if t<d*.6 else .2)
        for k in range(6): 
            on=k<n; g.circ(560+k*160,600,20,SUN if on else (150,150,140)); g.circ(560+k*160,600,20,INK,1,5)
            if k<5: g.rect(584+k*160,594,112,12,SUN if k<n-1 else (170,168,158))
    return f
_s4=stop(4,'THE TRAP','WHY NOT FOREVER?')
def stop4(g,t,d,A):
    _s4(g,t,d,A); tp=A('price')-.35; te=A('everything')-.3
    if t>tp:
        q=ez((t-tp)/.3); g.rect(0,0,W,H,(8,24,30),0,.80*q); g.rect(0,900,W,10,SUN,0,q)
        tag(g,420,800,'$5',170,0,SUN,INK,cl(ob((t-tp)/.4),.01,1.1)); g.line(420,930,420,1010,STEEL,16,q); g.circ(420,640,22,RED,q); g.text('STOOD STILL',420,560,64,WHITE,'bu',a=q)
        for k,(n,c) in enumerate((('FOOD',BURN),('PAY',(90,150,220)),('RENT',(230,90,90)))):
            u=ez((t-te-k*.12)/1.7); x=930+k*350; y=lp(800,250+k*50,u); g.rect(x-70,y+60,140,max(0,840-y),c,0,.45*q); g.arrow([(x,y-170),(x,y-120)],c,1,0,1)
            with g.at(x,y,0,1): g.rect(-150,-62,300,124,c,18,q); g.text(n,0,0,72,WHITE,'bu',a=q)
            if u>.15: g.poly([(x,y-140),(x-46,y-84),(x+46,y-84)],c,u)
s_stop1=stop(1,'BRIDGEPORT','CONNECTICUT, 1965'); s_stop2=stop(2,'EVERYWHERE','THE STORE MACHINE'); s_stop3=stop(3,'MIAMI','AROUND 2004'); s_stop4=stop4; s_stop5=stop(5,'LIGHTS OUT','THE BIGGER PROBLEM'); s_stop6=stop(6,'END OF THE LINE','BACK TO THAT PROFIT')
