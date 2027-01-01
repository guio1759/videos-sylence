"""Atores do episodio Subway/$5 footlong: sanduiche, metro, estacoes, fachada, cozinha. Nenhuma marca real: letreiro generico 'SUBS'."""
from act import *
import act
BREAD=(226,166,92);CRUST=(176,108,48);LETT=(120,190,80);LET2=(84,150,56);TOM=(222,64,48);MEAT=(214,120,112);MEAT2=(170,74,74);CHE=(255,206,74)
FOREST=(12,84,62);DFOR=(6,44,38);LIME=(196,226,90);SUN=(255,204,60);NIGHT=(10,16,38);TILE=(238,236,224);SLATE=(52,62,78)
BURN=(226,92,44)
act._tf['bu']=skia.Typeface.MakeFromFile(FA+'v3/Bungee-Regular.ttf')  # letra de estacao/letreiro
def sub(g,x,y,L,h=None,rot=0,seed=1,cut=(0,1),face=None,t=0,wrap=False,sh=True,sc=1.):
    """sanduiche visto de lado; x,y = centro, L = comprimento INTEIRO, cut=(a,b) fatia visivel 0..1 (o pedaco fica no lugar)"""
    h=h or L*.24; r=random.Random(seed)
    with g.at(x,y,rot,sc):
        a,b=-L/2+L*cut[0],-L/2+L*cut[1]
        if sh: g.oval(a-h*.1,h*.40,(b-a)+h*.2,h*.26,(0,0,0),.24)
        g.c.save(); g.c.clipRect(skia.Rect.MakeLTRB(a,-h*2,b,h*2),True)
        g.grad(-L/2,h*.08,L,h*.42,BREAD,CRUST,h*.2)                                   # pao de baixo
        g.rect(-L/2+h*.12,h*.12,L-h*.24,h*.07,(250,226,170),h*.03)
        n=max(4,int(L/(h*.34)))
        for k in range(n):  # carne em ondas
            xx=-L/2+h*.1+k*(L-h*.2)/n; g.oval(xx-h*.03,h*.0,(L/n)*1.3,h*.2,MEAT if k%2 else MEAT2)
        m=max(3,int(L/(h*.8)))
        for k in range(m):  # queijo em triangulos
            xx=-L/2+h*.12+k*(L-h*.24)/m; w=(L-h*.24)/m; g.poly([(xx,-h*.02),(xx+w,-h*.02),(xx+w*.5,h*.17)],CHE); 
        g.rect(-L/2+h*.1,-h*.06,L-h*.2,h*.08,CHE,h*.03)
        for k in range(m+1):
            xx=-L/2+h*.2+k*(L-h*.4)/(m+.001); g.oval(xx-h*.02,-h*.17,min(L/m,h*.9)*.8,h*.17,TOM); g.oval(xx+h*.06,-h*.14,min(L/m,h*.9)*.5,h*.08,(244,120,96))
        q=skia.Path(); q.moveTo(-L/2+h*.05,-h*.1)
        nn=max(8,int(L/(h*.2)))
        for k in range(nn): 
            x1=-L/2+h*.05+(k+1)*(L-h*.1)/nn; q.quadTo(x1-(L/nn)*.5,-h*.1+h*(.12+.08*r.random()),x1,-h*.12)
        q.lineTo(L/2-h*.05,-h*.27); q.lineTo(-L/2+h*.05,-h*.27); q.close(); g.c.drawPath(q,g.p(LETT)); 
        for k in range(nn): g.line(-L/2+h*.1+k*(L-h*.2)/nn,-h*.23,-L/2+h*.16+k*(L-h*.2)/nn,-h*.12,LET2,h*.02)
        q=skia.Path(); q.moveTo(-L/2,-h*.22); q.cubicTo(-L/2,-h*.72,-L/2+h*.3,-h*.8,-L/2+h*.6,-h*.8); q.lineTo(L/2-h*.6,-h*.8); q.cubicTo(L/2-h*.3,-h*.8,L/2,-h*.72,L/2,-h*.22); q.close()
        g.c.drawPath(q,g.p(BREAD,1,sh=skia.GradientShader.MakeLinear([skia.Point(0,-h*.8),skia.Point(0,-h*.2)],[C((246,198,120)),C(CRUST)])))
        for k in range(max(2,int(L/(h*1.1)))):  # cortes do pao
            xx=-L/2+h*.7+k*h*1.1
            if xx<L/2-h*.6: g.curve([(xx,-h*.66),(xx+h*.14,-h*.58),(xx+h*.34,-h*.5)],(250,220,160),h*.05,.9)
        for k in range(int(L/h*9)): g.oval(r.uniform(-L/2+h*.35,L/2-h*.35),-h*r.uniform(.45,.76),h*.045,h*.025,(255,240,200),.9)
        g.rect(-L/2+h*.5,-h*.755,L-h*1.0,h*.045,WHITE,h*.02,.32)
        g.c.restore()
        if cut[1]<1: g.rect(b-h*.03,-h*.72,h*.05,h*1.12,(250,232,190),h*.02,.9)
        if cut[0]>0: g.rect(a-h*.02,-h*.72,h*.05,h*1.12,(250,232,190),h*.02,.9)
        if wrap:
            g.poly([(-L/2-h*.12,h*.5),(-L/2+h*.06,-h*.2),(-L*.05,-h*.02),(-L*.05+h*.2,h*.54)],(250,248,240)); 
            for k in range(6): g.line(-L/2+k*L*.075,h*.42,-L/2+k*L*.075+h*.2,h*.1,FOREST,h*.03,.6)
        if face: eyes(g,(a+b)/2,-h*.52,h*.1,face,t)
