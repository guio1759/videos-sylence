import sys,time;sys.path.insert(0,'py');from kit import *
import kit
K=Kit();A=K.add;pi=np.pi
def circ(r,n=40,c=(0,0,0),ax='y',a0=0,a1=2*pi):
    a=np.linspace(a0,a1,n+1);q=np.c_[np.sin(a)*r,np.zeros(n+1),np.cos(a)*r]
    if ax=='z':q=np.c_[np.sin(a)*r,np.cos(a)*r,np.zeros(n+1)]
    if ax=='x':q=np.c_[np.zeros(n+1),np.sin(a)*r,np.cos(a)*r]
    return q+np.array(c)
def ring(r,w,mat,c=(0,0,0),ax='y',n=32,s=6,**k):return rod(circ(r,n,c,ax),w,mat,s,caps=False,**k)
def balls(P,r,mat,cols,sub=1):
    o=[]
    for p,c in zip(P,cols):o.append(lump(r,mat,sub,0,t=p,col=c))
    return o
BEAD='plate|ffffff|.25|0|.0||.5'
# ---- rifle: lever action, origin = wrist of the stock, +z muzzle ----
def rifle():
    ST=STOCK;o=[]
    def stock(u,v):
        z=-.315+u*.36;h=np.interp(z,[-.315,-.30,-.20,-.09,-.03,.045],[.058,.060,.046,.026,.021,.026]);yc=np.interp(z,[-.315,-.2,-.09,-.03,.045],[-.050,-.034,-.010,.0,.012]);w=np.interp(z,[-.315,-.2,-.09,-.03,.045],[.019,.0195,.0165,.0150,.0165]);a=v*2*pi;p=2.6;c,s=np.cos(a),np.sin(a);e=lambda q:np.sign(q)*np.abs(q)**(2/p)
        return np.stack([w*e(c),yc+h*e(s),z],-1)
    o.append(sheet(stock,40,33,ST));o.append(extr([[-.018,-.106],[.018,-.106],[.020,-.05],[.018,.006],[-.018,.006],[-.020,-.05]],.007,STEEL,t=(0,0,-.317)))
    o+=[box(.028,.058,.150,'plate|5a5c60|.40|.8|.4||.4',(0,.016,.105),bev=.004,sub=4),box(.0286,.030,.05,'plate|5a5c60|.40|.8|.4||.4',(0,.020,.045),bev=.004)]
    o.append(lathe([[0,.18],[.0095,.18],[.0088,.4],[.0078,.735],[.0045,.737],[.0045,.70]],'plate|46484c|.35|.85|.3||.4',16,'z').m(None,(0,.034,0)));o.append(lathe([[0,.18],[.0085,.18],[.0085,.655],[.006,.66],[0,.66]],'plate|46484c|.35|.85|.3||.4',14,'z').m(None,(0,.0135,0)))
    def fore(u,v):
        z=.18+u*.235;a=v*2*pi;w=.0165-.002*u;return np.stack([w*np.cos(a),.012+.0185*np.sin(a)*(1-.1*u)*(np.sin(a)<.2)+np.minimum(.0185*np.sin(a),.012)*(np.sin(a)>=.2),z],-1)
    o.append(sheet(fore,18,25,ST));o+=[ring(.0195,.0028,STEEL,(0,.022,.405),'z',20),ring(.0165,.0022,STEEL,(0,.024,.60),'z',20),ring(.0165,.0025,STEEL,(0,.021,.183),'z',20)]
    L=[[0,-.012,.115],[0,-.030,.112],[0,-.052,.096],[0,-.057,.07],[0,-.050,.045],[0,-.036,.030],[0,-.032,.0],[0,-.036,-.035],[0,-.040,-.075],[0,-.028,-.092],[0,-.018,-.082],[0,-.020,-.04],[0,-.018,.02]];o.append(rod(L,.0042,STEEL,8));o.append(rod([[0,-.015,.075],[0,-.030,.072],[0,-.038,.078]],.0026,STEEL,6))
    o+=[box(.007,.020,.012,STEEL,(0,.052,.022),eu(-.5),bev=.002),box(.008,.004,.02,STEEL,(0,.055,.018),eu(-.4),bev=.001),box(.003,.013,.012,STEEL,(0,.048,.715),bev=.001),box(.018,.008,.006,STEEL,(0,.047,.20),bev=.001)]
    # initials L K cut into the butt, pale raw wood, on both faces
    raw='wood|f0cf9c|.9|0|.2||.3'
    for s in(1,-1):
        G=[[(-.030,.022),(-.030,-.016)],[(-.031,-.016),(-.008,-.018)],[(.010,.022),(.011,-.018)],[(.034,.021),(.011,.001)],[(.012,.003),(.036,-.019)]]
        for a,b in G:
            f=lambda q:[s*(.0200-.0004*abs(q[1])*10),-.050+q[1]*1.0,-.235+s*-q[0]*1.0];o.append(seg(f(a),f(b),[.0010,.0017,.0009],raw,5,4,.0005,noise=.3))
    return o
A('rifle',rifle(),.12)
A('rifle_sling',[sheet(lambda u,v:np.stack([(v-.5)*.022+.004*np.sin(u*9),-.075-.10*np.sin(u*pi)+.0*u+.055*u,-.20+u*.78],-1),30,4,LEATH,two=.003)],.1)
# ---- snow knife: +y blade, grip at the origin
A('snow_knife',[sheet(lambda u,v:np.stack([(v-.5)*np.interp(u,[0,.1,.6,.9,1],[.034,.045,.05,.036,.006])+.03*u**2,.05+u*.30,.0025*np.sin(v*pi)],-1),14,7,'plate|e8dcc0|.5|0|.4||.3',two=.005),rod([[0,-.07,0],[0,-.03,0],[0,.02,0],[.001,.065,0]],[.013,.015,.014,.013],DARK,10,flat=.7)]+[ring(.0145,.0025,ROPE,(0,y,0),n=14,s=5) for y in(.035,.04,.045,.05)],.1)
# ---- fox trap (origin under the plate, y=0 on the ground); jaws hinge on x through the ends ----
JP=(0,.018,0);RUST='iron|7d7470|.55|.6|.8||.35'
A('trap.base',[box(.24,.008,.026,RUST,(0,.008,0),bev=.002),box(.026,.008,.17,RUST,(0,.012,0),bev=.002),box(.006,.034,.03,RUST,(.092,.022,0),bev=.0015),box(.006,.034,.03,RUST,(-.092,.022,0),bev=.0015),sheet(lambda u,v:np.stack([.092+.12*u,.020+.030*np.sin(u*pi)*np.where(v>.5,1,-.1),(v-.5)*.022],-1),12,5,RUST,two=.004),sheet(lambda u,v:np.stack([-.092-.12*u,.020+.030*np.sin(u*pi)*np.where(v>.5,1,-.1),(v-.5)*.022],-1),12,5,RUST,two=.004)],.1,floor=0)
for s,n in((1,'jawA'),(-1,'jawB')):
    a=np.linspace(0,pi,18);P=np.c_[-.090*np.cos(a),.003+0*a,s*(.012+.082*np.sin(a)**.8)];A('trap.'+n+'@0,.018,0',[rod(P,.0042,RUST,8,flat=1.5)]+[box(.005,.007,.006,RUST,tuple(P[i]*np.array([.96,1,.96])+[0,.003,0]),bev=.0015) for i in range(4,15,2)],.08)
