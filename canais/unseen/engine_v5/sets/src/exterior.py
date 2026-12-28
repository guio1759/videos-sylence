import sys;sys.path.insert(0,'py');from kit import *;from props_helpers import *
pi=np.pi;K=Kit();A=K.add
OLD='wood|c9bba8||0|1.1||.9';PW='paint|e9e6dc|.75|0|1||.9';HULL='paint|2f3a40|.7|0|1||1.1';HULLW='paint|d8d4c6|.7|0|1||1.1';SPAR='wood|c49a68||0|.8||.9'
# ---- flagpole 12.2 m, stone cairn at the foot, cleat; halyard drawn in JS
A('flagpole',[rod(np.c_[.02*np.sin(np.linspace(0,5,30)),np.linspace(-.3,12.2,30),.015*np.sin(np.linspace(1,6,30))],[.085,.075,.062,.045,.032],OLD,14,noise=.03),lump(.06,OLD,2,0,t=(0,12.22,0),k=(1,.55,1)),rod([[.07,1.15,-.05],[.09,1.15,0],[.07,1.15,.05]],.012,DARK,7),seg((.0,4.1,0),(.0,4.4,0),.071,ROPE,12,8)]+[lump(.16+.08*R.rand(),'rock|a9a59c|.95|0|1||.7',2,.22,1.8,seed=i,t=(.30*np.cos(i*.9)*(1+.15*(i%3)),.05,.30*np.sin(i*.9)*(1+.15*(i%3))),k=(1.1,.75,1)) for i in range(13)]+[lump(.13,'rock|b5b0a4|.95|0|1||.7',2,.22,1.8,seed=i+40,t=(.16*np.cos(i*1.7),.20,.16*np.sin(i*1.7))) for i in range(5)],.4,floor=0)
# ---- lookout platform on four poles, ladder on the sea side (+z), origin ground centre
def platform():
    o=[];H=2.75;w,d=1.05,.85
    for sx in(-1,1):
        for sz in(-1,1):o.append(seg((sx*(w+.12),-.1,sz*(d+.12)),(sx*w,H+(.55 if sz<0 else .30),sz*d),[.065,.05],OLD,11,12,.02,.06));o.append(seg((sx*(w+.02),H-.10,sz*d),(sx*w,H-.02,sz*d),.075,ROPE,12,5))
    for sz in(-1,1):o.append(seg((-w-.2,H-.06,sz*d),(w+.2,H-.06,sz*d),.05,OLD,10,8,.01,.05))
    for i in range(11):o.append(box(.205,.028,2*d+.34+.12*R.rand(),PLANK,(-w-.0+i*.212,H+.012,.04*(R.rand()-.5)),eu(0,(R.rand()-.5)*.03),bev=.005,wob=.003,sub=4))
    for sx in(-1,1):o.append(seg((sx*(w+.10),.25,-d-.08),(sx*(w+.02),H-.3,d),.034,OLD,9,8,.012,.06))
    o.append(seg((-w-.1,.4,-d-.09),(w+.02,H-.4,-d-.02),.034,OLD,9,8,.012,.06));o.append(seg((-w-.04,H+.50,-d),(w+.04,H+.50,-d),.030,OLD,9,8,.012,.05))
    for s in(-1,1):o.append(seg((s*.23,-.05,d+.80),(s*.20,H+.42,d+.16),[.036,.030],OLD,9,10,.01,.05))
    for i in range(9):y=.24+i*.295;t=y/(H+.45);z=d+.80-.64*t;o.append(seg((-.29,y,z),(.29,y+.01*(i%2),z),.021,OLD,8,4,.004,.06));o+=[ring(.035,.006,ROPE,(s*(.23-.03*t),y,z),'x',9,4) for s in(-1,1)]
    return o
