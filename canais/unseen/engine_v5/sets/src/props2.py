# round 2 props: goose, slippers, mittens, trap, wood sled/bundle, small sound-cue props -> ../out/props2.glb
import sys;sys.path.insert(0,'py');from kit import *;from props_helpers import *
pi=np.pi;K=Kit();A=K.add
SU='suede|dfc9a4|.92|0|.8||.16';SOLE='suede|b59268|.92|0|1||.16';FELT='suede|7d6a5a|.95|0|1.4||.12';BEAD='plate|ffffff|.25|0|.0||.5'
WH='down|f3efe6|.95|0|.35||.10';BKF='down|2b2826|.8|0|.5||.10';ORG='paint|cf6f4a|.55|0|.1||.4'
def balls(P,r,cols,sub=2):return[lump(r,BEAD,sub,0,t=p,col=c) for p,c in zip(P,cols)]
# ---------------- slippers: one model, origin = middle of the opening, sole at y=-.052, toe +z ----------------
def slip(s=1,mat=SU,worn=0,L=.150):
    zc=.032;w=.0325;Ty=.052;op=.0215
    def outline(a): # sole outline: heel round, ball wider, slight inner curve
        c=np.cos(a);x=w*np.sin(a)*(1+.13*c-.05*np.cos(2*a))+s*.0045*np.exp(-((c-.55)/.5)**2);z=zc+L/2*np.sign(c)*np.abs(c)**.94;return x,z
    def up(u,v):
        a=u*2*pi;ox,oz=outline(a);c=np.cos(a);f=np.clip(c,0,1)**1.3;ix=op*np.sin(a);iz=.001+op*1.30*c
        k=np.where(v<.16,0,((v-.16)/.84));k=k**(1+.25*f);bul=np.sin(np.clip(v/.5,0,1)*pi)*.0045*(1-.4*f)
        x=ox*(1-k)+ix*k;z=oz*(1-k)+iz*k;r=np.hypot(x,z-zc)+1e-9;x=x+x/r*bul;z=z+(z-zc)/r*bul
        yh=np.interp(v,[0,.08,.16,.45,.75,1],[0,.009,.0165,.036,.047,Ty]);yt=np.interp(v,[0,.08,.16,.30,.55,.80,1],[0,.010,.0185,.0265,.0330,.0415,Ty]);y=yh*(1-f)+yt*f
        pk=np.sin(a*30)*.0011*np.exp(-((v-.20)/.075)**2)*np.clip(c+.25,0,1)  # gathered toe
        y=y+pk;x=x+pk*.6*np.sin(a);sag=.0016*np.sin(a*3+1+s)*np.sin(v*pi)+.0011*np.sin(a*5+v*7);x=x+sag*np.sin(a);z=z+sag*c
        if worn:x=x*(1+.05*np.sin(v*4+a));y=y-.007*np.sin(v*pi)*(.5+.5*np.sin(a*2+.6))-.004*v*(c<0)
        return np.stack([x,y-Ty,z],-1)
    P=sheet(up,73,31,mat,two=.0021);o=[]
    if worn>1: # the big toe has worked its way out: ragged hole, inner side of the toe
        c=P.P[P.F].mean(1);tx,tz=s*.009,zc+L/2-.013;an=np.arctan2(c[:,1]+.033,c[:,0]-tx);d=np.hypot((c[:,0]-tx),(c[:,1]+.034)*1.1)*(1+.16*np.sin(an*5)+.10*np.sin(an*9+1));P.F=P.F[~((d<.0165)&(c[:,2]>tz-.018))]
        for q in range(7):
            b=q/7*2*pi;r0=.0165;o.append(seg((tx+np.cos(b)*r0,-.034+np.sin(b)*r0*.9,tz+.008),(tx+np.cos(b+.2)*r0*.55,-.034+np.sin(b+.2)*r0*.5,tz+.013),.0005,ROPE,4,4,.002))
    o.append(P);a=np.linspace(0,2*pi,56)[:-1];x,z=outline(a);S=extr(np.c_[x*1.02,z],.0048,FELT if worn else SOLE,.0016,rot('x',pi/2),(0,-Ty-.0006,0));S.P[:,2]=S.P[:,2];o.append(S)
    # whip stitches where the upper is gathered on the sole
    if not worn:
        for q in np.linspace(0,2*pi,64)[:-1]:
            xx,zz=outline(np.array(q));o.append(seg((xx*1.012,-Ty+.0010,zc+(zz-zc)*1.008),(xx*1.005,-Ty+.0075,zc+(zz-zc)*1.004),.00055,'linen|efe4c8|.8|0|.3||.3',4,3))
    return o,P