A('trap.pan',[lathe([[0,.021],[.026,.021],[.028,.019],[.026,.017],[0,.017]],RUST,20),seg((.0,.018,0),(.045,.016,0),.004,RUST)],.08)
CH=[]
for i in range(16):
    t=np.array([.215+i*.019,.006,.02*np.sin(i*.7)]);r=circ(1,14)*[[.012,0,.0075]];CH.append(rod((r@(rot('x',(i%2)*pi/2+.3)).T)+t,.0022,RUST,5,caps=False))
CH+=[ring(.022,.0035,RUST,(.54,.006,-.01)),seg((.54,-.05,-.01),(.545,.10,-.012),.008,DRIFT,noise=.1)]
A('trap.chain',CH,.05,floor=0)
A('bait',[lump(.022,'leather|b5584a|.5|0|.6||.2',2,.18,seed=3,k=(1.5,.5,1))],.05)
# ---- cups, tins, pots ----
def cup(r=.040,h=.075,m=TIN,egg=0):
    o=[lathe([[0,-h/2+.002],[r*.93,-h/2+.002],[r*.95,-h/2],[r,-h/2+.006],[r,h/2-.003],[r+.0025,h/2],[r,h/2+.002],[r-.002,h/2],[r-.0022,-h/2+.008],[0,-h/2+.006]],m,28)];a=np.linspace(-1.15,1.15,10);o.append(rod(np.c_[0*a,np.sin(a)*h*.33,-(r-.003+.026*np.cos(a)**.6)],.0032,m,7,flat=1.7))
    return o
C0=(0,.0,.056)
A('tin_cup',[p.m(None,C0) for p in cup()],.1)
A('tin_cup_water',[p.m(None,C0) for p in cup()]+[lathe([[.0375,.018],[0,.018]],'plate|7fa0a8|.05|0|.1||1',24).m(None,C0)],.1)
A('tin_cup_egg',[p.m(None,C0) for p in cup()]+[lathe([[.0375,-.006],[.02,-.005],[0,-.005]],'linen|f4efe2|.15|0|0||.5',24).m(None,C0),lump(.0165,'linen|ffa820|.12|0|0||.5',3,0,t=(.004,-.002,.058),k=(1,.62,1))],.1)
def can(hole=0):
    n=44;r=.052;h=.115;o=[]
    a=np.linspace(0,2*pi,n+1);y=np.linspace(-h/2,h/2,16);rr=r+.0011*np.sin(y*2*pi/.0125)*(np.abs(y)<.043);V=np.stack([rr[:,None]*np.sin(a),np.broadcast_to(y[:,None],(16,n+1)),rr[:,None]*np.cos(a)],2)
    if hole:
        for s in(1,-1):
            c=np.array([0,.006,s*r]);d=np.linalg.norm(V-c,axis=2);k=d<.024;V[...,2]+=np.where(k,(-.010)*(1-d/.024)*1.0*(1 if s>0 else -1.6)*s,0)*1
    i=np.arange(16*(n+1)).reshape(16,n+1);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,3);P=V.reshape(-1,3)
    if hole:
        cc=P[F].mean(1);F=F[~((np.hypot(cc[:,0],cc[:,1]-.006)<.0085))]
    UV=np.stack([np.broadcast_to(a/(2*pi),(16,n+1)),np.broadcast_to(y[:,None]/.35,(16,n+1))],2).reshape(-1,2);m='plate|b9b3a6|.45|.75|.5||.4';out=Part(P,F,UV,m);inn=Part(P*[.985,1,.985],F[:,::-1],UV,'plate|8f8a80|.5|.7|.4||.4');o=keep(out,inn)
    ts=[-1] if hole else [-1,1]
    for s in ts:
        p=lathe([[r+.001,s*h/2],[r+.0022,s*(h/2+.002)],[r-.001,s*(h/2+.003)],[r-.003,s*(h/2-.001)],[r*.7,s*(h/2-.001)],[r*.66,s*(h/2-.0022)],[0,s*(h/2-.002)]],m,n)
        if s<0:p.F=p.F[:,::-1]
        q=p.copy();q.F=q.F[:,::-1];o+=keep(p,q)
    if hole:o.append(ring(r+.001,.0015,m,(0,h/2,0),n=40,s=5))
    # faded paper label remnant
    o.append(sheet(lambda u,v:np.stack([(r+.0008)*np.sin(.7+u*3.3),-.040+.062*v*(1-.35*np.maximum(0,np.sin(u*13))*np.where(u>.7,1,.15)),(r+.0008)*np.cos(.7+u*3.3)],-1),40,6,'linen|a65a40|.9|0|.3||.3') if not hole else sheet(lambda u,v:np.stack([(r+.0012)*np.sin(.7+u*1.4),-.044+.05*v,(r+.0012)*np.cos(.7+u*1.4)],-1),14,4,'linen|a65a40|.9|0|.3||.3'))
    return o
A('tin_can',can(),.1);A('tin_can_hole',can(1),.1)
A('pot',[lathe([[0,-.085],[.09,-.085],[.112,-.070],[.118,-.02],[.114,.05],[.121,.062],[.121,.068],[.110,.066],[.108,.045],[.110,-.02],[.103,-.062],[0,-.072]],'iron|55514f|.5|.5|.5||.4',36),ring(.028,.0035,IRON,(.128,.045,0),'x',16),ring(.028,.0035,IRON,(-.128,.045,0),'x',16),rod([[.122,.05,0]]+[[.125*np.cos(a),.05+.135*np.sin(a),.01] for a in np.linspace(.12,pi-.12,14)]+[[-.122,.05,0]],.0032,IRON,7)],.15)
A('pot_snow',[lump(.100,'snow|ffffff|.9|0|1||.5',3,.10,3,seed=9,t=(0,.03,0),k=(1,.42,1))],.1)
A('kettle',[lathe([[0,-.07],[.082,-.07],[.092,-.055],[.088,0],[.062,.05],[.036,.066],[.036,.070],[.03,.078],[.010,.084],[.008,.095],[.013,.102],[0,.108]],'iron|4e5058|.4|.6|.4||.4',32),rod([[0,-.02,.08],[0,.0,.115],[0,.045,.135],[0,.062,.152]],[.02,.015,.010,.009],'iron|4e5058|.4|.6|.4||.4',12),rod([[0,.05,-.062]]+[[0,.05+.085*np.sin(a),-.066*np.cos(a)] for a in np.linspace(.3,pi-.3,12)]+[[0,.05,.062]],.0042,DARK,8)],.15)
A('frying_pan',[lathe([[0,-.012],[.10,-.012],[.122,.018],[.124,.020],[.119,.018],[.098,-.007],[0,-.007]],'iron|454342|.5|.5|.6||.4',36),box(.022,.006,.20,IRON,(0,.02,.215),eu(-.12),bev=.002)],.12)
A('bowl',[lathe([[0,-.028],[.034,-.028],[.062,-.004],[.074,.028],[.0755,.030],[.071,.028],[.058,-.002],[0,-.019]],'paint|e9eef0|.3|.1|.2||.5',32),ring(.0745,.0022,'paint|2f4d74|.3|.1|0||.5',(0,.029,0)),lathe([[.066,.014],[.03,.017],[0,.016]],'leather|8a5a34|.25|0|.7||.15',28)]+[lump(.012,'leather|6b4026|.4|0|.8||.1',1,.2,seed=i,t=(.035*np.cos(i*2.1),.018,.035*np.sin(i*2.1)),k=(1.2,.7,1)) for i in range(5)],.1)
A('ladle',[seg((0,-.10,0),(0,.14,.01),.0055,DARK,8,6,.002),lump(.026,DARK,2,0,t=(0,-.125,.004),k=(1,1.2,.45))],.08)
# ---- books and papers ----
def book(w,h,t,cov,edge='linen|e6dabb|.95|0|.9||.05',ribs=0):
    o=[box(t,h,.0035+0*w,cov,(0,0,.002),bev=.0012)];o+=[box(.0028,h,w,cov,(s*(t/2-.0014),0,w/2),bev=.001,sub=4) for s in(-1,1)];o.append(box(t-.006,h-.008,w-.006,edge,(0,0,w/2-.001),bev=.0004,grain=1));o+=[rod([[-t/2,y,.004],[-t/4,y,-.0015],[t/4,y,-.0015],[t/2,y,.004]],.0018,cov,6) for y in np.linspace(-h*.34,h*.34,ribs)] if ribs else []
    return o