PL=platform();ix=[[0,1],[2,3],[4,5],[6,7],[8],[9]]+[[10+i] for i in range(11)]
rest=list(range(21,len(PL)));ix+=[rest[:2],rest[2:4]]+[rest[4+i:4+i+9] for i in range(0,len(rest)-4,9)]
for q in PL:orient(q);split_smooth(q,42)
for k,I in enumerate(ix):A('platform.s%02d'%k,[PL[i] for i in I if i<len(PL)],.6,24,0,extra=[q for j,q in enumerate(PL) if j not in I])
# ---- clinker landing boat (dory) 4.6 m, bow +z, origin at the waterline midships
def dory(n='landing_boat'):
    L=4.6;o=[];S=7
    def sec(u):
        q=2*u-1;bow=np.clip(q,0,1);st=np.clip(-q,0,1);w=.80*(1-bow**2.4)*(1-.32*st**2.2);d=.42*(1-.10*bow**2)*(1-.12*st**2);sh=.30+.26*bow**2.2+.12*st**2;return w,d,sh
    def strake(k):
        def f(u,v):
            w,d,sh=sec(u);t=(k+v*1.12)/S;a=np.clip(t,0,1)*pi/2;x=(w*np.sin(a)**.72+.020*(1-v))*1;y=-d*np.cos(a)**.85+(sh)*np.clip(t,0,1.02)**2.2;return np.stack([x,y,(u-.5)*L+.25*np.clip(2*u-1,0,1)**3*np.clip(t,0,1)],-1)
        return f
    for k in range(S):
        c=HULLW if k<S-1 else 'paint|7a3a2c|.7|0|1||1.1';a=sheet(strake(k),36,4,c,two=.016);b=a.copy().m(None,k=(-1,1,1));b.F=b.F[:,::-1];b.closed=1;o+=[a,b]
    for s in(-1,1):o.append(rod(strake(S-1)(np.linspace(.0,1,40),np.full(40,.95))*[s,1,1]+[0,.012,0],.022,DARK,8))
    w,d,sh=sec(np.array(0.));V=[[-w*1.02,sh],[-w*.95,-.05],[-w*.55,-.30],[0,-.37],[w*.55,-.30],[w*.95,-.05],[w*1.02,sh]];o.append(extr(V,.035,HULLW,.004,None,(0,0,-L/2+.02)));o.append(rod([[0,-.40,-L/2],[0,-.44,0],[0,-.38,L*.38],[0,-.12,L*.50],[0,.62,L*.555]],[.03,.03,.035,.035,.035],DARK,8))
    for z,ww in((-1.45,.66),(-.35,.78),(.85,.70)):o.append(box(ww*2-.03,.030,.24,PLANK,(0,.10,z),bev=.005,sub=4))
    for i in range(13):
        u=.06+i*.068;w,d,sh=sec(np.array(u));t=np.linspace(-1,1,17);a=np.abs(t)*pi/2;P=np.c_[np.sign(t)*(w*np.sin(a)**.72)*.965,-d*np.cos(a)**.85+sh*np.abs(t)**2.2+.018,np.full(17,(u-.5)*L)];o.append(rod(P,.013,SPAR,6))
    for i in range(4):o.append(box(.15,.016,2.9,PLANK,((i-1.5)*.165,-.335,-.15),bev=.004,sub=3))
    for s in(-1,1):o+=[rod([[s*.34,.14,-1.6],[s*.40,.17,0],[s*.38,.20,1.35]],.021,SPAR,8),box(.12,.012,.52,SPAR,(s*.33,.13,-1.75),bev=.004)]
    o+=[ring(.10+.012*i,.012,ROPE,(.0,.13+.006*i,1.45),n=20) for i in range(4)];return o