def cuff(n=2600,seed=5,col=(.92,.86,.75)):
    r=np.random.RandomState(seed);t=r.rand(n)*2*pi;h=r.rand(n)*.016;c=np.cos(t);Q=np.c_[(.0232+.10*h)*np.sin(t),.0025-h,.001+(.0300+.10*h)*c];N=np.c_[np.sin(t),-.15+0*t,c*.95];return fur(Q,N,.013,FURM,.0010,.75,col=col,var=.12,seed=seed)
FLW=[(0,.062)]+[(.0088*np.cos(i*2*pi/5+.3),.062+.0088*np.sin(i*2*pi/5+.3)) for i in range(5)]+[(-.012+.012*i,.084-.002*abs(i-1)) for i in range(3)]
BL,WHT=(.10,.30,.80),(.97,.96,.93)
def flower_on(P,s):
    P.normals() if P.N is None else 0;o=[]
    from mathutils.bvhtree import BVHTree
    T=BVHTree.FromPolygons(P.P.tolist(),P.F.tolist());pts=[]
    for i,(x,z) in enumerate(FLW):h=T.ray_cast((s*x,.08,z),(0,-1,0));p=np.array(h[0]);n=np.array(h[1]);n=n if n[1]>0 else -n;pts.append(p+n*.0022)
    return balls(pts,.0024*1.9*.92,[BL if i==0 or i>5 else WHT for i in range(9)])
for nm,s in(('slipperL',1),('slipperR',-1)):
    o,P=slip(s);A(nm,o+[cuff(seed=5 if s>0 else 6)]+flower_on(P,s),.05,28)
o,P=slip(1);A('slipper_wip',o+[cuff()],.05,28)
o,P=slip(1);A('slipper_cut',o,.05,28)
o,P=slip(1,FELT,2);A('slipper_wornL',o,.05,28);o,P=slip(-1,FELT,1);A('slipper_wornR',o,.05,28)
# ---------------- mittens: origin = middle of the palm, fingers +y, thumb +x, palm +z ----------------
def mitt(mat):
    def f(u,v):
        a=u*2*pi;y=-.088+v*.178;w=np.interp(v,[0,.10,.30,.55,.80,.93,1],[.047,.044,.039,.046,.040,.026,.002]);d=np.interp(v,[0,.10,.30,.55,.80,.93,1],[.036,.033,.026,.024,.020,.014,.001]);x=w*np.sin(a);z=d*np.cos(a)+.006*np.sin(v*pi)*-1+.010*np.clip(v-.6,0,1)**1.5*3;n=.0016*np.sin(a*4+v*9)*(1-v);return np.stack([x+n*np.sin(a),y,z+n],-1)
    B=sheet(f,41,33,mat);T=rod([[.026,-.030,.004],[.045,-.012,.010],[.058,.010,.014],[.062,.028,.016],[.061,.040,.017]],[.020,.0200,.0185,.0150,.006],mat,16);return[B,T]