A('book',book(.125,.185,.034,'leather|74302a|.55|0|1||.25',ribs=4)+[box(.0004,.05,.05,'linen|c9a45a|.5|.5|.1||.3',(.0172,.03,.062),bev=.0001)],.1)
A('bible',book(.135,.19,.046,'leather|2a2523|.42|0|1.1||.22',ribs=4)+[box(.0004,.058,.0055,'linen|d6aa50|.35|.7|0||.3',(s*.0232,.028,.068),bev=.0001) for s in(1,-1)]+[box(.0004,.0055,.032,'linen|d6aa50|.35|.7|0||.3',(s*.0232,.036,.068),bev=.0001) for s in(1,-1)]+[sheet(lambda u,v:np.stack([(v-.5)*.006+.004,-.09-.05*u+.0*u,.05+.01*np.sin(u*5)],-1),8,3,'linen|8a2430|.7|0|.4||.2',two=.0006)],.1)
def openbook(w,h,t):
    f=lambda s:sheet(lambda u,v:np.stack([s*(u*w),t*(.35+.65*np.sin(np.minimum(u*3.2,pi/2+.0))**.8)*(1-.35*u**3),(v-.5)*h*(-s)*-1 if 0 else (v-.5)*h],-1),18,4,PAPER)
    a=f(1);a.F=a.F[:,::-1];b=f(-1);c=[box(w+.006,.003,h+.008,'leather|3a2c24|.5|0|1||.2',(s*(w/2+.002),.0015,0),bev=.001) for s in(1,-1)];e=[box(w-.002,t*.55,h-.001,'linen|e6dabb|.95|0|.9||.05',(s*w/2,.003+t*.27,0),bev=.0005,grain=2) for s in(1,-1)];return [a,b]+c+e
A('diary_open',openbook(.105,.165,.012),.1)
A('diary',book(.105,.165,.016,'leather|3a2c24|.5|0|1||.2'),.1)
A('ada_diary_open',openbook(.085,.135,.007),.1)
A('ada_diary',book(.085,.135,.010,'leather|56321f|.6|0|1||.2'),.1)
A('pencil',[rod([[0,.105,0],[0,.02,0],[0,-.045,0]],.0036,'paint|b98a2e|.5|0|.2||.3',6),lathe([[0,-.066],[.0009,-.063],[.0036,-.045]],'wood|e2b884|.8|0|.3||.2',6),rod([[0,.105,0],[0,.112,0]],.0038,BRASS,8),lathe([[0,-.0665],[.001,-.0625]],'plate|2a2a2c|.4|.2|0||.2',6)],.05)
A('pencil_stub',[rod([[0,.022,0],[0,-.012,0]],.0036,'paint|b98a2e|.5|0|.2||.3',6),lathe([[0,-.030],[.0009,-.028],[.0036,-.012]],'wood|e2b884|.8|0|.3||.2',6)],.05)
# ---- typewriter (origin: under the space bar edge, y=0 table) ----
def typew():
    B='plate|2b2c30|.32|.35|.25||.5';o=[]
    prof=[[-.17,.012],[.17,.012],[.17,.05],[.165,.075],[-.165,.075],[-.17,.05]]
    o+=[box(.34,.022,.33,B,(0,.018,-.155),bev=.006),box(.018,.13,.19,B,(.152,.085,-.205),bev=.006),box(.018,.13,.19,B,(-.152,.085,-.205),bev=.006),box(.32,.045,.02,B,(0,.045,-.315),bev=.005),box(.30,.018,.03,B,(0,.148,-.12),eu(.35),bev=.005)]
    o+=[lathe([[0,0],[.016,0],[.018,.002],[.018,.010],[0,.010]],RUST,14).m(None,(x,-.0,z)) for x in(-.14,.14) for z in(-.02,-.30)]
    # type basket
    for i in range(30):
        a=-1.15+2.3*i/29;o.append(seg((.115*np.sin(a),.085-.02*np.cos(a),-.185+.075*np.cos(a)),(.02*np.sin(a),.118,-.20),.0011,STEEL,4,3))
    o.append(rod([[.122*np.sin(a),.088,-.185+.082*np.cos(a)] for a in np.linspace(-1.3,1.3,20)],.004,B,8))
    # keys
    for r_ in range(4):
        z=-.012-.024*r_-.02;y=.052+.016*r_
        for i in range(10 if r_ else 9):
            x=(i-4.5)*.026+(r_%2)*.008-.004;o.append(lathe([[.0078,0],[.0085,.0015],[.0082,.003],[.006,.0032],[0,.0028]],'paint|efe9d6|.25|0|0||.5',12).m(None,(x,y,z)));o.append(ring(.0082,.0012,STEEL,(x,y+.002,z),n=12,s=4));o.append(seg((x,y,z),(x,y-.022,z-.02),.0014,STEEL,4,3))
    o.append(box(.15,.008,.012,DARK,(0,.043,-.006),bev=.003))
    for s in(-1,1):o+=[lathe([[0,0],[.026,0],[.027,.003],[.012,.004],[.012,.010],[.027,.011],[.026,.014],[0,.014]],B,24).m(None,(s*.075,.156,-.155)),lathe([[0,.0005],[.025,.0005],[.025,.0105],[0,.0105]],'linen|201c20|.8|0|.5||.02',24).m(None,(s*.075,.157,-.155))]
    return o