A('landing_boat',dory(),.5)
A('oar',[rod([[0,0,-.9],[0,0,0],[0,0,1.1]],.019,SPAR,8),box(.13,.013,.55,SPAR,(0,0,1.35),bev=.005)],.1)
# ---- two-masted auxiliary schooner, 21 m, bow +z, origin at the waterline
def schooner():
    L=21.;o=[]
    def sec(u):
        q=2*u-1;b=np.clip(q,0,1);s=np.clip(-q,0,1);w=2.75*(1-b**2.5)*(1-.30*s**2.8);sh=1.15+1.05*b**2.2+.55*s**2.2;return w,sh
    def hull(m0,m1,col,nm):
        def f(u,v):
            w,sh=sec(u);t=m0+(m1-m0)*v;a=t*2-1;y=np.where(t<.45,-1.3+t/.45*1.3,(t-.45)/.55*sh);k=np.clip(t/.62,0,1);x=w*np.sin(k*pi/2)**.62*(1+.03*(t>.62)*(t-.62));z=(u-.5)*L+np.clip(2*u-1,0,1)**4*(1.5*t);return np.stack([x,y,z],-1)
        a=sheet(f,52,10,col);b=a.copy().m(None,k=(-1,1,1));b.F=b.F[:,::-1];return[a,b]
    H=hull(0,.47,'paint|6d2f28|.8|0|1||1.4',0)+hull(.47,.90,HULL,1)+hull(.90,1.0,HULLW,2)
    for i,p in enumerate(H):p.orient=1
    for p in H:
        c=p.P.mean(0);n=np.cross(p.P[p.F[:,1]]-p.P[p.F[:,0]],p.P[p.F[:,2]]-p.P[p.F[:,0]]).sum(0)
        if n[0]*c[0]<0:p.F=p.F[:,::-1]
        p.keep=1;q=p.copy();q.F=q.F[:,::-1];q.keep=1;o+=[p,q]
    dk=lambda u,v:np.stack([(v-.5)*2*sec(u)[0]*.99,sec(u)[1]*.80,(u-.5)*L],-1);o.append(sheet(dk,40,9,'plank|c2ae92||0|1||1.4'))
    w,sh=sec(np.array(0.));o.append(extr([[-w,sh],[-w*.98,.4],[-w*.7,-.2],[w*.7,-.2],[w*.98,.4],[w,sh]],.06,HULL,.01,None,(0,0,-L/2)))
    for s in(-1,1):u=np.linspace(0,1,50);W_,S_=sec(u);o.append(rod(np.c_[s*W_*1.015,S_+.03,(u-.5)*L+np.clip(2*u-1,0,1)**4*1.5],.07,'paint|7a4a30|.7|0|.6||1',8))
    o+=[box(2.6,1.35,3.3,'paint|e4dfcf|.7|0|1||1.1',(0,1.85,-6.3),bev=.03,sub=4),box(2.9,.10,3.6,'paint|3c4a4a|.7|0|.6||1',(0,2.57,-6.3),bev=.03),box(1.9,.7,2.2,'paint|e4dfcf|.7|0|1||1.1',(0,1.45,1.0),bev=.03),box(2.1,.08,2.4,'paint|3c4a4a|.7|0|.6||1',(0,1.84,1.0),bev=.02),box(1.5,.42,1.6,'plank|a58e70||0|1||1.2',(0,1.25,4.9),bev=.03)]
    for s in(-1,1):
        for z in(-7.2,-6.3,-5.4):o.append(box(.04,.42,.50,'plate|26343c|.15|.3|.1||1',(s*1.30,2.05,z),bev=.01));o.append(box(.05,.52,.60,'paint|f0ecdf|.7|0|.4||1',(s*1.285,2.05,z),bev=.01))
    for x in(-.6,.6):o.append(box(.5,.42,.04,'plate|26343c|.15|.3|.1||1',(x,2.05,-4.64),bev=.01))
    o.append(rod([[.7,2.5,-6.9],[.7,3.6,-6.95]],.13,IRON,12))
    M=[(3.9,14.2),(-3.1,15.0)]
    for z,h in M:o+=[rod([[0,.6,z],[0,h*.6,z-.12],[0,h,z-.30]],[.16,.14,.07],SPAR,12),ring(.20,.05,IRON,(0,h*.72,z-.17),n=14)]
    # bowsprit, booms, gaffs, furled sails with ties
    o.append(rod([[0,1.95,9.3],[0,2.65,12.4],[0,3.0,14.0]],[.15,.12,.07],SPAR,10));SA='weave|d9ccaf|.95|0|1||.5'
    for (z0,y0,L_,yg) in((3.7,2.7,5.6,1.0),(-3.3,3.2,8.6,1.05)):
        o.append(rod([[0,y0,z0],[0,y0+.10,z0-L_]],[.10,.075],SPAR,9));o.append(rod([[0,y0+.62,z0],[0,y0+.78,z0-L_*.86]],[.08,.06],SPAR,9));u=np.linspace(0,1,30);o.append(rod(np.c_[.05*np.sin(u*20),y0+.34+.10*u+.03*np.sin(u*31),z0-.15-u*L_*.88],[.20,.27,.24,.26,.20,.10],SA,12,noise=.10));o+=[ring(.27,.018,ROPE,(0,y0+.36+.1*q,z0-.2-q*L_*.85),'z',12,4) for q in np.linspace(.05,.93,9)]
    u=np.linspace(0,1,20);o.append(rod(np.c_[.03*np.sin(u*15),2.55+.75*u*0+(2.62-1.95)*u*.8,9.6+u*3.0],[.10,.17,.15,.08],SA,10,noise=.1))
    rg=lambda a,b,r=.014:o.append(seg(a,b,r,'weave|4a4238|.95|0|0||.3',4,3))
    for z,h in M:
        for s in(-1,1):
            for d in(-.75,0,.75):W_,S_=sec(np.array((z+d-.4)/L+.5));rg((s*W_*1.0,S_,z+d-.4),(0,h*.72,z-.17),.018)
            for i in range(9):
                t=.10+i*.085;W_,S_=sec(np.array((z-.4)/L+.5));p=lambda d:np.array([s*W_*(1-t),S_+(h*.72-S_)*t,(z+d-.4)*(1-t)+(z-.17)*t]);rg(p(-.75),p(.75),.008)
    rg((0,14.0,3.62),(0,3.0,14.0));rg((0,10.2,3.7),(0,2.75,12.9));rg((0,10.2,3.7),(0,2.3,10.9));rg((0,14.9,-3.4),(0,14.0,3.62));rg((0,15.,-3.4),(0,2.0,-10.4));rg((0,3.3,-11.9),(0,14.6,-3.4),.01);rg((0,2.75,-1.9),(0,14.0,3.6),.01)
    for s in(-1,1):o.append(box(.9,.5,2.6,HULLW,(s*2.25,1.75,-1.2),bev=.18))
    o+=[lathe([[0,0],[.22,0],[.25,.3],[.22,.62],[0,.62]],DARK,14).m(None,(x,1.0,z)) for x,z in((1.4,7.0),(-1.3,6.6),(1.6,-3.2))];o+=[box(.8,.6,.7,PLANK,(x,1.3,z),eu(0,a)) for x,z,a in((-1.5,2.9,.2),(1.5,3.2,-.3),(-1.6,-3.6,.1))]
    return o