A('mitten_hide',(lambda M:M+[cuff_:=fur(np.c_[.047*np.sin(t),-.088+.008*r1,.036*np.cos(t)],np.c_[np.sin(t),-.8+0*t,np.cos(t)],.020,FURM,.0013,.4,col=(.42,.30,.21),var=.18,seed=2) for t,r1 in[(np.random.RandomState(1).rand(2200)*2*pi,np.random.RandomState(2).rand(2200))]]+[sheet(lambda u,v:np.stack([.0475*np.sin(u*2*pi)*1.01,-.070+v*.010,.0350*np.cos(u*2*pi)*1.02],-1),41,3,'leather|9a5a34|.7|0|.5||.3')]+balls([np.array([.012*k,-.045+.004*abs(k),.0335]) for k in range(-1,2)]+[np.array([0,-.030,.032])],.0034,[BL,WHT,BL,WHT]))(mitt('suede|d9bd90|.92|0|1||.16')),.08,28)
MB=mitt('suede|5b4230|.95|0|1||.16');A('mitten',MB+[fur(*scatter(p,n,3),.013,FURM,.0013,.35,comb=(0,1.6,0),col=(.40,.28,.19),var=.2,seed=8+n) for p,n in zip(MB,(5200,1300))]+[fur(np.c_[.047*np.sin(t),-.086+0*t,.036*np.cos(t)],np.c_[np.sin(t),-.6+0*t,np.cos(t)],.026,FURM,.0016,.3,col=(.90,.85,.76),seed=2) for t in[np.random.RandomState(4).rand(2000)*2*pi]]+[p.m(None,(0,0,.002)) for p in balls([np.array([.0095*np.cos(b),.012+.0095*np.sin(b),-.034]) for b in np.arange(4)*pi/2+.78]+[np.array([0,.012,-.035])],.0040,[WHT]*4+[BL])],.08,28)
# ---------------- snow goose, limp. Two holds. Real size about .68 m bill to tail ----------------
def leafF(w,l,mat,cup=.12,col=1):
    def f(u,v):
        a=(u-.5)*2;W=w*np.sin(np.clip(v*1.02+.10,0,1)*pi)**.55*(1-.25*v*0);return np.stack([a*W/2,-v*l,cup*w*(1-a*a)-.10*l*v*v],-1)
    return sheet(f,5,9,mat,col=col)