A('typewriter.body',typew(),.12)
A('typewriter.carriage@0,.160,-.235',[lathe([[0,-.155],[.019,-.155],[.019,.155],[0,.155]],'leather|262628|.55|0|.3||.3',22,'x'),lathe([[0,.155],[.007,.155],[.007,.172],[.0165,.172],[.0165,.187],[0,.187]],BLACK,16,'x'),lathe([[0,-.187],[.0165,-.187],[.0165,-.172],[.007,-.172],[.007,-.155],[0,-.155]],BLACK,16,'x'),box(.33,.012,.012,STEEL,(0,-.010,-.028),bev=.002),box(.33,.010,.030,'plate|2b2c30|.32|.35|.25||.5',(0,-.020,0),bev=.003),rod([[-.158,.018,.0],[-.170,.03,.02],[-.185,.028,.055]],.0028,STEEL,6),box(.27,.004,.006,STEEL,(0,.022,.012),bev=.001)]+[box(.006,.045,.012,STEEL,(s*.150,.0,-.012),bev=.002) for s in(1,-1)],.1)
# ---- view camera on tripod: origin = ground under the lens board ----
def tripod():
    o=[];h=1.10
    for a in(0,2.1,4.2):
        d=np.array([np.sin(a),0,np.cos(a)]);s=np.array([np.cos(a),0,-np.sin(a)])
        for q in(-1,1):o.append(seg(d*.05+s*q*.022+[0,h-.02,0],d*.26+s*q*.008+[0,.55,0],.0085,DARK,6))
        o+=[seg(d*.20+[0,.68,0],d*.46,.010,DARK,8),lathe([[0,-.03],[.004,0],[.012,.0],[.012,.03]],BRASS,8).m(None,d*.46+[0,.0,0]),ring(.018,.004,BRASS,d*.262+[0,.55,0])]
    o.append(lathe([[0,h-.03],[.055,h-.03],[.06,h-.02],[.06,h],[0,h]],BRASS,24));return o
def viewcam():
    h=1.10;W_='table|9c5a34|.35|0|.5||.4';L_='leather|7a2c24|.7|0|1||.2';o=[box(.17,.014,.24,W_,(0,h+.008,-.02),bev=.003),box(.20,.20,.022,W_,(0,h+.115,-.12),bev=.003),box(.165,.165,.018,W_,(0,h+.105,.075),bev=.003)]
    n=11
    for i in range(n):
        u=i/(n-1);z=-.105+u*.165;s=(.170*(1-u)+.120*u);q=.012 if i%2 else 0;o.append(None) if 0 else None
    zz=[];
    def bel(u,v):
        s=(.170*(1-u)+.118*u)/2-.010*(np.abs(((u*9)%1)-.5)*2);z=-.108+u*.17;a=v*4;k=np.floor(np.clip(a,0,3.999));f=a-k;X=np.select([k==0,k==1,k==2,k==3],[-1+2*f,1+0*f,1-2*f,-1+0*f]);Y=np.select([k==0,k==1,k==2,k==3],[-1+0*f,-1+2*f,1+0*f,1-2*f]);return np.stack([X*s,h+.110+Y*s,z],-1)
    o.append(sheet(bel,37,33,L_));o+=[lathe([[0,.02],[.040,.02],[.040,.03],[.030,.032],[.030,.062],[.034,.064],[.034,.072],[.027,.072],[.026,.05],[0,.05]],BRASS,28,'z').m(None,(0,h+.108,.064)),lathe([[.0255,.056],[.015,.0605],[0,.062]],'plate|1c2a40|.05|.2|0||1',20,'z').m(None,(0,h+.108,.064))]
    o+=[box(.012,.20,.012,BRASS,(s*.105,h+.11,-.12),bev=.002) for s in(1,-1)]
    return [p for p in o if p is not None]
A('camera',tripod()+viewcam(),.2,floor=0)
A('camera_bulb',[lump(.019,'leather|8a3a2c|.5|0|.4||.3',2,0,k=(.85,1.25,.85)),rod([[0,.02,0],[0,.035,0]],.005,BRASS,8)],.05)
A('focus_cloth',[sheet(lambda u,v:np.stack([(u-.5)*.36+.02*np.sin(v*9),1.325-.02*(2*u-1)**2*4-.0*v-np.maximum(0,v-.35)*.30-.10*np.abs(2*u-1)**3,-.02-.30*v+.02*np.sin(u*14)],-1),22,16,'weave|22242a|.95|0|.6||.2',two=.003)],.15)
# ---- shoes ----
def shoe(L=.150,w=.028,boot=.05,mat=HIDE,sole='leather|b8946a|.9|0|.9||.3',worn=0,s=1,cuff=1,op=.021):
    """child's hide slipper, origin at the opening (heel side), toes +z, y=0 = sole at -boot"""
    z0=-.042;o=[]
    def up(u,v): # u around opening->toe, v up
        a=u*2*pi;t=(1-np.cos(a))/2 # 0 = toe... build as rings from sole outline to opening
        zc=L/2+z0;ox=w*np.sin(a)*(1+.16*np.cos(a))+s*.004*np.cos(a);oz=zc+L/2*np.cos(a);ix=op*np.sin(a);iz=.002+op*1.24*np.cos(a);k=v**1.2;h=np.interp(v,[0,.12,.45,.8,1],[0,.018,.036,.040,.052+.0]);puff=np.sin(v*pi)*.010*(1+.5*np.cos(a));x=ox*(1-k)+ix*k+puff*np.sin(a);z=oz*(1-k)+iz*k+puff*np.cos(a)*.6;fr=np.clip(np.cos(a),0,1);y=h*(1-.30*fr*np.sin(np.clip(v*1.15,0,1)*pi)*(boot<.1));y=np.where(v>.8,y+(v-.8)*5*(boot-.052+.0)*(1),y);g=.0014*np.sin(a*22)*np.exp(-((v-.13)/.09)**2);return np.stack([x+g*np.sin(a),y-boot,z+g*np.cos(a)],-1)
    P=sheet(up,49,19,mat,two=.0025)
    if worn:
        c=P.P[P.F].mean(1);q=np.hypot(c[:,0]*1.1,(c[:,2]-(L+z0-.010)))<.0195;P.F=P.F[~(q&(c[:,1]>-boot+.004))]
    o.append(P);a=np.linspace(0,2*pi,40);O=np.c_[(w+.001)*np.sin(a)*(1+.16*np.cos(a))+s*.004*np.cos(a),L/2+z0+(L/2+.001)*np.cos(a)][:-1];o.append(extr(O,.005,sole,.0015,rot('x',pi/2)@np.eye(3),(0,-boot-.001,0)))
    o[-1].P[:,2]=o[-1].P[:,2]
    if cuff:
        n=700;r=np.random.RandomState(5);t=r.rand(n)*2*pi;hh=r.rand(n)*.012;Q=np.c_[(op+.0015)*np.sin(t),.002-hh,.002+(op*1.24+.0015)*np.cos(t)];N=np.c_[np.sin(t),.25+0*t,np.cos(t)];o.append(fur(Q,N,.013,FURM,.0022,.3,col=(.93,.88,.78),seed=4))
    return o