A('schooner',schooner(),1.6,24)
# ---- snow blocks for the house round the main tent (local to that tent, door +z)
def house():
    W,L=4.0,5.0;o=[];r=np.random.RandomState(5);SN='snow|f4f8ff|.9|0|1|0|.8'
    def blk(c,l,h,t,yaw,tilt=0):
        p=box(l-.018,h-.015,t,SN,bev=.045,sub=5,grain=0);p.P+=.014*n3(p.P+r.rand(3)*9,3.2,int(r.randint(99)))[:,None]*np.sign(p.P);return p.m(eu(tilt*np.cos(0),yaw,0)@eu(0,0,(r.rand()-.5)*.05),c)
    def wall(a,b,rows,t=.34,lean=.05,y0=0):
        a,b=np.array(a),np.array(b);D=b-a;Ln=np.hypot(*D);yaw=np.arctan2(-D[1],D[0]);nx=np.array([-D[1],D[0]])/Ln
        for k in range(rows):
            s=-.25*(k%2);h=.40
            while s<Ln-.05:
                l=.62+.16*r.rand();q=min(s+l,Ln);s0=max(s,0)
                if q-s0>.16 and not(k==rows-1 and r.rand()<.22):c=a+D/Ln*((s0+q)/2);c=c-nx*k*lean;o.append(blk((c[0],y0+.19+k*.385+(r.rand()-.5)*.012,c[1]),q-s0,h,t*(.9+.2*r.rand()),yaw))
                s=q
    x,z=W/2+.34,L/2+.30
    wall((-x,z-.35),(-x,-z),4);wall((-x,-z),(x,-z),5);wall((x,-z),(x,z-.35),4)
    wall((-x,z),(-.80,z),3,y0=0);wall((.80,z),(x,z),3)
    # entrance passage
    wall((-.95,z+1.55),(-.95,z+.25),3,lean=.02);wall((.95,z+.25),(.95,z+1.55),3,lean=.02)
    return o