def goose(hold):
    """body frame: y down from the shoulders (0) to the tail (-.36); breast +z"""
    o={'body':[],'wingL':[],'wingR':[],'neck':[]}
    def bod(u,v):
        a=u*2*pi;y=.035-v*.355;r=np.interp(v,[0,.05,.16,.34,.55,.74,.88,.96,1],[.012,.030,.054,.074,.076,.056,.032,.018,.004]);br=np.interp(v,[0,.15,.35,.6,1],[.0,.014,.020,.008,-.006]);x=r*np.sin(a)*1.02;z=r*np.cos(a)*(.92+.10*(np.cos(a)>0))+br;n=.0022*np.sin(a*3+v*9)+.0016*np.sin(a*7-v*13);return np.stack([x*(1+n*8),y,z+n],-1)
    B=sheet(bod,45,41,WH);o['body'].append(B);B.normals()
    # contour feathers laid like roof tiles, only a hint: short, on back, flanks and belly
    r=np.random.RandomState(3);Q,N=scatter(B,620,5,lambda c,n:1.*(c[:,1]<-.03));base=leafF(.019,.030,WH,.10)
    for q,n in zip(Q,N):
        d=np.array([0,-1.,0]);d=d-n*(d@n);d/=np.linalg.norm(d)+1e-9;s=np.cross(-d,n);M=np.stack([s,-d,n],1);k=.75+.5*r.rand();c=.93+.10*r.rand();p=base.copy();p.P=(p.P*k)@M.T+q+n*.0004;p.col=p.col*np.array([c,c*.995,c*.975]);sh=(p.P-q)@n;p.tag(noocc=1,fixN=n*.92+d*.25);o['body'].append(p)
    for i in range(9): # tail fan
        a=(i-4)*.13;p=leafF(.030,.095,WH,.10);p.m(eu(.25,0,a),(np.sin(a)*.02,-.285,-.012-.001*abs(i-4)));p.tag(noocc=1,fixN=np.array([0,.1,-1.]));o['body'].append(p)
    for s in(1,-1): # legs trail, toes closed
        o['body'].append(rod([[s*.026,-.255,.020],[s*.031,-.315,.030],[s*.030,-.362,.026]],[.0085,.0050,.0045],ORG,8))
        for k in(-1,0,1):o['body'].append(rod([[s*.030,-.362,.026],[s*.030+k*.007,-.385,.031],[s*.030+k*.010,-.408,.028]],[.0040,.0030,.0014],ORG,6))
        o['body'].append(sheet(lambda u,v:np.stack([s*.030+(u-.5)*.020*v,-.364-.034*v*(1-.25*(2*u-1)**2),.028+.003*v],-1),6,4,ORG,two=.0008))
    # wings: arm + hand bones, three layers of quills. spread 0 folded .. 1 fallen open
    sp=.42 if hold=='neck' else 1.0
    for s,nm in((1,'wingR'),(-1,'wingL')):
        W=[]
        def quill(root,ang,l,w,m,lay,cup=.10):
            p=leafF(w,l,m,cup);p.m(eu(-.05-.02*lay,0,0));MM=eu(0,s*(1.25-.95*sp),0)@eu(0,0,s*ang);p.m(MM,root);fn=MM@np.array([0,0,1.]);p.tag(noocc=1,fixN=fn,minao=.80+.05*lay);W.append(p)
        L1=.155;elb=np.array([s*(.015+.055*sp),-.055+.0*sp,-.010]);wr=elb+np.array([s*(.030+.085*sp),-.085+.045*sp,-.004])
        for i in range(10): # secondaries
            u=i/9;quill(elb*(1-u)+wr*u+[0,0,-.003*u],.10+.10*u+.10*sp*u,.170+.015*np.sin(u*3),.030,WH,0)
        for i in range(9): # primaries, black
            u=i/8;quill(wr+np.array([s*.018*u*sp,-.022*u,-.0045-.0012*i]),.22+u*(.10+.62*sp),.235-.055*u,.026,BKF if i>0 else WH,1)
        for i in range(9):u=i/8;quill(elb*(1-u)+wr*u+[0,.006,.006],.10+.16*u*sp,.100,.026,WH,2)
        for i in range(10):u=i/9;quill(elb*(1-u)+wr*u+[0,.014,.011],.08+.2*u*sp,.055,.022,WH,3)
        for i in range(7):u=i/6;quill(wr+np.array([s*.014*u*sp,-.016*u,.006]),.2+.5*u*sp,.075,.020,WH if i<4 else BKF,3)
        W.append(rod([[s*.045,-.005,.004],elb+[0,.010,.004],wr+[0,.008,.002],wr+[s*.02*sp,-.04,0]],[.026,.022,.014,.005],WH,14,flat=.75));o[nm]=W
    # neck: from the shoulders up (hold neck) or hanging (hold feet); head last
    if hold=='neck':C=[[0,-.005,.010],[0,.045,.006],[0,.105,.001],[0,.160,0],[0,.195,.008],[.003,.212,.030],[.006,.203,.055],[.008,.178,.068]]
    else:C=[[0,-.005,.010],[.002,.045,.020],[.006,.095,.024],[.012,.145,.018],[.017,.190,.010],[.018,.222,.010]]
    C=np.array(C);t=np.linspace(0,1,len(C));T=np.linspace(0,1,44);from scipy.interpolate import CubicSpline
    P=CubicSpline(t,C)(T);R_=np.interp(T,[0,.14,.35,.7,.93,1],[.044,.029,.0205,.0170,.0165,.0185]);nk=rod(P,R_,WH,20);o['neck'].append(nk)
    d=P[-1]-P[-3];d/=np.linalg.norm(d);up=np.array([0,0,1.]) if hold=='neck' else np.array([0,0,1.]);x=np.cross(up,d);x/=np.linalg.norm(x);z=np.cross(d,x);M=np.stack([x,z,d],1) # columns: right, crown, bill direction
    H=lump(1,WH,3,0);H.P=H.P*[.0200,.0215,.030];H.P=H.P@M.T+P[-1]+d*.014;o['neck'].append(H)
    bl=rod([[0,-.002,.036],[0,-.004,.052],[0,-.007,.068],[0,-.009,.075]],[.0135,.0110,.0070,.0030],ORG,14,flat=.8);bl.P=bl.P@M.T+P[-1];o['neck'].append(bl);gr=rod([[.0,-.0055,.045],[0,-.0085,.066]],[.0108,.0068],'paint|3a2622|.6|0|0||.4',10,flat=.18);gr.P=(gr.P+[0,-.001,0])@M.T+P[-1];o['neck'].append(gr)
    for s in(1,-1): # closed eye: a small dark crease
        e=rod([[s*.0192,.0040,.018],[s*.0197,.0025,.022],[s*.0190,.0042,.026]],[.0006,.0011,.0006],'paint|2a211d|.6|0|0||.4',6);e.P=e.P@M.T+P[-1];o['neck'].append(e)
    # to the grip frame
    if hold=='neck':f=lambda P:P-np.array([0,.160,0]);piv=(0,0,0)
    else:f=lambda P:(P*[1,1,1]+[0,.345,-.024])*[1,-1,-1]*[1,1,1]  # turned upside down about x
    FL=np.array([1,-1,-1]) if hold=='feet' else np.array([1,1,1])
    for k in o:
        for p in o[k]:
            p.P=f(p.P)
            if getattr(p,'fixN',None) is not None:q=np.asarray(p.fixN)*FL;p.fixN=q/np.linalg.norm(q)
    return o