def flower(c,n,up,rp=.0088,rb=.00195):
    n=np.array(n,float);n/=np.linalg.norm(n);u=np.array(up,float);u-=n*(u@n);u/=np.linalg.norm(u);v=np.cross(n,u);P=[c];C=[(.98,.72,.15)]
    for k in range(4):
        d=np.cos(k*pi/2+.785)*u+np.sin(k*pi/2+.785)*v;e=np.cross(n,d)
        for a in range(8):
            t=a/8*2*pi;P.append(c+d*(rp*.95+rp*.62*np.cos(t))+e*rp*.42*np.sin(t));C.append((.97,.96,.93) if k%2==0 else (.12,.28,.72))
    P+= [c-u*rp*(1.9+.5*i) for i in range(4)];C+=[(.20,.45,.28)]*4
    return balls([np.array(p)+n*.0012 for p in P],rb,BEAD,C)
def toptoe(P,z,x=0):
    q=P.P[(P.N[:,1]>.3)];i=np.argmin((q[:,0]-x)**2+(q[:,2]-z)**2);return q[i]
for nm,s in(('slipperL',1),('slipperR',-1)):
    sh=shoe(s=s);sh[0].normals();c=toptoe(sh[0],.056);o=sh+flower(c,(0,.9,.42),(0,-.4,1.))
    zz=[]
    for a in np.linspace(-2.2,2.2,26):
        q=sh[0].P;k=np.argmin((np.arctan2(q[:,0],q[:,2]-.033)-a)**2*.02+(q[:,1]+.034)**2*30-0*q[:,1]);m=sh[0].N[k];zz.append(q[k]+m*.0008)
    o+=balls(zz,.0015,BEAD,[(.14,.32,.78) if i%2 else (.97,.96,.93) for i in range(len(zz))],1);A(nm,o,.05)
for nm,s in(('slipper_wornL',1),('slipper_wornR',-1)):A(nm,shoe(s=s,mat='weave|8b7c70|.95|0|1.2||.08',sole='leather|5c4433|.9|0|.9||.3',worn=s>0,cuff=0)+[seg((-.012*s,-.012,.040),(.010*s,-.013,.046),.0009,ROPE,4)],.05)
A('slipper_wip',shoe(s=1)[:2],.05)
A('paper_foot',[sheet(lambda u,v:np.stack([(u-.5)*.115,.0022*np.sin(u*7+v*3)+.004*np.abs(v-.5)**1*1.0,(v-.5)*.205],-1),9,13,PAPER,two=.0005)],.05)
A('mitten',(lambda P:[P,fur(*scatter(P,1900,3),.013,FURM,.0022,.2,comb=(0,.8,0),col=(.40,.27,.18),seed=8)]+[fur(np.c_[.043*np.sin(t),-.076+0*t,.026*np.cos(t)],np.c_[np.sin(t),0*t-.4,np.cos(t)],.028,FURM,.004,.4,col=(.88,.82,.72),seed=2) for t in[np.linspace(0,6.28*9,700)]])(lump(.05,'leather|5b3c28|.9|0|1||.3',4,.02,seed=2).warp(lambda P:np.stack([P[:,0]*(.80+.25*(P[:,1]<0))+np.where((P[:,0]>.02),.032*np.exp(-((P[:,1]+.0)/.018)**2),0),P[:,1]*1.62,P[:,2]*.52],1))),.08)
A('mitten_hide',[lump(.05,HIDE,4,.03,seed=2).warp(lambda P:np.stack([P[:,0]*(.80+.25*(P[:,1]<0))+np.where((P[:,0]>.02),.032*np.exp(-((P[:,1]+.0)/.018)**2),0),P[:,1]*1.62,P[:,2]*.52],1))]+[ring(.042,.004,'leather|c8a87e|.9|0|1||.3',(0,-.070,0)).m(None,k=(1,1,.62))],.08)
# ---- sewing ----
A('needle',[rod([[0,.026,0],[0,-.010,0],[0,-.030,0]],[.0007,.0007,.0001],'plate|e8ecf0|.18|.95|0||1',6)],.02)
def spool(c,t):return[lathe([[0,0],[.011,0],[.012,.0015],[.006,.004],[.006,.024],[.012,.0265],[.011,.028],[0,.028]],'wood|d2a06a|.7|0|.4||.2',16).m(None,t),lathe([[.006,.004],[.0098,.005],[.0098,.0235],[.006,.0245]],'weave|%s|.8|0|1||.012'%c,16).m(None,t)]
A('sewing_kit',[sheet(lambda u,v:np.stack([(u-.5)*.26,.004+.006*np.sin(v*9+u*4)*(.3+v)+.004*n3(np.stack([u,v,0*u],-1).reshape(-1,3),4,2).reshape(u.shape),(v-.5)*.20],-1),24,18,'weave|9a4a3a|.95|0|.8||.10',two=.002)]+spool('f0ece0',(-.075,.008,.03))+spool('2a3a66',(-.045,.008,.055))+spool('b03a2e',(-.095,.008,.06))+[lathe([[0,0],[.030,0],[.031,.002],[.031,.016],[.029,.016],[.029,.003],[0,.003]],TIN,28).m(None,(.07,.008,.02))]+balls([np.array([.07+.024*np.sqrt(a)*np.cos(b),.0135+.002*c,.02+.024*np.sqrt(a)*np.sin(b)]) for a,b,c in np.random.RandomState(3).rand(110,3)*[1,6.28,1]],.0018,BEAD,[[(.97,.96,.93),(.12,.28,.72),(.80,.14,.10),(.97,.96,.93)][i%4] for i in range(110)],0)+[rod([[.0,.012,-.04],[.055,.013,-.075]],.0045,'plate|e8dcc0|.5|0|.4||.3',8),seg((-.06,.013,-.05),(-.01,.012,-.085),.0012,STEEL,4),seg((-.055,.013,-.085),(-.012,.012,-.050),.0012,STEEL,4),ring(.010,.002,BLACK,(-.070,.012,-.045)),ring(.010,.002,BLACK,(-.066,.012,-.090))],.08,floor=0)
A('bead_white',balls([np.zeros(3)],.0024,BEAD,[(.97,.96,.93)],2),.02);A('bead_blue',balls([np.zeros(3)],.0024,BEAD,[(.10,.30,.80)],2),.02)
A('fur_scrap',(lambda P:[P,fur(*scatter(P,1500,3,lambda c,n:n[:,1]>0),.016,FURM,.003,.3,comb=(.5,.2,0),col=(.45,.32,.22),seed=8)])(sheet(lambda u,v:np.stack([(u-.5)*.22+.02*np.sin(v*7),.010*np.sin(u*6+v*4)+.006,(v-.5)*.17+.015*np.sin(u*8)],-1),16,14,'leather|c9a884|.9|0|1||.3',two=.003)),.08)
A('boot_heap',sum([[q.m(eu(a,b,c),t) for q in shoe(L=.27,w=.050,boot=.20,op=.052,mat=m,sole='leather|5c4433|.9|0|.9||.3',cuff=0)] for(a,b,c,t,m)in[(1.45,.3,.2,(0,.07,0),LEATH),(1.5,2.2,-.3,(.16,.08,.10),'leather|5d4a38|.8|0|1||.3'),(1.3,-1.2,.4,(-.17,.075,.06),'leather|8f6a45|.8|0|1||.3'),(1.7,3.6,.1,(.03,.17,.10),'leather|6a4c34|.8|0|1||.3'),(1.2,.9,.9,(-.06,.16,-.09),LEATH),(1.5,4.6,0,(.20,.07,-.16),'leather|4a3a30|.8|0|1||.3')]],[]),.3,floor=0)
A('boot',shoe(L=.27,w=.050,boot=.20,op=.052,mat=LEATH,sole='leather|5c4433|.9|0|.9||.3',cuff=0),.15)
# ---- food / sand / bags ----
def goose():
    w='fleece|f4f2ee|.95|0|.3||.3';o=[];B=lump(.115,w,4,.03,seed=3).warp(lambda P:np.stack([P[:,0]*.86,P[:,1]*1.75-.42,P[:,2]*.92],1));o.append(B);o.append(rod([[0,0,0],[.012,-.08,.006],[.0,-.16,.012],[0,-.26,0],[0,-.33,0]],[.020,.021,.025,.040,.072],w,14))
    o+=[lump(.032,w,3,0,t=(0,.050,.012),k=(.8,1.1,.9)),rod([[0,.055,.032],[0,.042,.058],[0,.026,.078]],[.014,.011,.004],'paint|e08a78|.5|0|.1||.4',10,flat=.7)]+[lump(.0042,BEAD,2,0,t=(s*.0225,.060,.022),col=(.02,.02,.02)) for s in(1,-1)]
    for s in(1,-1):
        W=sheet(lambda u,v:np.stack([s*(.088+.05*np.sin(u*2.6)*(1-v*.4)+.03*v),-.30-u*.40-.05*v,(v-.5)*(.17-.09*u)],-1),16,8,w,two=.010);o.append(W);
        for i in range(9):o.append(extr([[-.011,0],[.011,0],[.013,-.12],[.006,-.19-.008*i],[-.006,-.185-.008*i],[-.012,-.11]],.0016,'fleece|2c2b2e|.9|0|.3||.3',.0005,eu(0,pi/2+s*.15,.05*(i-4)),(s*(.125-.002*i),-.55+.012*i,(i-4)*.012)))
        o.append(rod([[s*.035,-.60,.02],[s*.045,-.69,.03],[s*.045,-.72,.05]],[.013,.007,.006],'paint|d9705c|.6|0|.1||.4',8));o.append(sheet(lambda u,v:np.stack([s*.045+(v-.5)*.06*u,-.72-.045*u,.05+.03*u],-1),6,5,'paint|d9705c|.6|0|.1||.4',two=.002))
    P,N=scatter(B,1700,2);o.append(fur(P,N,.020,FURM,.008,.35,comb=(0,-.9,0),col=(.96,.95,.93),var=.08,seed=3));return o