h=house();A('snowhouse',h,.4,24,0)
def bank():
    # drift heaped against the wall
    def f(u,v):
        a=u*2*pi*.86+.44+pi/2*0;rx,rz=2.75,3.3;c,s=np.sin(a),np.cos(a);e=lambda q:np.sign(q)*np.abs(q)**.55;d=v*1.5;n=n3(np.stack([c*2,s*2,v],-1).reshape(-1,3),1.4,4).reshape(v.shape);y=(.72+.22*n)*(1-v)**1.7*(1+.0*v)-.06*v+.03*n*(1-v);return np.stack([(rx-.15+d)*e(c),y,(rz-.15+d)*e(s)],-1)
    return[sheet(f,90,14,'snow|f4f8ff|.9|0|1|0|1.2')]
A('snowbank',bank(),.4,16)
# ---- Nome children's home: white clapboard front with porch. Origin = foot of the steps, y 0 road level, facade faces +z
def home():
    o=[];FY=.54;zf=-2.05;x0,x1=-2.35,4.6;H=6.2;GR='paint|5c6b62|.7|0|.8||1'
    # foundation posts, porch deck (y .54) with steps to y 0
    for i in range(22):o.append(box(.312,.034,1.86,'plank|a9a294||0|1||1.2',(x0+.16+i*.316,FY-.017,-1.02),bev=.004,sub=4))
    o.append(box(x1-x0,.16,.05,GR,((x0+x1)/2,FY-.115,-.13),bev=.004,sub=8))
    for i in range(24):o.append(box(.275,.36,.022,GR,(x0+.10+i*.29,.19,-.17),bev=.003,col=.55)) if not(-1.0<x0+.10+i*.29<1.0) else 0
    for k in range(3):y=.18*(k+1);z=.30*(2-k);o.append(box(1.9,.036,.33,'plank|b3a790||0|1||1.2',(0,y-.018,z-.0),bev=.007,wob=.002,sub=7));o.append(box(1.84,.145,.025,PW,(0,y-.105,z+.115),bev=.003))
    for s in(-1,1):o.append(extr([[.62,0],[.62,.10],[.32,.145],[.32,.29],[.02,.33],[.02,.47],[-.20,.47],[-.20,0]],.045,PW,.004,eu(0,-pi/2),(s*.93,0,0)))
    # clapboards with window/door openings
    ops=[(-.50,.50,FY,FY+2.12),(1.45,2.45,FY+.80,FY+2.10),(3.25,4.15,FY+.80,FY+2.10),(-1.95,-1.05,FY+.80,FY+2.10),(-1.75,-.95,FY+3.55,FY+4.85),(.45,1.25,FY+3.55,FY+4.85),(2.65,3.45,FY+3.55,FY+4.85)]
    y=FY-.02
    while y<H:
        segs=[(x0,x1)]
        for a,b,c,d in ops:
            if y+.115>c and y<d-.0:
                N=[]
                for s,e in segs:
                    if a>s and b<e:N+=[(s,a),(b,e)]
                    else:N.append((s,e))
                segs=N
        for s,e in segs:
            P=box(e-s,.130,.016,PW,((s+e)/2,y+.06,zf+.012),eu(.10),bev=.003,sub=max(2,int((e-s)*3)),col=.95+.08*R.rand());P.noocc=1;o.append(P)
        y+=.112
    o+=[box(4.6+2.35,H,.02,PW,((4.6-2.35)/2,H/2+FY-.1,zf-.16),bev=.001)] if 0 else []
    # side walls simple clapboard, gable roof, corner boards
    y=FY-.02
    while y<H:o.append(box(.016,.130,5.2,PW,(x0-.004,y+.06,zf-2.6),eu(0,0,.10),bev=.003,sub=5,col=.92+.08*R.rand()).tag(noocc=1));y+=.112
    o+=[box(.12,H-FY+.15,.12,PW,(x,(H+FY)/2,zf+.02),bev=.006,sub=10) for x in(x0+.01,x1)]
    RF='wood|6a5f55|.95|0|1.2||.7'
    for i in range(9):o.append(box(x1-x0+.7,.02,.40,RF,((x0+x1)/2,H+.05+i*.20,zf+.42-i*.31),eu(.57),bev=.004,sub=8,col=.8+.4*R.rand()))
    o.append(box(x1-x0+.66,.16,.05,PW,((x0+x1)/2,H-.03,zf+.50),bev=.006,sub=8))
    # porch roof on turned posts
    for x in(-2.15,-1.12,1.12,2.75,4.42):o+=[box(.115,1.05,.115,PW,(x,FY+.52,-.26),bev=.010,sub=3),lathe([[.052,1.05],[.062,1.10],[.045,1.16],[.052,1.5],[.047,1.95],[.060,2.02],[.050,2.06]],PW,16).m(None,(x,FY,-.26)),box(.13,.24,.13,PW,(x,FY+2.18,-.26),bev=.008)]
    for a,b in((-2.15,-1.12),(1.12,2.75),(2.75,4.42)):
        o+=[box(b-a,.05,.075,PW,((a+b)/2,FY+.86,-.26),bev=.008,sub=4),box(b-a,.04,.05,PW,((a+b)/2,FY+.14,-.26),bev=.006,sub=4)];n=int((b-a)/.13)
        o+=[box(.030,.70,.030,PW,(a+(b-a)*(i+.5)/n,FY+.50,-.26),bev=.004) for i in range(n)]
    o+=[box(x1-x0+.3,.17,.10,PW,((x0+x1)/2,FY+2.36,-.26),bev=.008,sub=10)]
    for i in range(5):o.append(box(x1-x0+.5,.018,.50,RF,((x0+x1)/2,FY+2.47+i*.105,-.02-i*.44),eu(.235),bev=.004,sub=8,col=.8+.4*R.rand()))
    for i in range(18):o.append(box(.385,.014,1.75,PW,(x0+.2+i*.385,FY+2.42,-1.12),bev=.002,sub=2,col=.75))
    # windows: casing, sash, glass (separate name)
    G=[]
    for j,(a,b,c,d) in enumerate(ops):
        cx,cy=(a+b)/2,(c+d)/2;w,h=b-a,d-c
        for s in(-1,1):o.append(box(.10,h+.12,.045,GR,(cx+s*(w/2+.03),cy,zf+.045),bev=.005,sub=4))
        o+=[box(w+.24,.12,.055,GR,(cx,d+.05,zf+.05),bev=.006,sub=3)]
        if j:
            o.append(box(w+.26,.045,.10,GR,(cx,c-.02,zf+.07),bev=.006,sub=3));o+=[box(w,.045,.03,PW,(cx,q,zf-.005),bev=.004) for q in(c+.02,cy,d-.02)]+[box(.04,h,.03,PW,(cx+s*(w/2-.02),cy,zf-.005),bev=.004) for s in(-1,1)]+[box(.022,h,.022,PW,(cx,cy,zf-.005),bev=.003)];G.append(box(w,h,.004,'plate|1c2730|.06|.2|.05||2',(cx,cy,zf-.02),bev=.001))
            for s in(-1,1):o.append(sheet(lambda u,v:np.stack([cx+s*(w*.5-u*w*.36*(.6+.4*np.sin(v*1.5+.4))),c+v*h,zf-.06+.018*np.sin(u*26)],-1),16,10,'linen|e8e2d2|.95|0|.3||.3').tag(keep=0))
    # wall lamp bracket beside the door, bench, boot scraper, wind chime
    o+=[rod([[-.80,FY+1.95,zf+.03],[-.80,FY+2.02,zf+.14],[-.80,FY+1.96,zf+.20]],.010,IRON,8)]
    o+=[box(1.3,.035,.30,PLANK,(3.3,FY+.44,-1.72),bev=.006,sub=4),box(.04,.42,.26,PLANK,(2.80,FY+.21,-1.72),bev=.005),box(.04,.42,.26,PLANK,(3.80,FY+.21,-1.72),bev=.005)]
    return o,G