for h,n in(('neck','goose'),('feet','goose_feet')):
    G=goose(h);allp=[p for k in G for p in G[k]]
    for k in G:A(f'{n}.{k}',G[k],.10,20,extra=[p for q in G if q!=k for p in G[q]][:60],crease=60)
# ---------------- fox trap, long-spring: same hinges and names as before (jawA, jawB, base, pan) ----------------
IR='plate|82766c|.58|.22|1|0|.45';ED='plate|b9b2a8|.35|.85|.5|0|.3'
A('trap.base',[box(.200,.007,.020,IR,(0,.0045,0),bev=.002),box(.020,.007,.150,IR,(0,.0075,0),bev=.002)]+[box(.007,.030,.022,IR,(s*.088,.018,0),bev=.0018) for s in(1,-1)]+[lathe([[0,-.006],[.0045,-.006],[.0045,.006],[0,.006]],ED,12,'x').m(None,(s*.088,.019,0)) for s in(1,-1)]+[box(.005,.004,.070,IR,(-.030,.0245,.046),eu(-.10,.35),bev=.001),box(.010,.018,.006,IR,(-.042,.015,.074),bev=.0015)],.08,28,0)
for s,n in((1,'jawA'),(-1,'jawB')):
    a=np.linspace(0,pi,30);P=np.c_[-.080*np.cos(a),.001+0*a,s*(.004+.076*np.sin(a)**.80)];J=rod(P,.0046,IR,8,flat=1.7);E_=rod(P*[.965,1,.965]+[0,.0052,0],.0011,ED,5);A('trap.'+n+'@0,.018,0',[J,E_],.05,20)