A('goose',goose(),.15)
def egg(col=1):
    p=lathe([[.0255*np.sin(a)*(1-.10*np.cos(a)),-.034*np.cos(a)*1.0] for a in np.linspace(0,pi,26)],'paint|efe6cc|.5|0|.15||.3',36);r=np.random.RandomState(4);S=r.randn(90,3);S/=np.linalg.norm(S,axis=1,keepdims=True);d=p.P/np.maximum(np.linalg.norm(p.P,axis=1,keepdims=True),1e-9);m=np.zeros(len(d))
    for i,s in enumerate(S):m=np.maximum(m,np.clip((d@s-np.cos(.05+.07*r.rand()))*90,0,1))
    p.c(1-m[:,None]*np.array([.42,.55,.66]));return p
def egg_hi():
    p=egg();a=np.linspace(0,pi,70);n=90;p=lathe([[.0255*np.sin(q)*(1-.10*np.cos(q)),-.034*np.cos(q)] for q in a],'paint|efe6cc|.5|0|.15||.3',n);r=np.random.RandomState(4);S=r.randn(150,3);S/=np.linalg.norm(S,axis=1,keepdims=True);d=p.P/np.maximum(np.linalg.norm(p.P,axis=1,keepdims=True),1e-9);m=np.zeros(len(d))
    for s in S:m=np.maximum(m,np.clip((d@s-np.cos(.03+.09*r.rand()**2))*160,0,1))
    return p.c(1-m[:,None]*np.array([.42,.55,.66]))
A('egg',[egg_hi()],.05,rays=16)
for nm,s in(('eggshellA',1),('eggshellB',-1)):
    p=egg_hi();c=p.P[p.F].mean(1);an=np.arctan2(c[:,0],c[:,2]);k=(c[:,1]*s)>.0025*np.sin(an*9)+.0015*np.sin(an*17);p.F=p.F[k];q=p.copy();q.F=q.F[:,::-1];q.P*=.96;q.col[:]=(.97,.95,.90);A(nm,keep(p,q),.05,rays=16)
def sack(w,h,d,mat,tie=1,seed=1,fold=1.):
    def f(u,v):
        a=u*2*pi;q=np.interp(v,[0,.04,.2,.6,.80,.88,.94,1],[.0,.72,1,.93,.60,.20,.30,.42]);e=lambda x:np.sign(x)*np.abs(x)**.72;y=np.interp(v,[0,.05,.8,1],[0,.012,h*.86,h]);s=np.sin(v*pi)*.5+.5;wr=1+.035*np.sin(a*5+seed+v*3)*s+.05*np.sin(a*11+seed*2)*np.exp(-((v-.84)/.16)**2)*fold;return np.stack([w/2*q*e(np.cos(a))*wr,y+.012*np.sin(a*2+seed)*v,-d/2*q*e(np.sin(a))*wr],-1)
    o=[sheet(f,49,30,mat)]
    if tie:o+=[ring(.24*w/2*1.1,.004*(w/.12)**.5,ROPE,(0,h*.855+.012,0),n=20).m(None,k=(1,1,d/w)),seg((w*.13,h*.865,0),(w*.20,h*.70,d*.12),.003,ROPE,5)]
    return o