def hdoor():
    DR='paint|59705f|.55|0|1||1';o=[];w,h=.96,2.06
    for s in(-1,1):o.append(box(.13,h,.042,DR,(w/2+s*(w/2-.065),h/2,0),bev=.005,sub=4))
    for y,t in((.10,.20),(.98,.16),(h-.07,.14)):o.append(box(w-.24,t,.042,DR,(w/2,y,0),bev=.005,sub=2))
    o+=[box(w-.24,.74,.018,DR,(w/2,.55,0),bev=.003,sub=2),box(.12,.78,.042,DR,(w/2,.56,0),bev=.005,sub=2)];o+=[lathe([[0,0],[.012,0],[.012,.03],[.028,.045],[.030,.060],[.02,.072],[0,.075]],BRASS,18,'z').m(None,(w-.075,1.0,.02))]
    o+=[box(.03,.82,.03,DR,(w/2,1.52,0),bev=.004),box(w-.26,.03,.03,DR,(w/2,1.52,0),bev=.004)];return o
h,G=home();A('home',h,.8,28,0);A('home_glass',G,.3);A('home_door@0,0,0',hdoor(),.2);A('home_doorglass',[box(.70,.86,.006,'linen|fff0c8|.3|0|.2||.6',(.48,1.52,-.004),bev=.001)],.1)
# ---- dock with piles, crates
def dock(L=17.,w=3.0,H=1.5):
    o=[]
    for i in range(int(L/.27)):o.append(box(w+.12*R.rand(),.06,.25,'plank|9a8e80||0|1||1.4',(.05*(R.rand()-.5),H,i*.27),eu(0,(R.rand()-.5)*.03),bev=.01,sub=3,col=.75+.45*R.rand()))
    for z in np.arange(.3,L,2.4):
        for s in(-1,1):o.append(seg((s*(w/2-.10),-2.6,z),(s*(w/2-.14),H+(.7 if int(z)%2 else .35),z),.13,'wood|7a6a5a|.95|0|1.2||.9',10,6,.02,.06))
        o.append(box(w,.2,.2,DARK,(0,H-.15,z),bev=.015));o.append(seg((-w/2+.1,H-.2,z),(w/2-.1,-1.2,z),.06,DARK,7,3))
    for x in(-1,1):o.append(box(.18,.18,L-.4,DARK,(x*1.0,H-.12,L/2),bev=.015,sub=4))
    return o