A('trap.pan',[lathe([[0,.0292],[.024,.0292],[.0275,.0300],[.0280,.0282],[.024,.0272],[0,.0272]],'plate|8f8478|.45|.7|.6|0|.12',28),seg((0,.006,0),(0,.028,0),.0032,IR),box(.012,.0022,.050,IR,(-.012,.0262,.018),eu(0,-.5),bev=.0006)],.06,24,0)
for s,n in((1,'springA'),(-1,'springB')): # two leaves joined at the outer bend; the upper one lifts when the trap closes
    lo=sheet(lambda u,v:np.stack([s*(.090+.150*u),.0035+.004*np.sin(u*pi),(v-.5)*(.022-.004*u)],-1),14,5,IR,two=.0026);A('trap.'+n+'lo',[lo,rod([[s*.238,.0035,-.010],[s*.246,.010,0],[s*.238,.0165,.010]],.0042,IR,8)],.05,20,0)
    up=sheet(lambda u,v:np.stack([s*(-.150*u),.0010+.006*np.sin(u*pi),(v-.5)*(.018+.004*u)],-1),14,5,IR,two=.0026);A('trap.'+n+f'up@{s*.240},.0155,0',[up,ring(.0125,.0032,IR,(s*-.152,.0015,0),n=18)],.05,20)
CH=[]
for i in range(19):
    t=np.array([.262+i*.0185,.006,.022*np.sin(i*.6)]);r=circ(1,14)*[[.0125,0,.0078]];CH.append(rod((r@(rot('x',(i%2)*pi/2+.3)).T)+t,.0024,IR,6,caps=False))
CH+=[ring(.022,.0036,IR,(.622,.006,-.02))];A('trap.chain',CH,.05,20,0)
A('bait',[lump(.019,'suede|8e3f36|.45|0|1.2|0|.06',3,.20,3,seed=3,k=(1.25,.75,1)),lump(.012,'suede|a85348|.45|0|1|0|.06',2,.2,3,seed=5,t=(.012,.007,.004)),lump(.010,'suede|e8d8c0|.5|0|.5|0|.06',2,.2,3,seed=6,t=(-.011,.007,-.003)),rod(circ(.0185,16)*[[1.2,1,.95]]+[0,.002,0],.0008,ROPE,5)],.05)
# ---------------- wood for the stove, hauled ----------------
def sticks(n,L,R0,seed,w=5):
    r=np.random.RandomState(seed);o=[];pos=[];k=0;row=0
    while k<n:
        c=max(2,w-row)
        for i in range(c):
            if k>=n:break
            pos.append(((i-(c-1)/2)*R0*2.05+r.randn()*.006,R0*(1+row*1.72)));k+=1
        row+=1
    for i,(x,y) in enumerate(pos):
        q=R0*(.78+.4*r.rand());l=L*(.80+.32*r.rand());z0=(r.rand()-.5)*.14*L;t=np.linspace(-1,1,7);bx,by=r.randn(2)*.014;o.append(rod(np.c_[x+bx*(1-t*t),y+by*(1-t*t)*.5,z0+t*l/2],[q,q*.96,q*1.04,q*.9],DRIFT if r.rand()<.75 else 'wood|a38f78|.95|0|1.2||.7',11,noise=.07,col=.78+.3*r.rand(),seed=seed*31+i))
        if r.rand()<.4:o.append(rod([[x,y+q*.6,z0+l*.2],[x+.03,y+q+.03,z0+l*.24],[x+.035,y+q+.065,z0+l*.27]],[q*.35,q*.25,q*.12],DRIFT,7,noise=.08))
    return o,max(p[1] for p in pos)+R0
def lash(z,w,h,y0,r=.0065):
    a=np.linspace(0,2*pi,40);return[rod(np.c_[w*np.sin(a)*(1+.03*np.sin(a*3)),y0+h/2+h/2*np.cos(a),z+.012*k+.004*np.sin(a*2)],r,ROPE,7) for k in(-1,1)]