A('sand_bag',[p.m(None,(0,-.07,0)) for p in sack(.13,.16,.095,'weave|c9b68f|.95|0|1||.10')]+[box(.045,.035,.0015,'weave|a8895c|.95|0|1||.08',(.012,-.012,.0475),eu(-.12,.05),bev=.0003)],.1)
A('flour_sack',[p.m() for p in sack(.40,.58,.24,'weave|e2d8c2|.95|0|.9||.12',seed=4)],.25,floor=0)
A('canvas_sack',sack(.44,.66,.32,'weave|a89c80|.95|0|1||.14',seed=9),.25,floor=0)
A('sand_pile',[lump(.09,'dirt|c4b090|.95|0|1||.4',3,.05,3,k=(1,.35,1),t=(0,.01,0))],.1,floor=0)
A('snowball',[lump(.05,'snow|ffffff|.9|0|1||.5',3,.08,3)],.05)
# ---- tools ----
A('axe',[rod([[0,-.0,-.10],[0,.004,.10],[0,-.004,.30],[0,.004,.50],[0,.012,.60]],[.016,.0145,.0140,.0150,.0155],'wood|d3a878|.75|0|.6||.5',12,flat=1.35).m(None),(lambda p:p)(sheet(lambda u,v:np.stack([np.interp(u,[0,.15,.5,1],[.016,.018,.010,.0008])*np.cos(v*2*pi),np.interp(u,[0,.4,1],[.028,-.03,-.115]),.575+np.interp(u,[0,.4,1],[.026,.026,.062])*np.sin(v*2*pi)],-1),14,21,'plate|8d8f92|.4|.8|.6||.35')),box(.034,.012,.054,'plate|8d8f92|.4|.8|.6||.35',(0,.030,.575),bev=.004)],.12)
def saw():
    n=60;T=[];z=np.linspace(.07,.66,n);o=[]
    P=[];F=[]
    for i,q in enumerate(z):
        t=(i%2)*.006;P+=[[0,.048-.035*(q-.07)/.59,q],[0,-.052+.012*(q-.07)/.59-t,q]]
    P=np.array(P);F=[[2*i,2*i+1,2*i+2] for i in range(n-1)]+[[2*i+2,2*i+1,2*i+3] for i in range(n-1)];UV=np.c_[P[:,2]/.5,P[:,1]/.5];a=Part(P+[.0007,0,0],np.array(F)[:,::-1],UV,'plate|a8a39c|.38|.85|.5||.4');b=Part(P-[.0007,0,0],F,UV,'plate|a8a39c|.38|.85|.5||.4')
    H=[[0,.05,.10],[0,.065,.05],[0,.055,-.01],[0,.02,-.045],[0,-.03,-.045],[0,-.065,-.01],[0,-.070,.04],[0,-.045,.085]];o+=[a,b,rod(H,[.012,.013,.012,.013,.013,.012,.013,.012],'wood|b57d4c|.6|0|.6||.4',10,flat=1.),box(.022,.095,.045,'wood|b57d4c|.6|0|.6||.4',(0,.0,.085),bev=.005)];o+=[lathe([[0,.0115],[.006,.0115],[.006,.013],[0,.0135]],BRASS,10,'x').m(None,(0,y,.09)) for y in(.02,-.02)];return o
A('saw',saw(),.1)
A('hammer',[rod([[0,0,-.08],[0,0,.10],[0,0,.24]],[.013,.012,.011],'wood|d3a878|.75|0|.6||.5',10,flat=1.3),box(.022,.095,.024,'plate|7c7e82|.45|.8|.6||.35',(0,-.012,.235),bev=.004)],.1)
A('file',[box(.018,.004,.20,'plate|7c7e82|.5|.8|1||.1',(0,0,.13),bev=.001),rod([[0,0,-.05],[0,0,.03]],[.012,.010],DARK,10)],.06)
# glasses holder: field glasses are imported (CC0 model) in models.py
# ---- sledge: origin ground centre, front +z ----
def sledge():
    W_='wood|b98a5c|.85|0|1||.8';o=[]
    for s in(-1,1):
        z=np.array([-1.25,-.6,.2,.9,1.2,1.42,1.52]);y=np.array([.03,.022,.022,.028,.085,.21,.34]);o.append(rod(np.c_[0*z+s*.30,y,z],.021,W_,8,flat=1.5));o.append(rod(np.c_[0*z+s*.28,.20+0*z+np.array([0,0,0,0,.01,.04,.13]),z*np.array([1,1,1,1,1,1,.98])],.017,W_,8))
        for q in(-1.05,-.55,-.05,.45,.92):o.append(box(.030,.19,.045,W_,(s*.29,.115,q),bev=.006));o+=[ring(.028,.0045,'leather|cdb48c|.9|0|1||.1',(s*.285,.20+d,q),n=12,s=5) for d in(-.012,.004)]
        o.append(seg((s*.28,.20,-1.15),(s*.24,.92,-1.32),.016,W_,8,6,.01))
    for q in np.linspace(-1.15,1.20,13):o.append(box(.66,.016,.085,W_,(0,.222+R.rand()*.004,q),eu(0,(R.rand()-.5)*.05,0),bev=.004,wob=.002))
    o+=[seg((-.24,.92,-1.32),(.24,.92,-1.32),.017,W_,8),seg((-.255,.60,-1.245),(.255,.60,-1.245),.014,W_,8),rod([[-.30,.335,1.51],[-.16,.355,1.60],[.16,.355,1.60],[.30,.335,1.51]],.018,W_,8)];return o
A('sledge',sledge(),.35,floor=0)
def load():
    C_='weave|8f8871|.95|0|1||.16';o=[]
    def tarp(u,v):
        a=(u-.5)*2;z=-1.0+v*1.75;h=.30+.10*np.sin(v*7)+.07*np.sin(v*3.1+1);h=h*np.clip(np.minimum(v,1-v)*7,0,1)**.4;x=a*.33;y=.235+h*(1-np.abs(a)**3.2)+.012*np.sin(a*9+v*23)*(1-np.abs(a));return np.stack([x*(1+.06*np.sin(v*11)),y,z],-1)
    o.append(sheet(tarp,33,50,C_));
    for q in np.linspace(.08,.92,6):o.append(rod(tarp(np.linspace(0,1,26),np.full(26,q))+[0,.008,0],.006,ROPE,6))
    for a,b in((.08,.25),(.25,.42),(.42,.59),(.59,.76),(.76,.92)):o.append(rod(tarp(np.linspace(.1,.9,22),np.linspace(a,b,22))+[0,.009,0],.0045,ROPE,6))
    o+=[lump(.09,'weave|6b5a4a|.95|0|1||.1',2,.05,t=(0,.36,-1.02),k=(2.4,.9,.9))];return o
A('sledge_load',load(),.35,floor=.2)
# ---- wood pile, driftwood ----
def pile():
    o=[]
    r=np.random.RandomState(3)
    for row in range(5):
        for i in range(7-row):
            rr=.055+.03*r.rand();x=(i-(6-row)/2)*.165+r.rand()*.02;L=.95+.25*r.rand();z=(r.rand()-.5)*.12;p=rod(np.c_[x+np.linspace(-1,1,6)*.01*r.randn(),.075+row*.128+0*np.linspace(0,1,6),np.linspace(-L/2,L/2,6)+z],[rr,rr*.98,rr*1.03,rr*.97],DRIFT if r.rand()<.7 else 'bark|a99a88|.95|0|1||.5' if 0 else 'wood|9f8f7c|.95|0|1.2||.7',11,noise=.06,col=.8+.3*r.rand());o.append(p)
    return o