def ruler(g,x,y,L,n=12,h=70,u=1.,col=SUN,lab=True):
    """regua em polegadas; x = ponta esquerda, y = topo"""
    w=L*cl(u); g.rect(x+6,y+8,w,h,(0,0,0),6,.25); g.rect(x,y,w,h,col,6)
    for k in range(n*2+1):
        xx=x+L*k/(n*2)
        if xx<=x+w+1: g.line(xx,y,xx,y+h*(.5 if k%2==0 else .28),INK,4 if k%2==0 else 2.5)
        if lab and k%2==0 and 0<k<n*2 and xx<=x+w: g.text(str(k//2),xx,y+h*.74,h*.34,INK,'b')
def subtrain(g,x,y,L,t=0,v=1.,lit=1.):
    """o fio condutor: um metro em forma de sanduiche; x,y = centro dos trilhos sob o trem"""
    h=L*.2; b=math.sin(t*19)*h*.012*v
    for k in range(6):
        wx=x-L*.4+k*L*.16; g.circ(wx,y-h*.12,h*.12,(30,32,42)); 
        with g.at(wx,y-h*.12,(t*420*v)%360): g.circ(0,0,h*.055,STEEL); g.line(-h*.05,0,h*.05,0,DST,h*.015)
    sub(g,x,y-h*.72+b,L,h*1.05,sh=False,seed=4)
    for k in range(6):  # janelas no pao
        wx=x-L*.37+k*L*.135; g.rect(wx,y-h*1.36+b,L*.095,h*.3,(40,54,70),h*.05); g.grad(wx+4,y-h*1.36+b+4,L*.095-8,h*.3-8,mx((60,70,90),(255,240,180),lit),mx((40,50,66),(255,214,120),lit),h*.04)
    g.circ(x+L*.475,y-h*.62+b,h*.07,(255,250,210)); 
    if lit>.3:
        X=x+L*.48; g.poly([(X,y-h*.7+b),(X+L*.6,y-h*1.2+b),(X+L*.6,y+b),(X,y-h*.54+b)],(255,244,190),.16*lit)
def rails(g,y,t=0,v=0.):
    g.rect(0,y,g.W,g.H-y,(34,32,40)); o=(t*v)%120
    for k in range(-1,int(g.W/120)+2): g.rect(k*120-o,y+14,64,26,(92,70,56),4)
    g.rect(0,y,g.W,14,(170,178,190)); g.rect(0,y+10,g.W,5,(90,96,110))
@functools.lru_cache(6)
def _tiles(W,H,base,line,s):
    sf=skia.Surface(W,H); g=G(sf.getCanvas(),W,H); g.rect(0,0,W,H,line); r=random.Random(3)
    for j in range(int(H/s)+2):
        for i in range(-1,int(W/(s*2))+2): c=mx(base,WHITE if r.random()>.5 else (0,0,0),r.random()*.07); g.rect(i*s*2+(j%2)*s+2,j*s+2,s*2-4,s-4,c,4); g.rect(i*s*2+(j%2)*s+8,j*s+6,s*2-18,3,WHITE,1,.25)
    return sf.makeImageSnapshot()
def b_tiles(g,base=TILE,line=(196,194,182),s=46,dim=0.):
    g.c.drawImage(_tiles(g.W,g.H,base,line,s),0,0)
    if dim: g.rect(0,0,g.W,g.H,(8,12,30),0,dim)
def signplate(g,x,y,w,s,sub2=None,col=FOREST,z=None,u=1.,num=None):
    """placa esmaltada de estacao com letras Bungee"""
    h=w*.2 if not sub2 else w*.27; z=z or w*.1
    with g.at(x,y,0,1,cl(u,.01,1.1)):
        g.rect(-w/2+8,-h/2+12,w,h,(0,0,0),16,.35); g.rect(-w/2,-h/2,w,h,CREAM,16); g.rect(-w/2+9,-h/2+9,w-18,h-18,col,11)
        x0=0
        if num: g.circ(-w/2+h*.52,0,h*.3,SUN); g.text(num,-w/2+h*.52,0,h*.3,INK,'bu'); x0=h*.34
        mw=w*.86-(h*.75 if num else 0)
        g.text(s,x0,-h*.12 if sub2 else 0,z,WHITE,'bu',maxw=mw)
        if sub2: g.text(sub2,x0,h*.27,z*.42,SUN,'b',maxw=mw)
        for a in (-1,1):
            for b in (-1,1): g.circ(a*(w/2-22),b*(h/2-22),5,STEEL)
def shop(g,x,y,w,on=1.,name='SUBS',col=FOREST,t=0,closed=False,door=True,aw=SUN,seed=0):
    """fachada generica; x = centro, y = chao; on = 0..1 luz"""
    h=w*.82; dk=1-on
    def S(c): return mx(c,(22,26,44),.72*dk)
    g.rect(x-w/2,y-h,w,h,S((222,206,180)),w*.02); g.grad(x-w/2,y-h,w,h*.25,S(col),S(mx(col,(0,0,0),.25)),w*.02)
    if on>.3: g.glow(x,y-h*.87,w*.5,LIME,.22*on)
    g.text(name,x,y-h*.87,w*.15,mx((70,78,96),(255,244,190),on),'bu',maxw=w*.86)
    g.grad(x-w*.44,y-h*.56,w*.54,h*.42,mx((26,32,52),(255,236,170),on),mx((20,24,42),(255,206,120),on),w*.01); g.rect(x-w*.44,y-h*.56,w*.54,h*.42,S((90,70,56)),w*.01,1,w*.016)
    if on>.25: sub(g,x-w*.17,y-h*.27,w*.36,sh=False,seed=seed+2) 
    if door: g.rect(x+w*.17,y-h*.6,w*.25,h*.6,S((90,70,56)),w*.01); g.grad(x+w*.195,y-h*.56,w*.2,h*.5,mx((26,32,52),(255,230,160),on),mx((20,24,42),(250,200,120),on),w*.008); g.circ(x+w*.215,y-h*.28,w*.012,S(GOLD))
    n=8
    for k in range(n):
        xx=x-w/2+k*w/n; g.poly([(xx,y-h*.74),(xx+w/n,y-h*.74),(xx+w/n,y-h*.62),(xx+w/n*.5,y-h*.585),(xx,y-h*.62)],S(aw if k%2 else CREAM))
    if closed:
        with g.at(x-w*.17,y-h*.34,-8): g.rect(-w*.2,-w*.065,w*.4,w*.13,CREAM,6); g.rect(-w*.2,-w*.065,w*.4,w*.13,RED,6,1,w*.012); g.text('CLOSED',0,0,w*.075,RED,'d')
def hq(g,x,y,h,t=0,face=None,on=1.,label='HQ',grow=0):
    """predio da matriz; y = chao"""
    w=h*.55; g.grad(x-w/2,y-h,w,h,(70,92,122),(36,48,74),h*.015); g.rect(x-w*.56,y-h*1.03,w*1.12,h*.05,(30,40,62),6); r=random.Random(5)
    for j in range(7):
        for i in range(4):
            if face and j in(1,2): continue
            c=(255,226,140) if r.random()<.75*on else (52,66,94); g.rect(x-w*.4+i*w*.21,y-h*.92+j*h*.115,w*.15,h*.07,c,3)
    g.rect(x-w*.12,y-h*.12,w*.24,h*.12,(24,30,48),4); g.rect(x-w*.34,y-h*1.17,w*.68,h*.13,FOREST,8); g.text(label,x,y-h*1.105,h*.09,WHITE,'bu',maxw=w*.6)
    if face: eyes(g,x,y-h*.76,h*.05,face,t)
def apron(g,x,y,h,**k):
    """dono de loja: pessoa com avental e viseira"""
    kw=dict(body=(236,232,220),skin=2,la=18,ra=18,t=0); kw.update(k); person(g,x,y,h,**kw); f=kw.get('flip',1)
    with g.at(x,y):
        br=math.sin(kw['t']*2.1+x)*h*.004
        g.rect(-h*.1,-h*.7+br,h*.2,h*.36,FOREST,h*.03); g.rect(-h*.05,-h*.52+br,h*.1,h*.07,DFOR,h*.01); g.rect(-h*.088,-h*.985+br,h*.176,h*.05,FOREST,h*.02); g.rect(0 if f>0 else -h*.13,-h*.945+br,h*.13,h*.022,DFOR,h*.01)
def b_night(g,moon=True):
    W,H=g.W,g.H; g.grad(0,0,W,H,(12,18,48),(48,44,92)); r=random.Random(7)
    for _ in range(150): g.circ(r.uniform(0,W),r.uniform(0,H*.6),r.uniform(1,2.6),WHITE,r.uniform(.3,.9))
    if moon: g.circ(W*.84,H*.16,62,(255,246,214)); g.circ(W*.84+24,H*.16-14,54,(16,22,54))
    for k in range(int(W/90)+1): hh=r.uniform(.12,.34)*H; g.rect(k*90-10,H*.78-hh,84,hh+H*.25,(24,26,60)); [g.rect(k*90+8+i*24,H*.78-hh+18+j*34,11,15,(255,220,130),2,.55) for i in range(3) for j in range(int(hh/34)) if r.random()<.35]
    g.grad(0,H*.78,W,H*.22,(44,46,70),(20,22,40))
def b_kitchen(g):
    W,H=g.W,g.H; b_tiles(g,(232,240,232),(190,206,196),52); y=H*.72
    g.grad(0,y,W,H-y,(206,212,216),(120,128,140)); g.rect(0,y,W,18,WHITE,0,.7); g.rect(0,H*.13,W,16,(120,128,140))
    r=random.Random(3)
    for k in range(int(W/150)+1): g.rect(k*150+20,H*.13-86,100,86,[TOM,LETT,CHE,(180,120,70)][k%4],10); g.rect(k*150+12,H*.13-94,116,16,(120,128,140),5)
def b_diag(g,a=(255,214,94),b=(255,196,64)):
    g.rect(0,0,g.W,g.H,a)
    for k in range(-12,30): g.poly([(k*150,0),(k*150+75,0),(k*150+75-g.H*.5,g.H),(k*150-g.H*.5,g.H)],b)
def mapline(g,pts,col,w=22,u=1.,a=1.): g.curve(pts,WHITE,w+12,.9*a,u); g.curve(pts,col,w,a,u)
def station_dot(g,x,y,r=20,on=1.,col=WHITE): g.circ(x,y,r+7,INK if on>.5 else (60,64,86)); g.circ(x,y,r,mx((44,48,70),col,on))
def big(g,s,x,y,z,col=WHITE,u=1.,f='bu',sh=8,rot=0,maxw=None,sc=INK,st=0):
    if u<=0: return
    with g.at(x,y,rot,cl(ob(u),.01,1.2)): g.text(s,0,0,z,col,f,sh=sh,maxw=maxw,st=st,sc=sc)