def wsled():
    W_='wood|b98a5c|.85|0|1||.8';o=[]
    for s in(-1,1):
        z=np.array([-.62,-.2,.25,.50,.63,.70]);y=np.array([.020,.016,.018,.040,.105,.185]);o.append(rod(np.c_[0*z+s*.20,y,z],.016,W_,8,flat=1.6))
        for q in(-.48,-.05,.36):o+=[box(.024,.105,.036,W_,(s*.195,.070,q),bev=.005),ring(.022,.004,ROPE,(s*.195,.115,q),n=12,s=5)]
        o.append(rod(np.c_[[s*.19]*4,[.128,.126,.130,.180],[-.60,0,.45,.68]],.012,W_,8))
    o+=[box(.44,.012,.070,W_,(0,.140,q),eu(0,(R.rand()-.5)*.06),bev=.003,wob=.0015) for q in np.linspace(-.55,.50,8)]+[seg((-.20,.185,.695),(.20,.185,.695),.013,W_,8)]
    return o
S_,h=sticks(13,1.05,.045,4,5);S_=[p.m(None,(0,.148,-.03)) for p in S_];A('wood_sled',wsled()+S_+lash(-.34,.262,h*1.04,.128)+lash(.24,.258,h*1.04,.128)+[seg((.05,.148+h+.02,-.34),(.02,.148+h+.02,.24),.0055,ROPE,6,8,.01),ring(.018,.0045,ROPE,(0,.190,.712),'z',14)],.3,26,0)
S_,h=sticks(8,.80,.040,9,4);A('wood_bundle',[p.m(None,(0,-h-.012,0)) for p in S_]+[p.m(None,(0,-h-.012,0)) for p in lash(-.20,.19,h*1.05,0)+lash(.20,.185,h*1.05,0)]+[rod([[0,.006,-.20],[.0,.050,-.10],[0,.062,0],[0,.050,.10],[0,.006,.20]],.0075,ROPE,8)],.25,24)
# ---------------- sound-cue props ----------------
A('bead_tin',[lathe([[0,0],[.043,0],[.0445,.002],[.0445,.021],[.0455,.0225],[.0435,.0225],[.0430,.021],[.0425,.004],[0,.004]],TIN,40)]+balls([np.array([.034*np.sqrt(a)*np.cos(b),.0065+.0035*c,.034*np.sqrt(a)*np.sin(b)]) for a,b,c in np.random.RandomState(3).rand(190,3)*[1,6.28,1]],.0024,[[WHT,BL,(.80,.14,.10),WHT][i%4] for i in range(190)],0),.05,24,0)
for s,n in((1,'bladeA'),(-1,'bladeB')):
    pr=[[-.0045,0],[.0045,0],[.0055,.030],[.0042,.070],[.0,.098],[-.0030,.070]];bl=extr(np.array(pr)*[1,1],.0020,'plate|d0d4d6|.28|.9|.3||.3',.0005,None,(0,.004,s*.0011));hd=rod([[0,.002,s*.0011],[s*-.006,-.022,s*.001],[s*-.014,-.040,0]],.0030,BLACK,8);rg=rod(circ(1,26,(0,0,0),'z')*[[.0135,.0185,0]]+[s*-.018,-.057,0],.0029,BLACK,8,caps=False);A('scissors.'+n+'@0,0,0',[bl,hd,rg],.04,20)
A('scissors.pin',[lathe([[0,-.003],[.0035,-.003],[.0035,.003],[0,.003]],BRASS,12,'z')],.02)
A('nail',[lathe([[0,0],[.0035,0],[.0035,-.0012],[.0016,-.002],[.0016,-.058],[0,-.063]],'plate|9a9a98|.4|.85|.3||.3',10)],.02)
A('snow_dust',[(lambda P:P)(sheet(lambda u,v:(lambda a,b,e:np.stack([a*.011*(1+.12*np.sin(b*5+1))*np.sqrt(np.clip(1-b*b*.92,0,1)),.0014*np.clip(1-a*a,0,1)**.7*np.clip(1-b*b,0,1)**.5*(1+.25*np.sin(a*5+b*11)*np.sin(b*17)),b*.055],-1))((u-.5)*2,(v-.5)*2,0),17,41,'snow|f4f8ff|.9|0|1||.12'))],.02)
K.save('../out/props2.glb')