A('wood_pile',pile(),.35,floor=0)
A('log_seat',[rod(np.c_[np.linspace(-2.1,2.1,22),.20+.015*np.sin(np.linspace(0,8,22)),.03*np.sin(np.linspace(0,5,22)+1)],[.235,.215,.205,.20,.195,.18,.175],DRIFT,20,noise=.035,seed=5),rod([[1.2,.28,.05],[1.42,.46,.14],[1.50,.62,.16]],[.055,.045,.030],DRIFT,9,noise=.08),rod([[-2.0,.2,.0],[-2.25,.28,.18],[-2.42,.22,.40]],[.10,.07,.03],DRIFT,9,noise=.1),rod([[-2.0,.2,.0],[-2.28,.34,-.16],[-2.40,.52,-.22]],[.09,.06,.02],DRIFT,9,noise=.1)],.4,floor=0)
A('firewood',[rod(np.c_[0*np.arange(5),0*np.arange(5),np.linspace(-.2,.2,5)],[.03,.034,.031],DRIFT,9,noise=.1)],.1)
A('saw_log',[rod(np.c_[np.linspace(-.8,.8,9),0*np.arange(9),0*np.arange(9)],[.10,.105,.10,.095],DRIFT,16,noise=.05)],.2)
A('sawhorse',[q for s in(-1,1) for q in(seg((s*.45-.0,0,-.28),(s*.45,.62,.12),.026,DRIFT,8),seg((s*.45,0,.28),(s*.45,.62,-.12),.026,DRIFT,8))]+[seg((-.45,.22,0),(.45,.22,0),.02,DRIFT,8)],.3,floor=0)
A('crate_plank',[box(.50,.012,.105,'plank|d6c2a4||0|1||.8',(0,y,s*.2),rot('x',pi/2),bev=.003,wob=.002) for s in(1,-1) for y in(.055,.165,.275)]+[box(.105,.012,.38,'plank|d6c2a4||0|1||.8',(s*.245,y,0),rot('z',pi/2),bev=.003) for s in(1,-1) for y in(.055,.165,.275)]+[box(.50,.014,.095,'plank|d6c2a4||0|1||.8',(0,.338,z),bev=.003) for z in(-.15,-.05,.05,.15)]+[box(.035,.33,.03,DARK,(sx*.235,.165,sz*.185),bev=.003) for sx in(1,-1) for sz in(1,-1)],.3,floor=0)
def barrel(h=.78,r=.25,openb=1):
    n=18;o=[]
    for i in range(n):
        a=i/n*2*pi
        def f(u,v,a=a):
            y=v*h;R_=r*(.84+.16*np.sin(np.clip(v,0,1)*pi));t=a+(u-.5)*(2*pi/n)*.965;return np.stack([np.sin(t)*R_,y,np.cos(t)*R_],-1)
        o.append(sheet(f,3,9,DARK,two=.018,col=.8+.35*R.rand()))
    for v in(.07,.22,.78,.93):o.append(lathe([[r*(.84+.16*np.sin((v+d)*pi))+.0035,(v+d)*h] for d in(-.026,.026)],IRON,40))
    o.append(lathe([[r*.86,.05],[0,.05]],DARK,30));o.append(lathe([[0,.049],[r*.86,.049]],DARK,30));return o
A('barrel_open',barrel(),.4,floor=0)
# ---- canvas boats: origin at waterline centre, bow +z ----
def cboat(bad):
    r=np.random.RandomState(6);L=2.5
    def hull(u,v):
        z=(u-.5)*L;q=1-np.abs(2*u-1)**(2.3 if bad else 2.6);w=.46*np.maximum(q,.0)**.62;d=.30*np.maximum(q,0)**.45;a=(v-.5)*pi;x=w*np.sin(a);y=-d*np.cos(a)**(.8 if bad else .6)+.20+.10*np.abs(2*u-1)**2.5
        if bad:y=y-.11*np.exp(-((u-.42)/.17)**2)*(.3+np.abs(np.sin(a)))-.06*np.exp(-((u-.78)/.09)**2)+.016*np.sin(u*38+v*3)*np.cos(a);x=x*(1+.08*np.sin(u*9))+.04*np.sin(u*5)
        else:y=y+.006*np.cos(u*2*pi*8)*np.cos(a)
        return np.stack([x,y-.10,z],-1)
    M_='weave|%s|.9|0|1||.16'%('b3a78a' if bad else 'cbbd9c');o=[sheet(hull,56,25,M_,two=.006)]
    for s in(0,1):o.append(rod(hull(np.linspace(.015,.985,40),np.full(40,float(s)))+[0,.006,0],.016,DRIFT,8,noise=.1))
    for q in np.linspace(.12,.88,8):o.append(rod(hull(np.full(20,q),np.linspace(.02,.98,20))*[.965,1,1]+[0,.010,0],.009,DRIFT,6))
    o.append(rod(hull(np.linspace(.03,.97,30),np.full(30,.5))+[0,.014,0],.014,DRIFT,8))
    for q in((.36,.66) if not bad else(.5,)):
        a=hull(np.array([q]),np.array([0.02]))[0];b=hull(np.array([q]),np.array([.98]))[0];o.append(box(abs(b[0]-a[0]),.018,.15,PLANK,((a[0]+b[0])/2,min(a[1],b[1])-.02,a[2]),bev=.004))
    for k in range(5 if bad else 2):
        u0,v0=.2+.6*r.rand(),.25+.5*r.rand();o.append(sheet(lambda u,v:hull(u0+(u-.5)*.07,v0+(v-.5)*.16)*[1.012,1.012,1]+[0,-.004,0],6,6,'weave|%s|.95|0|1||.12'%('7d6d52' if k%2 else 'd8cfb8'),two=.003))
    for i in range(44):
        u0=.03+.94*i/43
        for s in(.0,1.):p=hull(np.array([u0]),np.array([s]))[0];q=hull(np.array([u0+.008]),np.array([.07 if s==0 else .93]))[0]*[1.02,1,1];o.append(seg(p+[0,.018,0],q,.0028,ROPE,4,3))
    return o
A('boat1',cboat(1),.4);A('boat2',cboat(0),.4)
A('boat_water',[sheet(lambda u,v:np.stack([(v-.5)*.62*(1-np.abs(2*u-1)**2.6)**.6,-.045+0*u,(u-.5)*1.75],-1),20,8,'plate|14262a|.05|0|.3||1')],.1)
A('paddle',[rod([[0,-.55,0],[0,0,0],[0,.55,0]],.014,DRIFT,8),sheet(lambda u,v:np.stack([(v-.5)*.13*np.sin(np.clip(u*1.1+.12,0,1)*pi)**.5,-.52-u*.42,.004*np.cos(v*pi)],-1),10,7,PLANK,two=.014)],.1)
# ---- calendar, letters as plain sheets with uv 0..1 (canvas textures in JS)
def page(n,w,h,cur=0.,two=0,seed=1,nu=9,nv=13):
    def f(u,v):
        y=cur*(np.sin(u*5+seed)*.4+np.sin(v*4+seed*2)*.6)*w*.022+cur*w*.055*(np.abs(2*u-1)**4+np.abs(2*v-1)**5);return np.stack([(u-.5)*w,y-y.min(),(v-.5)*h],-1)
    A(n,[sheet(f,nu,nv,'@page',uv=lambda u,v:(u,v))],.05,rays=8)
page('page_letter',.21,.27,.35,seed=2);page('page_diary',.15,.21,.5,seed=5);page('page_typed',.20,.26,.15,seed=3);page('page_news',.42,.58,.5,seed=4,nu=15,nv=21);page('page_photo',.165,.222,.12,seed=6);page('page_cal',.62,.40,.35,seed=7,nu=13,nv=9);page('page_foot',.115,.205,.5,seed=8);page('page_flat',.2,.26,0)
K.save('../out/props.glb')