A('dock',dock(),.7,20)
def shack(w,d,h,rf,col,seed):
    o=[];r=np.random.RandomState(seed);y=0
    while y<h:
        for z in(d/2,-d/2):o.append(box(w,.21,.03,col,(0,y+.1,z),eu(.08*np.sign(z)),bev=.004,sub=3,col=.75+.4*r.rand()))
        for x in(w/2,-w/2):o.append(box(.03,.21,d,col,(x,y+.1,0),eu(0,0,-.08*np.sign(x)),bev=.004,sub=3,col=.75+.4*r.rand()))
        y+=.19
    for s in(-1,1):o.append(extr([[-d/2,0],[d/2,0],[0,rf]],.04,col,.004,eu(0,pi/2),(s*w/2,h,0)))
    l=np.hypot(d/2+.25,rf*1.12)
    for s in(-1,1):o.append(box(w+.4,.06,l,'wood|574e47|.95|0|1.2||.8',(0,h+rf/2+.02,s*(d/4+.06)),eu(s*np.arctan2(rf,d/2)),bev=.01,sub=4))
    o+=[box(.8,1.7,.05,'paint|5a4a3c|.8|0|1||1',(-w*.18,.85,d/2+.03),bev=.01),box(.75,.8,.05,'plate|26343c|.12|.2|.1||1',(w*.22,h*.55,d/2+.035),bev=.01),box(.90,.95,.04,'paint|d9d4c6|.8|0|.5||1',(w*.22,h*.55,d/2+.02),bev=.01),rod([[w*.3,h+rf*.3,0],[w*.3,h+rf+.7,0]],.09,IRON,10)];return o
A('shackA',shack(5.2,4.2,2.7,1.5,'wood|8f8579|.95|0|1.2||1',1),.8,20,0);A('shackB',shack(4.0,5.0,3.0,1.7,'paint|8a9a96|.85|0|1.2||1',2),.8,20,0);A('shackC',shack(6.8,4.6,3.3,1.9,'paint|b09a78|.85|0|1.2||1',3),.8,20,0)
A('telegraph_pole',[rod([[0,-.3,0],[.03,3.4,0],[0,6.8,.02]],[.11,.085],OLD,10,noise=.03),box(1.4,.09,.09,DARK,(0,6.35,.08),bev=.01),box(1.1,.09,.09,DARK,(0,5.95,.08),bev=.01)]+[lathe([[0,0],[.03,0],[.04,.05],[.02,.10],[0,.10]],'plate|5a8a80|.2|.1|.1||1',8).m(None,(x,6.40,.08)) for x in(-.6,-.3,.3,.6)],.3)
K.save('../out/exterior.glb')
