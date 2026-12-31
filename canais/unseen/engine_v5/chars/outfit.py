# Garments: body-derived shells -> Catmull-Clark -> cloth simulation -> tailored details laid on the simulated surface.
import numpy as np,bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from mh import *
import body as bd,paint as pt,blend
C=bd.C;NB=len(BONES);TF=F[FG=='helper-tights'];TV=group('helper-tights')
hx=lambda c:pt.lin(c)
def cc(P,A,F):
    """Catmull-Clark: P positions, A linear attributes (n,k), quads F"""
    n=len(P);e=np.sort(np.concatenate([F[:,[i,(i+1)%4]] for i in range(4)]),1);ue,inv,cnt=np.unique(e,axis=0,return_inverse=True,return_counts=True);inv=inv.reshape(4,-1).T;m=len(F)
    fp=P[F].mean(1);fa=A[F].mean(1);es=np.zeros((len(ue),3));np.add.at(es,inv.ravel(),np.repeat(fp,4,0));mid=P[ue].mean(1);bnd=cnt==1;ep=np.where(bnd[:,None],mid,(mid*2+es)/4);ea=A[ue].mean(1)
    deg=np.bincount(ue.ravel(),minlength=n)[:,None];Q=np.zeros((n,3));np.add.at(Q,F.ravel(),np.repeat(fp,4,0));fd=np.maximum(np.bincount(F.ravel(),minlength=n)[:,None],1);Q/=fd;Rm=np.zeros((n,3));np.add.at(Rm,ue.ravel(),np.repeat(mid,2,0));Rm/=np.maximum(deg,1)
    vp=(Q+2*Rm+(deg-3)*P)/np.maximum(deg,1);b=np.zeros(n,bool);b[ue[bnd].ravel()]=True;bm=np.zeros((n,3));np.add.at(bm,ue[bnd].ravel(),np.repeat(mid[bnd],2,0));vp[b]=P[b]*.5+bm[b]*.25
    P2=np.r_[vp,ep,fp];A2=np.r_[A,ea,fa];E=n+inv;c=n+len(ue)+np.arange(m)
    F2=np.concatenate([np.c_[F[:,i],E[:,i],c,E[:,(i-1)%4]] for i in range(4)]);return P2,A2,F2
def compact(P,A,F):
    q,inv=np.unique(F,return_inverse=True);return P[q],A[q],inv.reshape(F.shape)
def qn(P,F):return normals(P,F)
def loops(F):
    """ordered boundary loops"""
    from collections import Counter
    c=Counter();d={}
    for f in F:
        for i in range(4):c[frozenset((f[i],f[(i+1)%4]))]+=1
    for f in F:
        for i in range(4):
            a,b=f[i],f[(i+1)%4]
            if c[frozenset((a,b))]==1:d[a]=b
    L=[]
    while d:
        s=next(iter(d));l=[s];x=d.pop(s)
        while x!=s and x in d:l.append(x);x=d.pop(x)
        L.append(l)
    return L
class Out:
    def __init__(s):s.tag='';s.G=[];s.P=[];s.N=[];s.UV=[];s.T=[];s.K=[];s.W=[];s.n=0
    def add(s,P,F,W,col,sm=0.,N=None,uv=None,ao=None,uvs=1.):
        P=np.asarray(P,float);F=np.asarray(F);T=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]] if F.shape[1]==4 else F
        T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
        if N is None:
            N=np.zeros_like(P);g=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
            for k in range(3):np.add.at(N,T[:,k],g)
            N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
        if uv is None:uv=np.c_[P[:,0]+P[:,2]*.7,P[:,1]+P[:,2]*.7]
        c=np.asarray(col,float);c=np.tile(c,(len(P),1)) if c.ndim==1 else c
        s.P.append(P);s.N.append(N);s.UV.append(np.asarray(uv)*9*uvs);s.T.append(T+s.n);s.K.append(np.c_[np.clip(c,0,1),np.broadcast_to(sm,len(P))]);s.W.append(W);s.G.append(s.tag);s.n+=len(P)
    def cull(s,lower,upper,back=.022,gap=.055,margin=.012,keep=.004):
        """remove the hidden part of an inner layer and push the rest under the outer one, so nothing can poke through in any pose"""
        U=[i for i,g in enumerate(s.G) if g==upper];L=[i for i,g in enumerate(s.G) if g==lower]
        if not U or not L:return
        o=np.r_[0,np.cumsum([len(p) for p in s.P])];P=np.concatenate([s.P[i] for i in U]);k=np.r_[0,np.cumsum([len(s.P[i]) for i in U])];T=np.concatenate([s.T[i]-o[i]+k[j] for j,i in enumerate(U)]);bv=BVHTree.FromPolygons(P.tolist(),T.tolist());nc=0
        for i in L:
            X=s.P[i].copy();N=s.N[i];cov=np.zeros(len(X),bool)
            for v in range(len(X)):
                n=N[v];n=n/(np.linalg.norm(n)+1e-9);h=bv.ray_cast(Vector(X[v]-n*back),Vector(n),back+gap)
                if h[0] is None:continue
                g=h[3]-back;a=np.cross(n,[0,1.,.01]);a/=np.linalg.norm(a)+1e-9;b=np.cross(n,a);cov[v]=all(bv.ray_cast(Vector(X[v]-n*back+d*margin),Vector(n),back+gap)[0] is not None for d in(a,-a,b,-b))
                if g<keep:X[v]=X[v]+n*(g-keep)
            s.P[i]=X;t=s.T[i]-o[i];m=~cov[t].all(1);nc+=(~m).sum();s.T[i]=s.T[i][m]
        print('   cull',lower,'under',upper,int(nc),'tris')
    def done(s):return dict(P=np.concatenate(s.P),N=np.concatenate(s.N),UV=np.concatenate(s.UV),T=np.concatenate(s.T),K=np.concatenate(s.K),W=np.concatenate(s.W))
class Tailor:
    def __init__(s,o):
        s.o=o;s.cfg=o['cfg'];s.V=o['V'];s.J=o['J'];s.out=Out();s.r=np.random.default_rng(5);V=s.V
        # smooth mannequin
        S=smooth(V,6);s.S=S;s.SN=normals(S,F)
        s.hipy=s.J['pelvis'][1];s.hipc=np.array([0,s.hipy,S[TV][(abs(C[TV,1]-.10)<.02)&(abs(C[TV,0])<.2),2].mean()])
        s.legy=s.J['calf_l'][1];s.ank=s.J['foot_l'][1];s.bones={};s.nb=NB
        yb=min(s.legy,s.hipy*.5);R=.065
        for i in range(8):
            a=2*np.pi*i/8;d=np.array([np.sin(a),0,np.cos(a)]);p=s.hipc+d*R*np.array([1.1,0,.8])
            s.bones[f'sk{i}a']=('pelvis',p);s.bones[f'sk{i}b']=(f'sk{i}a',np.array([p[0]*1.3,yb,s.hipc[2]+(p[2]-s.hipc[2])*1.3]))
        s.nb=NB+16;s.SW=np.zeros((len(V),s.nb));s.SW[:,:NB]=smooth(WT,3)
    def skirtw(s,P):
        """weights for free-hanging cloth below the hip"""
        W=np.zeros((len(P),s.nb));d=P-s.hipc;a=(np.arctan2(d[:,0]/1.1,d[:,2]/.8)/(2*np.pi)*8)%8;i=np.floor(a).astype(int)%8;f=a-np.floor(a);yb=s.bones['sk0b'][1][1];k=pt.ss(s.hipy+.02,s.hipy-.10,P[:,1]);g=pt.ss(yb+.09,yb-.09,P[:,1]);r=np.arange(len(P))
        for j,w in((i,1-f),((i+1)%8,f)):W[r,NB+j*2]+=k*w*(1-g);W[r,NB+j*2+1]+=k*w*g
        W[:,BI['pelvis']]=1-k;return W
    def shell(s,sel,ease,sub=1,sm=2,V=None):
        f=TF[sel];P=s.S+s.SN*ease[:,None];P,A,f=compact(P,np.c_[s.SW,C],f)
        for _ in range(sub):P,A,f=cc(P,A,f)
        if sm:P=smooth(P,sm,adj(f,len(P)))
        return P,A[:,:s.nb],f,A[:,s.nb:]
    def collider(s,grow=.004,legs=0.):
        f=F[(FG=='body')];V=s.S.copy();return V+s.SN*(grow+legs*pt.ss(-.05,-.30,C[:,1]))[:,None],f
    def sim(s,items,frames=34,extra=()):
        """items: list of dict(P,F,pin(0..1),shrink,stiff,mass) simulated one after another, each colliding with the mannequin + previous"""
        R=[]
        for it in items:
            blend.reset();sc=bpy.context.scene;sc.gravity=(0,0,-9.81);cv,cf=s.collider(it.get('grow',.004),it.get('legs',0.));b=blend.obj('body',cv,cf);b.modifiers.new('c','COLLISION');b.collision.thickness_outer=.002;b.collision.cloth_friction=8
            for P,Fx in R:
                pass
            g=blend.obj('g',it['P'],it['F']);vg=g.vertex_groups.new(name='pin')
            for i,w in enumerate(it['pin']):
                if w>.01:vg.add([i],float(w),'REPLACE')
            m=g.modifiers.new('cl','CLOTH');c=m.settings;c.quality=it.get('q',6);c.mass=it.get('mass',.35);st=it.get('stiff',18);c.tension_stiffness=st;c.compression_stiffness=st*.6;c.shear_stiffness=st*.4;c.bending_stiffness=it.get('bend',1.2);c.vertex_group_mass='pin';c.pin_stiffness=1;c.shrink_min=it.get('shrink',0);c.air_damping=2;c.tension_damping=12;c.compression_damping=12;c.shear_damping=12
            m.collision_settings.distance_min=.004;m.collision_settings.collision_quality=2;m.collision_settings.use_self_collision=False
            m.point_cache.frame_start=1;m.point_cache.frame_end=frames
            for fr in range(1,frames+1):sc.frame_set(fr)
            e=g.evaluated_get(bpy.context.evaluated_depsgraph_get());X=np.zeros(len(it['P'])*3);e.data.vertices.foreach_get('co',X);X=blend.fromb(X.reshape(-1,3));R.append((X,it['F']))
        return [x for x,_ in R]
def decimate(P,F,target):
    blend.reset();g=blend.obj('d',P,F);nt=sum(len(p.vertices)-2 for p in g.data.polygons)
    m=g.modifiers.new('d','DECIMATE');m.ratio=min(1,target/nt);m.use_collapse_triangulate=True;e=g.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    X=np.zeros(len(e.vertices)*3);e.vertices.foreach_get('co',X);t=np.array([list(p.vertices) for p in e.polygons]);return blend.fromb(X.reshape(-1,3)),t
class Srf:
    """queries against a finished garment surface"""
    def __init__(s,P,F,W,N=None):
        s.P=P;s.T=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]] if F.shape[1]==4 else F;s.W=W;s.b=BVHTree.FromPolygons(P.tolist(),s.T.tolist());s.N=normals(P,F) if N is None else N
    def _g(s,i,q):
        a,b,c=s.P[s.T[i]];M=np.stack([b-a,c-a],1);x,_,_,_=np.linalg.lstsq(M,q-a,rcond=None);w=np.clip(np.array([1-x.sum(),x[0],x[1]]),0,1);w/=w.sum();n=w@s.N[s.T[i]];return q,n/(np.linalg.norm(n)+1e-9),w@s.W[s.T[i]]
    def near(s,p):
        q,n,i,d=s.b.find_nearest(Vector(p));return s._g(i,np.array(q))
    def ray(s,o,d,far=5.):
        q,n,i,_=s.b.ray_cast(Vector(o),Vector(d),far);return None if q is None else s._g(i,np.array(q))
    def front(s,x,y,z=.6):return s.ray((x,y,z),(0,0,-1)) or s.near((x,y,.15))
def grid(m,n,close=False):
    q=[(a*n+b,((a+1)%m)*n+b,((a+1)%m)*n+b+1,a*n+b+1) for a in range(m if close else m-1) for b in range(n-1)];return np.array(q)
def orient(P,F,refN):
    g=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]);return F[:,::-1] if (g*refN[F].mean(1)).sum()<0 else F
def T_tint(s,P,c,am=.16,f=9.,seed=3):
    if callable(c):c=np.asarray(c(P))
    c=pt.lin(c) if not isinstance(c,np.ndarray) else c;n=pt.fbm(P[None],f,4,seed)[0];n2=pt.noise(P[None],140,seed+5)[0];return np.clip(c*(1+am*2*(n-.5)+.10*(n2-.5))[:,None],0,1)
def T_piece(s,P,W,col,m,n,sm=0,refN=None,close=False,uvs=1.):
    P=np.asarray(P);F=grid(m,n,close);
    if refN is not None:F=orient(P,F,np.asarray(refN))
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P.reshape(m,n,3)[:,n//2],axis=0),axis=1))];X=np.linalg.norm(P.reshape(m,n,3)-P.reshape(m,n,3)[:,:1],axis=2);uv=np.stack([X.ravel(),np.repeat(L,n)],1);s.out.add(P,F,np.asarray(W),T_tint(s,P,col),sm,uv=uv,uvs=uvs)
def T_strip(s,srf,pts,dirs,widths,col,off=.004,n=5,prof=None,sm=0,roll=0.,thick=.004,uvs=1.):
    """cloth strip laid on a surface; pts inner edge, dirs in-surface direction, widths per point"""
    P=[];W=[];R=[];us=np.linspace(0,1,n)
    for p,d,w in zip(pts,dirs,widths):
        for u in us:
            q,nn,ww=srf.near(p+d*w*u);h=off+roll*np.exp(-(u/.22)**2)*min(1,w/.03);P.append(q+nn*h);W.append(ww);R.append(nn)
        q,nn,ww=srf.near(p+d*(w+.0015));P.append(q+nn*(off-thick));W.append(ww);R.append(nn)
    T_piece(s,P,W,col,len(pts),n+1,sm,R,uvs=uvs)
def T_button(s,srf,p,r,col,sm=.75,q=None,seg=9):
    q,n,w=srf.near(p) if q is None else q;e=np.cross(n,[0,1,0]);e/=np.linalg.norm(e)+1e-9;f=np.cross(n,e);P=[];pr=[(1,0),(1.02,.35),(.80,.55),(.60,.42),(0.02,.5)]
    for a in range(seg):
        t=2*np.pi*a/seg
        for rr,h in pr:P.append(q+n*(.003+h*r*.7)+(e*np.cos(t)+f*np.sin(t))*r*rr)
    P=np.array(P);F=orient(P,grid(seg,len(pr),True),np.tile(n,(len(P),1)));s.out.add(P,F,np.tile(w,(len(P),1)),pt.lin(col),sm)
def T_band(s,srf,c,ax,h0,h1,col,off=.004,seg=40,n=4,R=.4,sm=0,tuck=True,az=None,w=None,e1=None,thick=.005,wave=None):
    """ring around an axis: shoots rays from the axis outwards to the garment"""
    ax=np.asarray(ax,float)/np.linalg.norm(ax);e1=np.cross(ax,[0,0,1.] if abs(ax[2])<.9 else [1.,0,0]) if e1 is None else e1;e1=e1/np.linalg.norm(e1);e2=np.cross(ax,e1);P=[];W=[];N=[];hs=np.linspace(h0,h1,n)
    for a in range(seg):
        t=2*np.pi*a/seg;d=e1*np.cos(t)+e2*np.sin(t);row=[]
        for h in hs:
            o=c+ax*h;g=srf.ray(o,d,R);g=g or srf.near(o+d*.05);row.append((g[0]+d*(off+(wave(t,h) if wave else 0)),g[2]))
        P+= [row[0][0]-d*thick]+[x for x,_ in row]+[row[-1][0]-d*thick];W+=[row[0][1]]+[x for _,x in row]+[row[-1][1]];N+=[d]*(n+2)
    T_piece(s,P,W,col,seg,n+2,sm,N,close=True)
def neck_ring(s,y,grow,seg=36,drop=0.):
    """points around the neck at height y (world, tilted with the neck)"""
    a0=s.J['neck_01'];a1=s.J['head'];P=[];D=[]
    if not hasattr(s,'nk'):
        s.nk=Srf(s.V,F[(FG=='body')],s.SW,s.SN)
    for a in range(seg):
        t=2*np.pi*a/seg;d=np.array([np.sin(t),0,np.cos(t)]);yy=y+drop*np.cos(t);k=(yy-a0[1])/(a1[1]-a0[1]);o=a0+(a1-a0)*k;o[1]=yy;g=s.nk.b.ray_cast(Vector(o),Vector(d),.2);r=(np.linalg.norm(np.array(g[0])-o) if g[0] is not None else .06);P.append((o,d,min(r,.115)));D.append(d)
    r=np.array([p[2] for p in P]);
    for _ in range(3):r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
    return np.array([p[0]+p[1]*(x+grow) for p,x in zip(P,r)]),np.array(D)
def T_collar_tube(s,prof,col,sm=0,seg=36,drop=-.012,uvs=1.,gap=None,rib=0,vis='rise'):
    """prof: list of (height above neck base, grow)"""
    y0=s.J['neck_01'][1];P=[];N=[];rg=[neck_ring(s,y0+h,g,seg,drop) for h,g in prof]
    top_=int(np.argmax([h for h,_ in prof]))
    for a in range(seg):
        for j,(R,D) in enumerate(rg):P.append(R[a]+D[a]*(rib*(1 if a%2 else -1)));N.append(D[a]*(1 if (j<=top_)==(vis=='rise') else 0))
    P=np.array(P);W=np.zeros((len(P),s.nb));k=np.clip(pt.ss(y0-.005,s.J['head'][1]+.02,P[:,1])*.55,0,1);W[:,BI['neck_01']]=.55+.45*0;W[:,BI['spine_03']]=.45*(1-k);W[:,BI['head']]=k*.45;T_piece(s,P,W,col,seg,len(prof),sm,N,close=True,uvs=uvs)
def weave(kind,n=256):
    y,x=np.mgrid[0:n,0:n].astype(float);r=np.random.default_rng(1);nz=pt.ni.gaussian_filter(r.normal(0,1,(n,n)),1.1,mode='wrap')*1.6;P=n//32
    if kind=='knit':q=2*np.pi*x/(n/12);H=np.abs(np.sin(q/2))*.8+.4*np.sin(2*np.pi*(y/(n/24)+np.abs(((x/(n/12))%1)-.5)))
    elif kind=='herringbone':b=((x//(n/8))%2)*2-1;H=np.sin(2*np.pi*(x*b+y)/(n/32))*.8
    elif kind in('fur','hide'):
        q=pt.ni.gaussian_filter(r.normal(0,1,(n,n)),(2.6,1.3) if kind=='fur' else (5,4),mode='wrap');q/=q.std();q2=pt.ni.gaussian_filter(r.normal(0,1,(n,n)),(30,9),mode='wrap');q2/=q2.std();H=q*(.62 if kind=='fur' else .3)+q2*(.10 if kind=='fur' else .35)
    elif kind=='plaid':
        a=lambda t:((t//(n/8))%2)*.5+((t%(n/2))<n/26)*.9;H=np.sin(2*np.pi*(x+y)/(n/40))*.25+(a(x)+a(y)-1.)*1.5
    elif kind=='plain':H=np.sin(2*np.pi*x/(n/40))*.5+np.sin(2*np.pi*y/(n/40))*.5
    else:H=np.sin(2*np.pi*(x+y)/(n/36))*.8+.2*np.sin(2*np.pi*(x-y)/(n/64))
    am=dict(herringbone=.10,knit=.10,fur=.13,hide=.10,plaid=.26).get(kind,.09);A=np.clip((.5+am*H*.5+.045*nz),0,1);m_=np.hypot(np.minimum(x,n-x),np.minimum(y,n-y));m_=pt.ss(5,9,m_);A=.5+(A-.5)*m_;H=H*m_;nz=nz*m_;A=(A*255).astype(np.uint8);h=H*.8+nz*.5;return np.repeat(A[...,None],3,2),pt.normal_from_height(np.tile(h,(1,1)),dict(knit=1.6,fur=.8,hide=.6).get(kind,.9))
def cr(pts,n):
    """Catmull-Rom resample to n points (uniform arc length)"""
    p=np.asarray(pts,float);p=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]];o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,12,endpoint=False):o.append(.5*((2*p[i])+(-p[i-1]+p[i+1])*t+(2*p[i-1]-5*p[i]+4*p[i+1]-p[i+2])*t*t+(-p[i-1]+3*p[i]-3*p[i+1]+p[i+2])*t**3))
    o.append(p[-2]);o=np.array(o);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return np.stack([np.interp(u,L,o[:,k]) for k in range(o.shape[1])],1)
class Suit(Tailor):
    def wy(s,cy):
        if not hasattr(s,'_wy'):
            m=TV[(abs(C[TV,0])<.012)&(C[TV,2]>.03)&(C[TV,1]>.02)];i=np.argsort(C[m,1]);s._wy=(C[m,1][i],s.S[m,1][i])
        return float(np.interp(cy,*s._wy))
    def torso(s,ease,ytop=.628,yhip=.05,sleeves=True,skirt=0,flare=None,hw=None,sub=1,wave=0):
        c=C[TF].mean(1);sel=(c[:,1]>yhip)&(c[:,1]<ytop)
        if not sleeves:sel&=(np.abs(c[:,0])<np.interp(c[:,1],[.3,.42,.50,.6],[.2,.165,.150,.140]))
        f=TF[sel];P=s.S+s.SN*ease[:,None];P,A,f=compact(P,np.c_[s.SW,C],f);nb=s.nb
        L=[(l,A[l,nb:].mean(0)) for l in loops(f)];hip=min(L,key=lambda x:x[1][1]+10*(abs(x[1][0])>.1))[0];neck=max(L,key=lambda x:x[1][1]-10*(abs(x[1][0])>.1))[0]
        yh=P[hip,1].mean();P[hip,1]=yh
        for _ in range(6):P[neck]=P[neck]*.5+(P[np.roll(neck,1)]+P[np.roll(neck,-1)])*.25;P[hip]=P[hip]*.5+(P[np.roll(hip,1)]+P[np.roll(hip,-1)])*.25
        P[hip,1]=yh
        if sleeves:
            for l,m in L:
                if abs(m[0])>.3:
                    sd='l' if m[0]>0 else 'r';ax=s.J['hand_'+sd]-s.J['lowerarm_'+sd];ax/=np.linalg.norm(ax);c0=P[l].mean(0);d=P[l]-c0;d-=(d@ax)[:,None]*ax;q=np.linalg.norm(d,axis=1);P[l]=c0+d/q[:,None]*(.5*q+.5*np.median(q))[:,None]
        if not sleeves:
            for l,m in L:
                if l is not hip and l is not neck:
                    for _ in range(5):P[l]=P[l]*.5+(P[np.roll(l,1)]+P[np.roll(l,-1)])*.25
        if skirt:
            n=max(2,int(round(skirt/.05)));prev=np.array(hip);d=P[hip]-s.hipc;d[:,1]=0;az=np.arctan2(d[:,0],d[:,2]);d/=np.linalg.norm(d,axis=1,keepdims=True)
            for k in range(1,n+1):
                u=k/n;X=P[hip]+d*(flare(u)*(1+wave*np.sin(az*9+1.3)))[:,None]-np.array([0,1,0])*skirt*u;Ak=A[hip].copy();Ak[:,nb+1]-=skirt*u;new=np.arange(len(P),len(P)+len(hip));P=np.r_[P,X];A=np.r_[A,Ak];f=np.r_[f,np.stack([prev,new,np.roll(new,-1),np.roll(prev,-1)],1)];prev=new
            # keep winding consistent
            f=np.where((np.arange(len(f))>=len(f)-n*len(hip))[:,None],f[:,::-1],f) if (lambda g:(g[:len(hip)]*d).sum()<0)((lambda q:np.cross(P[q[:,2]]-P[q[:,0]],P[q[:,3]]-P[q[:,1]]))(f[len(f)-n*len(hip):])) else f
        zc=s.hipc[2]
        if hw is not None:
            cen=P[f].mean(1);kill=(cen[:,2]>zc+.02)&(np.abs(cen[:,0])<np.array([hw(y) for y in cen[:,1]]));P,A,f=compact(P,A,f[~kill]);b=np.unique(np.concatenate([np.array(l) for l in loops(f)]));h=np.array([hw(y) for y in P[b,1]])
            m=(P[b,2]>zc+.02)&(np.abs(P[b,0])<h+.03)&(h>0)&(A[b,nb+1]<ytop-.012)&(P[b,1]>P[:,1].min()+.01);P[b[m],0]=np.sign(P[b[m],0]+1e-9)*h[m]
            fr=(P[:,2]>zc+.02)&(np.abs(P[:,0])<np.array([hw(y) for y in P[:,1]])+.07);fr[b]=False;Ad=adj(f,len(P))
            for _ in range(12):P[fr]=P[fr]*.4+(Ad@P)[fr]*.6
            bl=b[m]
            for _ in range(4):# even out the edge heights along the opening
                for l in loops(f):
                    l=np.array(l);on=np.isin(l,bl);q=(P[np.roll(l,1)]+P[np.roll(l,-1)])/2;P[l[on]]=P[l[on]]*.5+q[on]*.5
                P[bl,0]=np.sign(P[bl,0]+1e-9)*np.array([hw(y) for y in P[bl,1]])
        for _ in range(sub):P,A,f=cc(P,A,f)
        W=A[:,:nb];cc_=A[:,nb:];arm=((np.abs(cc_[:,0])>.17)&(cc_[:,1]>.2))|(np.abs(cc_[:,0])>.30);k=pt.ss(s.hipy+.09,s.hipy+.0,P[:,1])*(~arm);W=W*(1-k)[:,None]+s.skirtw(P)*k[:,None]
        return dict(P=P,F=f,W=W,C=cc_,U=s.guv(P,cc_))
    def guv(s,P,c):
        u=np.abs(np.arctan2(P[:,0],P[:,2]-s.hipc[2]+.02))*.17;U=np.c_[u,P[:,1]]
        for sd,sg in(('l',1),('r',-1)):
            a,b,e=s.J['upperarm_'+sd],s.J['lowerarm_'+sd],s.J['hand_'+sd];m=c[:,0]*sg>.12
            if not m.any() or c[m,1].min()>.35:continue
            ax=e-a;ax/=np.linalg.norm(ax);el=a+ax*((b-a)@ax);d=P-a;t=d@ax;bow=(b-el)[None]*np.clip(1-np.abs(t-(b-a)@ax)/((e-a)@ax*.55),0,1)[:,None];d=d-t[:,None]*ax-bow;r=np.array([0,1,0])-ax*ax[1];r/=np.linalg.norm(r);q=np.cross(ax,r);an=np.abs(np.arctan2(d@q,d@r))*.055;k=pt.ss(.165,.235,c[:,0]*sg)[:,None]*((c[:,1]>.2)|(c[:,0]*sg>.3))[:,None];U=U*(1-k)+np.c_[an,.9-t]*k
        return U
    def wp(s,P,cx):
        w=np.zeros(len(P))
        for sd,sg in(('l',1),('r',-1)):
            h,e=s.J['hand_'+sd],s.J['lowerarm_'+sd];ax=(h-e)/np.linalg.norm(h-e);w=np.maximum(w,pt.ss(-.125,-.030,(P-h)@ax)**.6*(cx[:,0]*sg>.30))
        return w*1.
    def tighten(s,X):
        """sleeve ends close round the wrist: no lampshade cuffs"""
        ga=s.cfg.get('wrist',.0065)
        for sd in'lr':
            a,b=s.J['lowerarm_'+sd],s.J['hand_'+sd];L=np.linalg.norm(b-a);d=(b-a)/L;v=X-a;u=v@d;R=v-u[:,None]*d;r=np.linalg.norm(R,axis=1);m=(u>L-.075)&(u<L+.05)&(r<.12)
            if not m.any():continue
            vs=s.V-a if hasattr(s,'V') else s.S-a;uu=vs@d;rr=np.linalg.norm(vs-uu[:,None]*d,axis=1);w0=float(np.percentile(rr[(abs(uu-L+.012)<.010)&(rr<.06)],80));w1=float(np.percentile(rr[(abs(uu-L+.055)<.012)&(rr<.07)],80));tg=np.interp(u[m],[L-.055,L-.012],[w1,w0])+ga;k=pt.ss(L-.075,L-.030,u[m]);nr=np.minimum(r[m],tg+(r[m]-tg)*.12);X[m]=a+u[m][:,None]*d+R[m]*(1+(nr/np.maximum(r[m],1e-5)-1)*k)[:,None]
    def put(s,g,X,col,tris,sm=0,hem=.007):
        """decimate for film use, transfer normals/weights from the simulated surface, add turned hems"""
        s.tighten(X)
        F_=g['F'];N=normals(X,F_);S_=Srf(X,F_,g['W'],N);s.under=getattr(s,'cover',None);s.cover=S_;P,T=decimate(X,F_,tris);q=[S_.near(p) for p in P];n=np.array([a[1] for a in q]);w=np.array([a[2] for a in q])
        if getattr(s,'trim',0) and s.under is not None:
            U_=s.under;hemy=float(np.percentile(U_.P[np.abs(U_.P[:,0])<.12][:,1],1));cv=np.zeros(len(P),bool)
            for i,p in enumerate(P):
                if p[1]<hemy+.02:continue
                if s.kind!='suit':cv[i]=True;continue
                d=np.array([n[i][0],0,n[i][2]]);d/=np.linalg.norm(d)+1e-9;cv[i]=U_.b.ray_cast(Vector(p-d*.08),Vector(d),.18)[0] is not None
            w_=np.where(cv,pt.ss(hemy+.0,hemy+.05,P[:,1]),0.)
            if s.kind=='suit':w_=smooth(w_,4,adj(np.c_[T,T[:,2:]],len(P)))
            for i in np.where(w_>.01)[0]:
                sd='l' if P[i,0]>0 else 'r';h_,k_=s.J['thigh_'+sd],s.J['calf_'+sd];y=P[i,1];c0=h_+(k_-h_)*np.clip((y-h_[1])/(k_[1]-h_[1]),0,1);c0=np.array([c0[0]*(1-.55*pt.ss(h_[1]-.05,h_[1]+.04,y)),y,c0[2]]);P[i]=P[i]+(c0-P[i])*w_[i]*(.30 if s.kind!='suit' else .24)
            s.trim=0;s.hcut=hemy
        Us=Srf(X,F_,g['U'],N) if 'U' in g else None;uv=np.array([Us.near(p)[2] for p in P]) if Us else np.c_[P[:,0]+.6*P[:,2],P[:,1]]
        tn=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);T=T[:,[0,2,1]] if (tn*n[T].mean(1)).sum()<0 else T
        c=T_tint(s,P,np.clip(np.array([_k.near(p)[2] for p in P]),0,1) if (_k:=(Srf(X,F_,g['K'],N) if 'K' in g else None)) else col);edge=np.zeros(len(P));bl=loops(np.c_[T,T[:,2:]]) if 0 else []
        t_=s.out.tag;s.out.tag=t_ or 'torso';s.out.add(P,T,w,c,sm,N=n,uv=uv);s.out.tag=t_
        # hems: folded-under strip along every open edge
        for l in loops(F_):
            l=np.array(l)[::2]
            if getattr(s,'hcut',9)<X[l][:,1].min():continue
            if s.kind=='parka' and s.cfg['outfit'].get('cufffur') is not None and abs(X[l][:,0].mean())>.12 and X[l][:,1].mean()>s.J['calf_l'][1]:continue # the fur trim closes the sleeve
            if len(l)<8:continue
            e=X[l];t=np.roll(e,-1,0)-np.roll(e,1,0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;ins=np.cross(t,N[l]);cen=X[l].mean(0);g2=[]
            nb_=smooth(X,3,adj(F_,len(X)))[l]-e;nn_=N[l].copy()
            for _ in range(3):nn_=(np.roll(nn_,1,0)+np.roll(nn_,-1,0)+2*nn_)/4
            nn_/=np.linalg.norm(nn_,axis=1,keepdims=True)+1e-9;ins=np.cross(t,nn_);ins=-ins if (ins*nb_).sum()<0 else ins
            R=np.stack([e+N[l]*.0015-ins*.0005,e-ins*.0022-N[l]*.001,e-N[l]*hem*.55-ins*.001,e-nn_*hem+ins*.009],1).reshape(-1,3);T_piece(s,R,np.repeat(g['W'][l],4,0),(g['K'][l].mean(0) if 'K' in g else pt.lin(col) if not callable(col) else np.asarray(col(e)).mean(0))*.82,len(l),4,sm,close=True)
        return S_
    def lapels(s,srf,yb,hw,yn,col,wmax=.085,cw=.055,stand=.022,notch=.72,peak=0,x0=.004,cs=None):
        """one continuous roll: lapel -> notch -> collar round the neck -> notch -> lapel"""
        y0=s.J['neck_01'][1];side=[]
        for i,u in enumerate(np.linspace(0,1,6)):y=yb+(yn-yb)*u;x=hw(y)+.004;q,_,_=srf.near([x,y,srf.front(x+.012,y)[0][2]]);side.append(q)
        R,D=neck_ring(s,y0+stand,.016,24,-.006);back=[R[i] for i in range(24) if 60<i*15<300] # +x side -> back -> -x side
        L=np.array(side);Rr=L*[-1,1,1];Rr=np.array([srf.near([p[0],p[1],srf.front(p[0]-.012,p[1])[0][2]])[0] for p in Rr]);pts=np.r_[L,back,Rr[::-1]];M=74;p=cr(pts,M);u=np.linspace(0,1,M);uf=(np.searchsorted(np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))],np.linalg.norm(np.diff(L,axis=0),axis=1).sum()))/M
        W=[];Dd=[]
        for a in range(M):
            v=min(u[a],1-u[a])/uf;t=p[min(M-1,a+1)]-p[max(0,a-1)];t/=np.linalg.norm(t)+1e-9;q,n,_=srf.near(p[a]);d=np.cross(n,t);out=np.array([p[a][0],0,p[a][2]-s.J['neck_01'][2]])
            lat=np.array([np.sign(p[a][0]) if abs(p[a][0])>1e-4 else (1 if u[a]<.5 else -1),0,0]);
            if v<1:d=lat*1.0+np.array([0,.10+.55*peak*pt.ss(.4,notch,v),0]);d=d-n*(d@n)
            else:d=out/np.linalg.norm(out)*.55+np.array([0,-1.,0]);d=d-n*(d@n)
            k=pt.ss(.9,1.25,v)
            Dd.append(d/np.linalg.norm(d))
            w=wmax*np.clip(v/notch,0,1)**.8 if v<notch else (cw*.45 if v<notch+.055 else cw*(.80+.2*pt.ss(notch+.05,1.3,v)))
            W.append(max(w,.002))
        Dd=np.array(Dd)
        for _ in range(3):Dd[1:-1]=(Dd[:-2]+2*Dd[1:-1]+Dd[2:])/4
        Dd/=np.linalg.norm(Dd,axis=1,keepdims=True)
        # collar stands up at the back then falls
        P=[];Wt=[];N=[];us=np.linspace(0,1,7)
        for a in range(M):
            v=min(u[a],1-u[a])/uf;kb=pt.ss(.88,1.12,v);
            for x in us:
                q,n,w=srf.near(p[a]*(1-.0)+Dd[a]*W[a]*x-np.array([0,stand,0])*kb*x*.6);lay=q+n*(.0068+.010*np.exp(-(x/.2)**2)*min(1,W[a]/.03)*(1-kb)+.004*(x>.98)*0)
                if kb>0:# free fall-over shape
                    o=np.array([p[a][0],0,p[a][2]-s.J['neck_01'][2]]);o/=np.linalg.norm(o);free=p[a]+np.array([0,.012*np.sin(np.pi*min(1,x*2.2))-W[a]*x*.80+stand*.35,0])+o*(.002+.030*x);
                    if (free-q)@n<.005:free=q+n*.005
                    lay=lay*(1-kb)+free*kb
                P.append(lay);Wt.append(w);N.append(n)
            q,n,w=srf.near(P[-1]);P.append(P[-1]-n*.005);Wt.append(w);N.append(n)
        P=np.array(P).reshape(M,8,3);kv=np.array([pt.ss(1.0,1.15,min(x,1-x)/uf) for x in u])[:,None,None]
        for _ in range(6):Q=P.copy();Q[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4;P=P*(1-kv)+Q*kv
        P=P.reshape(-1,3)
        T_piece(s,P,Wt,cs if cs is not None else col,M,8,0,N)
    def shirt(s,*a,**k):
        t=s.out.tag;s.out.tag='shirt';r=s.shirt_(*a,**k);s.out.tag=t;return r
    def shirt_(s,col,ease=.007,ymin=.30,xw=.125,cover=None,shs=.28,uvs=1.):
        c=C[TF].mean(1);sel=(c[:,1]>ymin)&(c[:,1]<.64)&(np.abs(c[:,0])<xw)&(c[:,2]>.0);f=TF[sel];P,A,f=compact(s.S+s.SN*ease,s.SW,f);P=smooth(P,4,adj(f,len(P)));P,A,f=cc(P,A,f)
        if cover is not None:
            kill=np.zeros(len(P),bool)
            for i,p in enumerate(P):
                g=cover.ray((p[0],p[1],p[2]+.25),(0,0,-1),.32)
                if g is not None:
                    kill[i]=True;P[i,2]=min(p[2],g[0][2]-.007)
            f=f[~kill[f].all(1)]
        s.out.add(P,f,A,T_tint(s,P,col,.06),shs,uvs=uvs);return Srf(P,f,A)
    def collar_tie(s,srf,under,yend,tie,shirt=0xe9e4d8,wing=False):
        n0=neck_ring(s,s.J['neck_01'][1]+.012,.004)[0]
        T_collar_tube(s,[(-.004,.006),(.012,.0075),(.036,.0085),(.040,.0085),(.041,.0125),(.030,.0145),(.008,.0165),(.006,.0145)],shirt,.34,uvs=.8,vis='fall')
        R,D=neck_ring(s,s.J['neck_01'][1]+.002,.016,36,-.012);k=R[0];w=np.zeros(s.nb);w[BI['spine_03']]=.75;w[BI['neck_01']]=.25
        # knot
        P=[];m=12;hs=[(0,.0),(.0,.6),(.15,1),(.8,.72),(1,.62),(1,0)]
        for a in range(m):
            t=2*np.pi*a/m
            for h,rr in hs:ct,st=np.cos(t),np.sin(t);P.append(k+[np.sign(ct)*abs(ct)**.7*.0165*rr,.010-.030*h,np.sign(st)*abs(st)**.7*.0095*rr+.004])
        N=np.array(P)-k;T_piece(s,P,np.tile(w,(len(P),1)),tie,m,len(hs),.18,N,close=True)
        ys=np.linspace(k[1]-.018,yend,16);P=[];W=[];N=[];top=k+[0,-.018,.006]
        for i,y in enumerate(ys):
            u=i/15;hwid=.0095+.020*u**.8;q,n,ww=srf.front(0,y);g=under.ray((0,y,.6),(0,0,-1));q=g[0] if g is not None and (g[0][2]>q[2]) else q
            for x in np.linspace(-1,1,5):z=max(q[2]+.004,q[2]) ;zz=top[2]*(1-pt.ss(0,.20,u))+(q[2]+.0075)*pt.ss(0,.20,u);P.append([x*hwid,y,zz+.0035*(1-x*x)-.0015*abs(x)]);W.append(ww);N.append([0,0,1.])
        T_piece(s,P,W,tie,16,5,.18,N)
    def trousers(s,*a,**k):
        t=s.out.tag;s.out.tag='trousers';r=s.trousers_(*a,**k);s.out.tag=t;return r
    def trousers_(s,col,ylo=-.70,tris=2200,ease=.017,yhi=.12,shrink=-.09,q=5,flat=1.):
        tris=int(tris*(.6 if s.cfg.get('lod') else 1));c=C[TF].mean(1);sel=(c[:,1]<yhi)&(c[:,1]>ylo)&(np.abs(c[:,0])<.27);e=ease*(.42+.58*pt.ss(.05,-.25,C[:,1]))*(1-.25*pt.ss(-.45,-.65,C[:,1]));P,W,f,cc_=s.shell(sel,e);lo=[l for l in loops(f) if cc_[l,1].mean()<ylo+.1]
        for l in lo:P[l,1]=P[l,1].mean()
        pin=np.maximum(pt.ss(yhi-.06,yhi-.03,cc_[:,1]),(cc_[:,1]<ylo+.03)*1.)
        X=s.sim([dict(P=P,F=f,pin=pin,shrink=shrink,q=q)],30)[0];s.trim=1;s.put(dict(P=P,F=f,W=W,U=np.c_[np.abs(np.arctan2(P[:,2]-s.hipc[2],np.abs(P[:,0])-.12))*.08,P[:,1]]*flat),X,col,tris)
    def boots(s,*a,**k):
        t=s.out.tag;s.out.tag='boots';r=s.boots_(*a,**k);s.out.tag=t;return r
    def boots_(s,col,top=-.64,ease=.010,sole=0x1b1512,heel=.020,cuff=None,tris=1500,gloss=.62,sh=.013,flat=0):
        tris=int(tris*(.6 if s.cfg.get('lod') else 1))
        for sd in(1,-1):
            c=C[TF].mean(1);sel=(c[:,1]<top)&(c[:,0]*sd>0);V=s.S.copy();foot=C[:,1]<-.70;V=np.where(foot[:,None],smooth(V,6),V);e=ease*(1+.35*pt.ss(-.70,-.55,C[:,1]));f=TF[sel];P,A,f=compact(V+s.SN*e[:,None],s.SW,f);
            P=smooth(P,3,adj(f,len(P)));lo=P[:,1]<.014;P[lo,1]=.006
            for l in loops(f):P[l,1]=P[l,1].mean()
            P,A,f=cc(P,A,f);
            if top>-.5: # creases at the ankle
                an=np.exp(-((P[:,1]-s.ank-.02)/.045)**2);N=normals(P,f);P=P+N*(an*.0035*np.sin((P[:,1]+.35*P[:,2])*260))[:,None]
            S_=Srf(P,f,A);p,t=decimate(P,f,tris//2);q=[S_.near(x) for x in p];n=np.array([a[1] for a in q]);c_=T_tint(s,p,col,.25,14);c_*=(1+.35*pt.ss(.045,.0,p[:,1])*np.array([1,.95,.85])[:,None]).T if 0 else 1
            s.out.add(p,t,np.array([a[2] for a in q]),c_,gloss,N=n,uv=np.zeros((len(p),2)))
            # sole from the footprint outline
            low=P[P[:,1]<.030];ax=s.o['T']['ball_l' if sd>0 else 'ball_r']-s.J['foot_l' if sd>0 else 'foot_r'];ax[1]=0;ax/=np.linalg.norm(ax);bx=np.array([ax[2],0,-ax[0]]);u=low@ax;v=low@bx;m=26;us=np.linspace(u.min(),u.max(),m);cx=(u.min()+u.max())/2;L=[];wL=[]
            hi=np.array([v[(abs(u-x)<.014)].max() for x in us]);lo_=np.array([v[(abs(u-x)<.014)].min() for x in us])
            th=np.linspace(0,np.pi,m);uu=cx-(u.max()-u.min()+.010)/2*np.cos(th);mid=(np.interp(uu,us,hi)+np.interp(uu,us,lo_))/2;hh=(np.interp(uu,us,hi)-np.interp(uu,us,lo_))/2+.004;rnd=np.sqrt(np.clip(1-((uu-cx)/((u.max()-u.min()+.0101)/2))**6,0,1))
            O=np.r_[np.stack([uu,mid+hh*rnd],1),np.stack([uu,mid-hh*rnd],1)[::-1][1:-1]];k=len(O);prof=[(.90,.012,0),(1.0,.013,0),(1.015,.006,0),(1.01,-1,0),(.0,-1,0)];Q=[];Wq=[];ce=np.array([cx,mid.mean()])
            for o_ in O:
                hl=pt.ss(cx-.012,cx-.020,o_[0]);w=S_.near(ax*o_[0]+bx*o_[1]+[0,.02,0])[2]
                for g_,y,_ in prof:
                    e_=ce+(o_-ce)*g_;yy=y if y>-1 else -sh+.0*hl;
                    if y==-1:yy=-sh if hl>.5 or 1 else -sh
                    ar=(1-hl)*.0055*(1-abs((o_[0]-cx)/(u.max()-cx)-.0)*1) if (y==-1 and o_[0]<cx+.03) else 0
                    Q.append(ax*e_[0]+bx*e_[1]+[0,yy+max(0,ar)+(.012*pt.ss(u.max()-.05,u.max()+.01,o_[0]) if y==-1 else .006*pt.ss(u.max()-.05,u.max()+.01,o_[0])),0]);Wq.append(w)
            Q=np.array(Q);T_piece(s,Q,Wq,sole,k,len(prof),.3,np.tile(np.array([(1,0,0)]),(len(Q),1))*0+(Q-(ax*ce[0]+bx*ce[1])),close=True)
            if cuff is not None:
                kn=s.J['calf_l' if sd>0 else 'calf_r'];an_=s.J['foot_l' if sd>0 else 'foot_r'];yt=max(P[l,1].mean() for l in loops(f));T_band(s,S_,np.array([kn[0]*.75+an_[0]*.25,yt,P[abs(P[:,1]-yt)<.02][:,2].mean()]),[0,1,0],-.040,.002,cuff,.005,26,3,.3,gloss)
def tube(s,pts,r,col,w,sm=.85,seg=6,closed=False):
    p=np.asarray(pts,float);t=(np.roll(p,-1,0)-np.roll(p,1,0)) if closed else np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;up=np.array([.13,.21,.97]);a=np.cross(t,up);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(t,a);P=[];N=[]
    for i in range(len(p)):
        for j in range(seg+1):
            q=2*np.pi*j/seg;n=a[i]*np.cos(q)+b[i]*np.sin(q);P.append(p[i]+n*r);N.append(n)
    P=np.array(P);F=orient(P,grid(len(p),seg+1,closed),np.array(N));W=np.asarray(w);W=np.tile(W,(len(P),1)) if W.ndim==1 else np.repeat(W,seg+1,0);s.out.add(P,F,W,pt.lin(col),sm,N=np.array(N))
def headw(s):w=np.zeros(s.nb);w[BI['head']]=1;return w
def glasses(s,col=0x8a6a34):
    R=s.o['eyeR'];w=headw(s);E=[]
    for i,e in enumerate(s.o['eye']):
        c=e+[0,-.004,R*1.42];a=np.linspace(0,2*np.pi,25)[:-1];rx,ry=R*1.16,R*1.02;ring=np.stack([c[0]+rx*np.cos(a),c[1]+ry*np.sin(a),c[2]-.0045*(np.cos(a)*(1 if i==0 else -1))-.0+a*0],1);tube(s,ring,.0017,col,w,closed=True,seg=5);E.append((c,rx))
    (c0,rx),(c1,_)=E;tube(s,[[c1[0]+rx,c1[1]+.004,c1[2]],[c1[0]+rx+.4*(c0[0]-c1[0]-2*rx),c1[1]+.011,c1[2]+.004],[c0[0]-rx-.4*(c0[0]-c1[0]-2*rx),c1[1]+.011,c1[2]+.004],[c0[0]-rx,c0[1]+.004,c0[2]]],.0018,col,w,seg=5)
    f=F[FG=='body'];hs=Srf(s.V,f[bd.HW[f].min(1)>.5],np.zeros((len(V0),1)))
    for i,(c,rx) in enumerate(E):
        sg=1 if i==0 else -1;ear=s.V[np.where((bd.EARS>.3)&(C[:,0]*sg>0))[0]];ex=ear[np.argmax(ear[:,1])];a=np.array([c[0]+sg*rx,c[1]+.006,c[2]-.0045]);pts=[a]
        for u in np.linspace(.12,1,7):
            q=a*(1-u)+(ex+[0,-.008,-.004])*u;h=hs.ray((sg*.3,q[1],q[2]),(-sg,0,0));q=q.copy();q[0]=sg*max(abs(q[0]),abs(h[0][0])+.003) if h is not None and u<.95 else sg*(abs(ex[0])*.96);pts.append(q)
        tube(s,cr(pts,14),.0016,col,w,seg=5)
def T_tuft(s,p,d,L,w,col,W,droop=.35,seg=2,n=None,curl=None):
    """one tapered fur lock (few triangles, soft outward normal)"""
    d=np.asarray(d,float)/np.linalg.norm(d);sd=np.cross(d,[.31,.17,.94] if abs(d[2])<.8 else [0,1.,.1]);sd/=np.linalg.norm(sd);P=[];us=np.linspace(0,1,seg+1);n=d if n is None else n
    cu=np.zeros(3) if curl is None else curl
    for u in us[:-1]:c=p+d*L*u-np.array([0,1,0])*droop*L*u*u+cu*L*u*u;P+=[c-sd*w*(1-.75*u),c+sd*w*(1-.75*u)]
    P.append(p+d*L-np.array([0,1,0])*droop*L+cu*L);T=[]
    for i in range(seg-1):T+=[(2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2)]
    m=2*(seg-1);T.append((m,m+1,m+2));P=np.array(P);sh=np.r_[np.repeat(.55+.5*us[:-1],2),1.12]
    N=np.tile(n+np.array([0,.25,0]),(len(P),1));N/=np.linalg.norm(N,axis=1,keepdims=True)
    s.out.add(P,np.array(T),np.tile(W,(len(P),1)),np.clip(np.asarray(col)[None]*sh[:,None],0,1),0,N=N,uv=np.zeros((len(P),2)))
def T_card(s,p,d,L,w,col,tip,W,droop,n,seg=3,curl=None,cid=0,shade=(.74,1.05)):
    """alpha-tested lock of fur (texture has ~20 hairs), falls with gravity; vertex alpha 1 marks it for the shader"""
    d=np.asarray(d,float)/np.linalg.norm(d);us=np.linspace(0,1,seg+1);cu=np.zeros(3) if curl is None else curl;c=np.array([p+d*L*u*(1-.18*u*droop)-np.array([0,1.,0])*droop*L*u**1.7+cu*L*u*u for u in us]);t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);b=np.cross(t,n);b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9;nn=np.cross(b,t);nn*=np.sign((nn*n).sum(1,keepdims=True)+1e-9)
    ww=w*(.80+.35*us)[:,None];P=np.concatenate([c-b*ww,c+b*ww]);N=np.concatenate([nn*.75+n*.5-b*.35,nn*.75+n*.5+b*.35]);N/=np.linalg.norm(N,axis=1,keepdims=True);m=seg+1;v=np.linspace(0,1,m);uv=np.r_[np.c_[np.full(m,cid/4+.012),v],np.c_[np.full(m,(cid+1)/4-.012),v]]/9
    F_=np.array([(i,i+1,m+i+1,m+i) for i in range(seg)]);k=pt.lin(col)*(1-us[:,None]**1.1)+pt.lin(tip)*us[:,None]**1.1;k=k*np.interp(us,[0,.35,1],[shade[0],(shade[0]+shade[1])/2+.08,shade[1]])[:,None];s.out.add(P,F_,np.tile(W,(2*m,1)),np.clip(np.r_[k,k],0,1),1.,N=N,uv=uv)
def T_furline(s,pts,outs,L,w,col,per,W,spread=.55,droop=.35,seed=1,tip=None,seg=2,thick=.006):
    """fur trim: overlapping cards in layers, long guard hair below, short dense hair on top"""
    r=np.random.default_rng(seed);m=len(pts);col=pt.lin(col);tp=pt.lin(tip) if tip is not None else np.clip(col*1.35+.05,0,1);big=L>.04;lay=[(-1.,.95,.85),(-.45,1.,.75),(.10,.92,.6),(.62,.72,.45),(1.1,.55,.35)] if big else [(-.8,1.,.5),(.0,.9,.4),(.8,.75,.3)];n_=max(1,int(round(per/ (9 if big else 7))))
    for i in range(m-1):
        t=pts[i+1]-pts[i];ln=np.linalg.norm(t);t/=ln+1e-9
        for a0,ls,dr in lay:
            for k in range(n_):
                u=(k+r.uniform(.1,.9))/n_;p=pts[i]*(1-u)+pts[i+1]*u;o_=outs[i]*(1-u)+outs[i+1]*u;o_=o_/np.linalg.norm(o_);b=np.cross(t,o_);a=(a0+r.normal(0,.16))*spread*1.45;d=o_*np.cos(a)+b*np.sin(a)+t*r.normal(0,.16);c=col*r.uniform(.93,1.06);wd=max(.0062,ln/n_*.95) if not big else ln/n_*1.05
                T_card(s,p+b*np.sin(a)*thick,d,L*ls*r.uniform(.82,1.12),wd,c,np.clip(tp*r.uniform(.9,1.1),0,1),W[i],dr*(droop/.4),o_*np.cos(a)+b*np.sin(a)*1.,3 if big else 2,t*r.normal(0,.22),int(r.integers(0,3)))
def hat(o,kind,col,band=0x15120f):
    s=Suit(o);k=o['cfg']['headScale'];V=s.V;f=F[FG=='body'];sk=Srf(V,f[bd.HW[f].min(1)>.5],np.zeros((len(V0),1)));q=np.where((np.abs(C[:,1]-.800)<.004)&(bd.HW>.5)&(np.arange(len(V0))<13380))[0];y0=V[q,1].mean();lady=kind=='wide'
    if lady:y0+=.020*k/1.4
    c=np.array([0,y0,V[q,2].min()*.5+V[q,2].max()*.5]);m=40;tilt=-.10 if kind!='wide' else -.13;az=np.arange(m)/m*2*np.pi;R=[]
    for a in az:h=sk.ray(c,(np.sin(a),0,np.cos(a)),.4);R.append(np.linalg.norm(h[0]-c) if h else .1)
    R=np.array(R);R=(np.roll(R,1)+2*R+np.roll(R,-1))/4+(.0125 if not lady else .017)*k/1.4;w=headw(s)
    rx=np.array([[1,0,0],[0,np.cos(tilt),-np.sin(tilt)],[0,np.sin(tilt),np.cos(tilt)]])
    def lathe(prof,colr,sm=0,sel=None,fn=None):
        P=[];N=[];A=np.roll(az,m//2) if sel is None else np.linspace(-sel,sel,m)
        for a in A:
            r=np.interp(a%(2*np.pi),np.r_[az,2*np.pi],np.r_[R,R[0]])
            for g,h in prof:
                gg,hh=(g,h) if fn is None else fn(a,g,h);p=np.array([np.sin(a)*(r*min(gg,1)+max(0,gg-1)*.10*k/1.4),hh*k/1.4,np.cos(a)*(r*min(gg,1)+max(0,gg-1)*.10*k/1.4)]);P.append(c+rx@p);N.append([np.sin(a),.6,np.cos(a)])
        T_piece(s,P,np.tile(w,(len(P),1)),colr,m,len(prof),sm,N,close=sel is None,uvs=0. if kind=='pompom' else 1.)
    if kind=='bowler':
        lathe([(.98,-.006),(1.0,.0),(1.02,.02),(1.03,.045),(1.0,.070),(.90,.094),(.72,.108),(.4,.116),(0.01,.118)],col,.12);lathe([(1.03,.002),(1.055,.004),(1.055,.024),(1.03,.026)],band,.35)
        lathe([(.97,.001),(1.10,-.003),(1.28,.0),(1.36,.012),(1.37,.017),(1.34,.013),(1.27,.004),(1.10,.001),(.98,.005)],col,.12,fn=lambda a,g,h:(g,h+(max(0,g-1)*.055*np.abs(np.sin(a))**2 if g>1 else 0)))
    if kind in('knitcap','pompom'):
        lathe([(.96,-.012),(1.0,-.016),(1.10,-.006),(1.12,.012),(1.05,.026),(1.0,.028)],band if kind=='pompom' else col,0);lathe([(1.0,.02),(1.02,.042),(.95,.066),(.80,.086),(.58,.099),(.33,.106),(0.01,.108)],col,0)
        if kind=='pompom':
            r=np.random.default_rng(4);g=c+rx@np.array([0,.150*k/1.4,0])
            for i in range(150):d=r.normal(0,1,3);d/=np.linalg.norm(d);T_tuft(s,g+d*.006,d,.026*k/1.4,.006,pt.lin(band)*r.uniform(.75,1.2),w,0)
    if kind=='flatcap':
        lathe([(.98,-.004),(1.01,-.002),(1.02,.012)],col,0);lathe([(1.02,.010),(1.20,.020),(1.24,.034),(1.10,.052),(.9,.058),(.5,.062),(0.01,.062)],col,0,fn=lambda a,g,h:(g+(.22*max(0,np.cos(a))**2 if g>1.05 else 0),h-(.016*max(0,np.cos(a))**2 if g>1.0 else .004*np.cos(a))))
        lathe([(1.01,.006),(1.30,.000),(1.50,-.010),(1.52,-.013),(1.46,-.012),(1.0,.0)],col,.05,sel=.95,fn=lambda a,g,h:(1+(g-1)*max(0,1-(abs(a)/.95)**3.0),h))
    if kind=='peaked':
        lathe([(.98,-.004),(1.01,-.004),(1.02,.0),(1.02,.030),(1.03,.032)],col,0);lathe([(1.02,.032),(1.22,.052),(1.27,.060),(1.20,.068),(.95,.071),(.5,.070),(0.01,.069)],col,0,fn=lambda a,g,h:(g,h+(.012*np.cos(a) if g>1.05 or h>.06 else 0)*min(1,g*2)))
        lathe([(1.01,.004),(1.25,-.004),(1.52,-.018),(1.55,-.021),(1.50,-.020),(1.2,-.008),(1.0,.001)],0x0e0c0b,.85,sel=1.12,fn=lambda a,g,h:(1+(g-1)*max(0,1-(abs(a)/1.12)**3.0),h));lathe([(1.03,.004),(1.045,.004),(1.045,.009),(1.03,.009)],0xa8843c,.9,sel=1.2)
        g=c+rx@np.array([0,.017*k/1.4,R[0]+.004]);P=[];N=[]
        for a in range(10):
            for r_,z in((.012,0),(.011,.003),(.006,.004),(0,.006)):P.append(g+[r_*np.cos(a*np.pi/5),r_*1.2*np.sin(a*np.pi/5),z]);N.append([0,0,1.])
        T_piece(s,P,np.tile(w,(len(P),1)),0xb08a3c,10,4,.9,N,close=True)
    if kind=='yacht':# yachting cap: black band, soft white top, badge
        lathe([(.98,-.004),(1.01,-.004),(1.02,.0),(1.02,.030),(1.03,.032)],band,.05);lathe([(1.02,.030),(1.16,.045),(1.23,.056),(1.21,.069),(1.02,.079),(.55,.082),(0.01,.081)],col,0,fn=lambda a,g,h:(g,h+(.007*np.cos(a)+.0022*np.sin(a*5+1) if g>1.05 or h>.06 else 0)*min(1,g*2)))
        lathe([(1.01,.004),(1.25,-.006),(1.50,-.022),(1.53,-.025),(1.48,-.024),(1.2,-.010),(1.0,.001)],0x0e0c0b,.8,sel=1.08,fn=lambda a,g,h:(1+(g-1)*max(0,1-(abs(a)/1.08)**3.0),h));lathe([(1.03,.004),(1.045,.004),(1.045,.008),(1.03,.008)],0x14110f,.8,sel=1.2)
        g=c+rx@np.array([0,.017*k/1.4,R[0]+.004])
        for sc,cl_,dz in((1.,0x20242e,0),(.62,0xa8843c,.003)):
            P=[];N=[]
            for a in range(10):
                for r_,z in((.013,0),(.012,.002),(.006,.003),(0,.004)):P.append(g+[r_*sc*np.cos(a*np.pi/5),r_*sc*1.15*np.sin(a*np.pi/5),z+dz]);N.append([0,0,1.])
            T_piece(s,P,np.tile(w,(len(P),1)),cl_,10,4,.6 if dz else .1,N,close=True)
    if kind=='brodie':# steel helmet Mk II: shallow bowl, wide brim, leather strap under the chin
        dn=lambda P:pt.lin(col)*(.80+.40*pt.fbm(np.asarray(P)[None],26,3,5)[0])[:,None]*(1-.35*pt.ss(.60,.72,pt.fbm(np.asarray(P)[None],50,3,8)[0]))[:,None]
        lathe([(.95,.001),(1.10,.002),(1.44,-.013),(1.50,-.017),(1.51,-.014),(1.47,-.008),(1.16,.010),(1.09,.022),(1.05,.040),(.97,.066),(.82,.087),(.60,.102),(.32,.110),(0.01,.112)],dn,.16,fn=lambda a,g,h:(1+(g-1)*(1-.16*np.cos(2*a)) if g>1.2 else g,h+(max(0,g-1)*.012*np.cos(2*a) if g>1.2 else 0)))
        zt=np.interp;pts=[]
        for ph in np.linspace(-1.92,1.92,31):
            u=1-abs(ph)/1.92;zz=(V[134,2]*.50+.0)*(1-u)+(V[747,2]-.026*k)*u;o_=np.array([0,V[455,1]+.006*k,zz]);d_=np.array([np.sin(ph),-np.cos(ph),0]);h=sk.b.ray_cast(Vector(o_+d_*.25),Vector(-d_),.25);r_=.25-h[3] if h[0] is not None else .06;pts.append((o_,d_,r_))
        rr=np.array([q[2] for q in pts])
        for _ in range(4):rr[1:-1]=np.maximum(rr[1:-1],(rr[:-2]+rr[2:])/2)
        P=[];N=[]
        for (o_,d_,_),r_ in zip(pts,rr):
            for z in(-.0065,-.005,.005,.0065):P.append(o_+d_*(r_+(.0055 if abs(z)<.006 else .001))+[0,0,z*k/1.4]);N.append(d_)
        T_piece(s,P,np.tile(w,(len(P),1)),0x3a2a1a,31,4,.25,N,uvs=0)
    if kind=='wide':
        lathe([(.97,-.004),(1.0,.0),(1.0,.05),(.97,.066),(.88,.072),(.4,.074),(0.01,.074)],col,0);lathe([(1.0,.002),(1.04,.004),(1.05,.026),(1.0,.030)],band,.15)
        wv=lambda a,g,h:(g,h+max(0,g-1)*(.05*np.cos(2*a)*-1+.012*np.sin(3*a+1)));lathe([(.97,.002),(1.2,.0),(1.6,-.006),(1.85,-.004),(1.87,.0),(1.85,.003),(1.6,.0),(1.2,.005),(.98,.008)],col,0,fn=wv)
        r=np.random.default_rng(2)
        for i in range(9):# cloth flowers
            a=.75+r.normal(0,.28);g=c+rx@np.array([np.sin(a)*(R[0]+.010),.016+r.uniform(-.006,.022),np.cos(a)*(R[0]+.010)]);rr=r.uniform(.011,.018);P=[];N=[]
            for b in range(11):
                for u in np.linspace(0,1,4):t=2*np.pi*b/11;q=np.array([np.cos(t),np.sin(t)])*rr*u*(1+.22*np.cos(5*t));P.append(g+np.array([q[0]*np.cos(a),q[1],-q[0]*np.sin(a)])+np.array([np.sin(a),0,np.cos(a)])*(rr*.55*(1-u*u*.8)));N.append([np.sin(a),0,np.cos(a)])
            T_piece(s,P,np.tile(w,(len(P),1)),[0xb8505a,0xd9b9a0,0x8c3a48][i%3],11,4,.05,N,close=True)
    d=s.out.done();d['plane']=(c,rx@np.array([0,1.,0]));return d
def dress(o,HP,HT):
    s=Suit(o);c=o['cfg'].get('outfit',{});k=s.kind=c.get('kind','coat');lod=o['cfg'].get('lod',0);G=lambda n,d:c.get(n,(int(d*.6) if lod and n in('tris','tufts','ruffN') else d));ax=np.abs(C[:,0]);J=s.J;brass=G('buttons',0xb08a3c)
    arm=pt.ss(.19,.24,ax);n0=J['neck_01'][1];XT={}
    def extra(name,fn):
        old=s.out;s.out=Out();fn();XT[name]=s.out.done();s.out=old
    def flaps(srf,x,y,w,h,col,ang=0.):
        srf=noarm(srf)
        for sg in(-1,1):
            P=[];W=[];N=[]
            for a in np.linspace(-1,1,9):
                for b,of in((0,0),(.0,.006),(.5,.0075),(.93,.008),(1,.0065),(1,0)):
                    e=(1-.10*b*abs(a)**6);q,n,ww=srf.near(srf.front(sg*(x+a*w/2*e),y-h*b*(1-.12*abs(a)**4)-ang*a*w,.6)[0]);P.append(q+n*of);W.append(ww);N.append(n)
            T_piece(s,P,W,col,9,6,0,N)
    def flaps_(srf,sg,x,y,w,h,col):
        P=[];W=[];N=[]
        for a in np.linspace(-1,1,9):
            for b,of in((0,0),(.0,.0075),(.5,.009),(.95,.009),(1,.0065),(1,0)):q,n,ww=srf.front(sg*x+a*w/2,y-h*b*(1-.35*abs(a)**1.3),.6);P.append(q+n*of);W.append(ww);N.append(n)
        T_piece(s,P,W,col,9,6,0,N)
    def cuffs(srf,col,h=.05,btn=None,off=.005,at=.018):
        for sd in'lr':
            a,b=J['lowerarm_'+sd],J['hand_'+sd];d=(b-a)/np.linalg.norm(b-a);e=b-d*at;T_band(s,srf,e,d,-h,0,col,off,24,3,.11)
            if btn is not None:
                bk=np.cross(d,[1,0,0]);
                for i in range(2):T_button(s,srf,e-d*(.014+.018*i)+np.array([0,-.02,-.07]),.0055,btn,.75,seg=7)
    if k=='coat':
        col=G('color',0x1f2c42);yb=s.wy(.475);top=n0+.01;hw=lambda y:0 if y<yb else .012+.050*((y-yb)/(top-yb))**.8
        ea=.021*(1-arm)+.0155*arm+.006*np.exp(-((C[:,1]-.25)/.12)**2)*(1-arm)
        g=s.torso(ea,skirt=G('length',.40),flare=lambda u:.014*min(1,G('flare',.075)/.03)+G('flare',.075)*u,hw=hw,wave=.10);cx=g['C'];y=g['P'][:,1]
        edge=(np.abs(g['P'][:,0])<hw(top)+.02)&(y>yb)&(g['P'][:,2]>s.hipc[2]);pin=np.maximum.reduce([pt.ss(.50,.56,cx[:,1])*pt.ss(.24,.14,abs(cx[:,0])),s.wp(g['P'],cx),edge*.8]);X=s.sim([dict(P=g['P'],F=g['F'],pin=pin,shrink=-.085,legs=.022,grow=.008,mass=.5,bend=2.5)],34)[0];sr=s.put(g,X,col,G('tris',6400));shoulder_seams(s,sr,col)
        if G('tie',None) is not None:us_=s.shirt(0xe6e0d2,.010,.40,.11);s.collar_tie(us_,us_,s.wy(.42),G('tie',0))
        else:s.shirt(G('jumper',0xb9ab8c),.010,.40,.11,sr,.0)
        if G('tie',None) is None:T_collar_tube(s,[(-.018,.010),(.005,.010),(.020,.013),(.034,.017),(.044,.015),(.047,.009),(.040,.004),(.020,.003)],G('jumper',0xb9ab8c),0,44,-.014,2.2,rib=.0011)
        s.lapels(sr,yb,hw,n0-.014,col,G('lapel',.088),G('collar',.066),.020,.70,.4)
        hem=X[:,1].min()+.012;ys=np.linspace(yb+.002,hem,30);pts=[sr.front(.004,y)[0] for y in ys];T_strip(s,sr,pts,[np.array([-1.,0,0])]*30,[.062]*30,col,.0045,4,sm=0)
        if G('lifebelt',0):extra('lifebelt',lambda:lifebelt(s,sr,lift0=.024))
        for y in(yb-.03,yb-.115,yb-.20,yb-.285):
            if y<X[:,1].min()+.03:continue
            for x in(-.043,.058):q=sr.front(x,y);T_button(s,sr,None,.0115,brass,.9,(q[0]+q[1]*(.0072 if x<0 else 0),q[1],q[2]))
        flaps(sr,.125,s.wy(.085),.12,.055,col,-.06);cuffs(sr,col,.062,brass)
        
        if G('short',0):s.trousers(G('trousers',0x2a2624),-.735,1600,.014,-.03,-.06);s.boots(G('boots',0x1f1512),-.655,.008,tris=1300)
        else:s.trousers(G('trousers',0x2a2624),-.52,900,.004,-.20,-.02);s.boots(G('boots',0x2c1d14),-.40,.0125,cuff=G('boots',0x2c1d14),tris=2400)
    if k=='suit':
        col=G('color',0x5b5140);v=G('vest',col);yb=s.wy(G('breakY',.235));top=n0+.008;hw=(lambda y:0 if y<yb else .012+.045*((y-yb)/(top-yb))**.8) if G('tunic',0) else lambda y:(.006+.050*((y-yb)/(top-yb))**.75) if y>yb else .006+.034*((yb-y)/.25)**1.3
        shc=G('shirtc',0xe6e0d2);sh_=s.shirt(shc,.008,.36);yv=s.wy(.44)
        # waistcoat
        hv=lambda y:0 if y<yv else .003+.050*((y-yv)/(top-yv))**.8;gv=s.torso(np.full(len(V0),.010),ytop=.60,yhip=.10 if not G('tunic',0) else .17,sleeves=False,skirt=.05 if not G('tunic',0) else .02,flare=lambda u:.004,hw=hv);gv['F']=gv['F'][gv['P'][gv['F']].mean(1)[:,2]>s.hipc[2]-.02];gv['P'],A_,gv['F']=compact(gv['P'],np.c_[gv['W'],gv['C'],gv['U']],gv['F']);gv['W'],gv['C'],gv['U']=A_[:,:s.nb],A_[:,s.nb:s.nb+3],A_[:,s.nb+3:];s.out.tag='vest';sv=s.put(gv,smooth(gv['P'],2,adj(gv['F'],len(gv['P']))),v,1000);s.out.tag=''
        lowy,sidx=(s.wy(.25),0.) if G('tunic',0) else (s.wy(.17),.070)# the hidden lower part of the waistcoat would cut through the jacket
        for i_,t_ in enumerate(s.out.G):
            if t_=='vest':
                o_=sum(len(p) for p in s.out.P[:i_]);q=s.out.P[i_][s.out.T[i_]-o_];s.out.T[i_]=s.out.T[i_][~((q[:,:,1].min(1)<lowy)&(np.abs(q[:,:,0]).max(1)>=sidx))]
        ys=np.linspace(yv,s.wy(.12),7);[T_button(s,sv,sv.front(0,y)[0],.0062,G('vbtn',0x2a2018),.6,seg=7) for y in ys]
        for sg in(-1,1):T_strip(s,sv,[sv.front(sg*(hv(y)+.001),y)[0] for y in np.linspace(yv,s.wy(.565),12)],[np.array([sg*1.,.1,0])]*12,[.014]*12,v,.003,3)
        if G('chain',1):
            pa=np.array([0,ys[3]]);P=[];W=[]
            for u in np.linspace(0,1,22):q,n,ww=sv.front(.006+.040*u,pa[1]-.004-.022*np.sin(np.pi*u)*(1-.25*u));P.append(q+n*(.006));W.append(ww)
            tube(s,P,.0016,0xc09a48,np.array(W),.95,5)
        s.collar_tie(sv,sh_,s.wy(.40) if not G('tunic',0) else s.wy(.30),G('tie',0x5a2422),shc)
        ea=.024*(1-arm)+.0135*arm;g=s.torso(ea,ytop=.622,skirt=G('length',.13),flare=lambda u:.004+.018*u,hw=hw);cx=g['C'];P0=g['P']
        near=(np.abs(P0[:,0])<np.array([hw(y) for y in P0[:,1]])+.028)&(P0[:,2]>s.hipc[2]);pin=np.maximum.reduce([pt.ss(.50,.56,cx[:,1])*pt.ss(.24,.14,abs(cx[:,0])),s.wp(g['P'],cx),near*1.]);X=s.sim([dict(P=P0,F=g['F'],pin=pin,shrink=-.055,legs=.006,grow=.017,mass=.4,bend=2)],32)[0];sr=s.put(g,X,col,G('tris',5000));shoulder_seams(s,sr,col)
        s.lapels(sr,yb+.004,hw,n0-.012,col,G('lapel',.070),G('collar',.046),.016,.74)
        if G('tunic',0):
            y=s.wy(.225);T_band(s,sr,np.array([0,y,s.hipc[2]]),[0,1,0],-.021,.021,col,.0055,44,4,.4,0);q=sr.front(0,y);tube(s,[q[0]+[.026*np.sign(np.cos(a))*abs(np.cos(a))**.4,.022*np.sign(np.sin(a))*abs(np.sin(a))**.4,.010] for a in np.linspace(0,2*np.pi,17)[:-1]],.0032,0xb8924a,q[2],.95,5,True)
            ys_=np.linspace(yb-.006,s.wy(.29),3);hem=X[:,1].min()+.012;ys=np.linspace(yb,hem,20);T_strip(s,sr,[sr.front(.010,y)[0] for y in ys],[np.array([-1.,0,0])]*20,[.046]*20,col,.0045,5)
            for y in list(ys_)+[s.wy(.15)]:T_button(s,sr,sr.front(-.016,y)[0]+[0,0,.003],.0082,0xb8924a,.9)
            for sg in(-1,1):# breast pockets
                P=[];W=[];N=[];yy=s.wy(.435)
                for a in np.linspace(-1,1,7):
                    for b_ in np.linspace(0,1,6):q=sr.front(sg*.088+a*.040,yy-b_*.078);P.append(q[0]+q[1]*(.0005 if (b_>.95 or b_<.02 or abs(a)>.98) else .0045));W.append(q[2]);N.append(q[1])
                T_piece(s,P,W,col,7,6,0,N);flaps_(sr,sg,.088,yy+.004,.086,.028,col);T_button(s,sr,sr.front(sg*.088,yy-.018)[0]+[0,0,.007],.0050,0xb8924a,.9,seg=7)
            P=[];W=[];N=[];y0=s.wy(.435)+.026# pilot's wings above the left pocket
            for a in np.linspace(-1,1,15):
                h_=.0085*(1-abs(a))**.7+.0035;c0=y0+.006*abs(a)**1.5
                for b_ in(-1,0,1):q=sr.front(.088+a*.036,c0+b_*h_*.7);P.append(q[0]+q[1]*(.0045 if b_==0 else .002));W.append(q[2]);N.append(q[1])
            T_piece(s,P,W,0xd8d2c0,15,3,.1,N)
        else:
            for y in(yb-.004,):T_button(s,sr,sr.front(.014,y)[0],.0085,G('vbtn',0x2a2018),.6)
        flaps(sr,.125,s.wy(.095),.115,.045,col,-.05);cuffs(sr,col,.012,G('vbtn',0x2a2018),.002,.012)
        # shirt cuffs
        for sd in'lr':a,b=J['lowerarm_'+sd],J['hand_'+sd];d=(b-a)/np.linalg.norm(b-a);T_band(s,Srf(s.S+s.SN*.006,F[FG=='body'],s.SW),b-d*.004,d,-.02,.008,shc,.004,20,3,.09,.12)
        s.trousers(G('trousers',col),-.735,2000,.017,.085,-.06);s.boots(G('boots',0x1f1512),-.655,.008,tris=1300)
    if k=='dress':
        col=G('color',0x5e2230)
        if G('print',None) is not None:
            cp,cq=pt.lin(col),pt.lin(G('print',0));col=lambda P:np.asarray(cp)[None]*(1-(w_:=pt.ss(.60,.66,pt.noise(np.asarray(P)[None],34,3)[0])[:,None]))+np.asarray(cq)[None]*w_
        iv=G('trim',0xe8dcc4);puff=G('puff',.026)*np.exp(-((ax-.205)/.055)**2)*pt.ss(.40,.52,C[:,1]);yw=.215
        ea=.0075*(1-arm)+.0115*arm+puff;g=s.torso(ea,ytop=.622,yhip=yw,skirt=s.wy(yw)-G('hem',.055),flare=lambda u:.070*pt.ss(0,.24,u)+G('flare',.135)*u,wave=.16);cx=g['C'];wy=s.wy(yw)
        pin=np.maximum.reduce([pt.ss(.50,.56,cx[:,1])*pt.ss(.24,.14,abs(cx[:,0])),s.wp(g['P'],cx),np.exp(-((g['P'][:,1]-wy)/.016)**2)*(abs(cx[:,0])<.2),.30*(g['P'][:,1]<g['P'][:,1].min()+.03)]);X=s.sim([dict(P=g['P'],F=g['F'],pin=pin,shrink=-.05,grow=.003,mass=.3,bend=.8,stiff=12)],38)[0];sr=s.put(g,X,col,G('tris',8800))
        T_band(s,sr,np.array([0,wy,s.hipc[2]+.0]),[0,1,0],-.022,.026,G('belt',0x2c1a1c),.004,44,4,.35,.2);
        q=sr.front(0,wy+.002);tube(s,[q[0]+[.020*np.cos(a)*(1 if 1 else 0),.022*np.sin(a),.008] for a in np.linspace(0,2*np.pi,15)[:-1]],.0032,0xc09a48,q[2],.95,5,True)
        T_collar_tube(s,[(-.022,.0070),(-.005,.0065),(.018,.0068),(.036,.0088),(.0385,.0092),(.0390,.0070),(.026,.0035)],iv,.05,44,-.016,1.2,rib=.0006)
        # ivory front panel with pleats + buttons
        ys=np.linspace(n0-.012,s.wy(.40),14)
        P=[];W=[];N=[]
        for i,y in enumerate(ys):
            u=i/13;hwid=.040*(1-.55*u**1.5)*pt.ss(1.04,.90,u)+.002
            for x in np.linspace(-1,1,13):q,n,w=sr.front(x*hwid,y);P.append(q+n*(.0035+.0014*(int(round((x+1)*6))%2)*(abs(x)<.95)-.003*(abs(x)>.98)));W.append(w);N.append(n)
        T_piece(s,P,W,iv,14,13,.05,N);[T_button(s,sr,sr.front(0,y)[0]+[0,0,.003],.0045,0xc9b48a,.7,seg=6) for y in np.linspace(ys[1],s.wy(.30),7)]
        q=neck_ring(s,n0+.004,.016,36,-.012)[0][0];tw=np.zeros(s.nb);tw[BI['spine_03']]=.6;tw[BI['neck_01']]=.4;P=[];N=[]
        for a in range(12):
            for r_,z in((0.011,0),(.0105,.004),(.0075,.0055),(.0,.0075)):P.append(q+[r_*np.cos(a*np.pi/6),r_*1.25*np.sin(a*np.pi/6),z+.003]);N.append([0,0,1.])
        T_piece(s,P,np.tile(tw,(len(P),1)),G('brooch',0x2d5a52),12,4,.9,N,close=True)
        G('cardigan',0) or cuffs(sr,iv,.030,None,.003,.014);s.boots(G('boots',0x231815),-.66 if not G('stockings',0) else -.70,.006,tris=1100)
        if G('stockings',0):c_=C[TF].mean(1);P,W,f,_=s.shell((c_[:,1]<-.12)&(c_[:,1]>-.71),np.full(len(V0),.0030),0,1);s.out.add(P,f,W,T_tint(s,P,G('stockings',0),.03),.12,uv=np.zeros((len(P),2)))
        if G('cardigan',0):
            cc_=G('cardigan',0);yb=s.wy(.43);top=n0+.004;hc=lambda y:.020+.052*pt.ss(yb-.12,top,y)
            ea=.022*(1-arm)+.019*arm;g=s.torso(ea,ytop=.60,yhip=.205,skirt=.03,flare=lambda u:.012*u,hw=hc);cx=g['C'];P0=g['P'];near=(np.abs(P0[:,0])<np.array([hc(y) for y in P0[:,1]])+.03)&(P0[:,2]>s.hipc[2]);pin=np.maximum.reduce([pt.ss(.50,.56,cx[:,1])*pt.ss(.24,.14,abs(cx[:,0])),s.wp(P0,cx),near*.9]);X=s.sim([dict(P=P0,F=g['F'],pin=pin,shrink=-.03,grow=.013,mass=.35,bend=1.5)],28)[0];s.trim=0;sc=s.put(g,X,cc_,3800);shoulder_seams(s,sc,cc_);cuffs(sc,cc_,.040,None,.002,.012)
            for sg in(-1,1):ys=np.linspace(top-.03,X[:,1].min()+.012,18);T_strip(s,sc,[sc.near([sg*(hc(y)+.002),y,sc.front(sg*(hc(y)+.014),y)[0][2]])[0] for y in ys],[np.array([sg*1.,0,0])]*18,[.017]*18,pt.lin(cc_)*.92,.0040,3)
            for y in np.linspace(yb-.03,X[:,1].min()+.05,5):q=sc.front(hc(y)+.011,y);T_button(s,sc,q[0]+[0,0,.002],.0055,0x4a3528,.5,seg=7)

    ex=dress2(o,HP,HT,s,c,k,arm,ax,G,flaps,cuffs)
    if o['cfg'].get('glasses'):glasses(s,o['cfg']['glasses'])
    for lo,up in(('torso','apron'),('vest','torso'),('shirt','torso'),('shirt','vest'),('stockings','trousers'),('stockings','boots')):s.out.cull(lo,up,**(dict(margin=.007,keep=.005,back=.035) if up=='apron' else {}))
    high=(s.out.G.count('boots')>0) and np.concatenate([p for p,g in zip(s.out.P,s.out.G) if g=='boots'])[:,1].max()>s.J['calf_l'][1]*.72
    s.out.cull('trousers','boots') if high else s.out.cull('boots','trousers')
    r=s.out.done();r['bones']=s.bones;ex.update(XT);r['extra']=ex;return r
# ===================== phase 2 wardrobe ======================
def shoulder_seams(s,srf,col):
    for sd,sg in(('l',1),('r',-1)):
        c=s.J['upperarm_'+sd]+np.array([-sg*.004,-.01,0]);ax=s.J['lowerarm_'+sd]-s.J['upperarm_'+sd];ax/=np.linalg.norm(ax);ax=ax*.55+np.array([sg*.45,0,0]);ax/=np.linalg.norm(ax);e1=np.cross(ax,[0,0,1.]);e1/=np.linalg.norm(e1);e2=np.cross(ax,e1);P=[];W=[]
        for a in np.linspace(0,2*np.pi,33)[:-1]:
            d=e1*np.cos(a)+e2*np.sin(a);g=srf.ray(c,d,.22)
            if g is None or np.linalg.norm(g[0]-c)>.13:continue
            P.append(g[0]+g[1]*.0013);W.append(g[2])
        if len(P)>8:
            P=np.array(P);W=np.array(W);j=np.linalg.norm(np.diff(P,axis=0),axis=1);k=int(np.argmax(np.r_[j,np.linalg.norm(P[0]-P[-1])]))+1;P=np.roll(P,-k,0);W=np.roll(W,-k,0);tube(s,P,.0013,pt.lin(col)*1.0,W,.02,4)
def patch(s,srf,p,w,h,col,thr=0xe8dcc4):
    """sewn-on repair with visible neat stitches"""
    q,n,W=srf.near(p);u=np.cross([0,1,0],n);u/=np.linalg.norm(u);v=np.cross(n,u);P=[];Ws=[];N=[];g=lambda a,b,o:(lambda r:(r[0]+r[1]*o,r[2],r[1]))(srf.near(q+u*a*w/2+v*b*h/2))
    for a in np.linspace(-1,1,6):
        for b in np.linspace(-1,1,6):e=.0005 if max(abs(a),abs(b))>.98 else .0032;x=g(a*(1-.08*b*b),b*(1-.08*a*a),e);P.append(x[0]);Ws.append(x[1]);N.append(x[2])
    T_piece(s,P,Ws,col,6,6,0,N,uvs=.02)
    for i in range(28):
        t=i/28*4;sd=int(t);f=(t-sd)*2-1;a,b=[(f,-1),(1,f),(-f,1),(-1,-f)][sd];c0=g(a*.98,b*.98,.0036);c1=g(a*.80 if sd%2 else a,b if sd%2 else b*.80,.0044)
        tube(s,[c0[0],(c0[0]+c1[0])/2+c0[2]*.0008,c1[0]],.0008,thr,c0[1],.1,3)
def pattern_band(s,rows,W,ca,cb,step=2):
    """black and white triangle border. rows: [lower (m,3), upper (m,3)] closed rings"""
    lo,up=rows;m=len(lo);P=[];K=[];T=[];Wt=[];N=[]
    for i in range(0,m,step):
        j=(i+step)%m;h=(i+step//2)%m;tri=[((lo[i],lo[j],up[h]),ca),((up[i],lo[i],up[h]),cb),((up[h],lo[j],up[j]),cb)]
        for q,c in tri:
            k=len(P);P+=list(q);K+=[pt.lin(c)]*3;Wt+=[W[i]]*3;T.append((k,k+1,k+2))
    P=np.array(P);T=np.array(T);c=P.mean(0);g=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);o=(P[T].mean(1)-c)*[1,0,1];fl=(g*o).sum(1)<0;T[fl]=T[fl][:,[0,2,1]];s.out.add(P,T,np.array(Wt),np.array(K),0,uv=np.zeros((len(P),2)))
def mittens(s,col,cuff,on=True,flower=0xf0ece2):
    J=s.J;k=s.cfg['headScale']/1.45
    for sd,sg in(('l',1),('r',-1)):
        h=J['hand_'+sd];tip=s.o['T']['middle_03_'+sd];ax=tip-h;L=np.linalg.norm(ax);ax/=L;y=J['index_01_'+sd]-J['pinky_01_'+sd];wd=np.linalg.norm(y);y-=ax*(y@ax);y/=np.linalg.norm(y);n=np.cross(ax,y)
        back=np.cross(J['index_01_'+sd]-h,J['pinky_01_'+sd]-h)*(1 if sd=='l' else -1);n=n if n@back>0 else -n;wb=lambda t:(lambda w:w)(np.eye(s.nb)[BI['hand_'+sd]]*(1-pt.ss(.40,.55,t))+np.eye(s.nb)[BI['middle_01_'+sd]]*pt.ss(.40,.55,t)*(1-pt.ss(.62,.78,t))+np.eye(s.nb)[BI['middle_02_'+sd]]*pt.ss(.62,.78,t))
        P=[];W=[];N=[];sec=[(-.30,.62,1.05),(-.16,.66,1.05),(.0,.66,1.0),(.2,.78,1.1),(.42,.84,1.15),(.62,.82,1.05),(.82,.74,.95),(.98,.52,.75),(1.07,.24,.4),(1.09,.01,.02)];m=14;prox=wd/2+.012
        for t,a,b in sec:
            for i in range(m):an=2*np.pi*i/m;d=y*np.cos(an)*a/.80*prox*1.12+n*np.sin(an)*b*.0235*max(1,wd/.055);P.append(h+ax*L*t+d+n*.001);W.append(wb(t));N.append(d+ax*(t-.5)*.02)
        ns=len(sec);T_piece(s,P,W,col,ns,m,0,N,uvs=.3) if 0 else s.out.add(np.array(P),orient(np.array(P),np.array([(a*m+i,(a+1)*m+i,(a+1)*m+(i+1)%m,a*m+(i+1)%m) for a in range(ns-1) for i in range(m)]),np.array(N)),np.array(W),T_tint(s,np.array(P),col),0,uv=np.array([[i/m*.16,a*.03] for a in range(ns) for i in range(m)]))
        # thumb
        a,b,c=J['thumb_01_'+sd],J['thumb_02_'+sd],s.o['T']['thumb_03_'+sd];pts=cr([a*.7+h*.3,a,b,c+(c-b)*.18],8);P=[];W=[];N=[]
        for i,p in enumerate(pts):
            t=pts[min(7,i+1)]-pts[max(0,i-1)];t/=np.linalg.norm(t);e=np.cross(t,n);e/=np.linalg.norm(e);f=np.cross(t,e);rr=.0165*max(.8,wd/.055)*[.9,1,1.05,1.05,1,.9,.68,.05][i]
            for j in range(9):an=2*np.pi*j/8;d=e*np.cos(an)+f*np.sin(an);P.append(p+d*rr);N.append(d);w=np.zeros(s.nb);u=i/7;w[BI['thumb_01_'+sd]]=1-pt.ss(.45,.6,u);w[BI['thumb_02_'+sd]]=pt.ss(.45,.6,u);W.append(w)
        T_piece(s,P,W,col,8,9,0,N,uvs=.3)
        if cuff is not None:
            for t_,L_ in((-.27,.016),(-.02,.012)):
                ring=[h+ax*L*t_+y*np.cos(q)*prox*.92+n*np.sin(q)*.0255*max(1,wd/.055) for q in np.linspace(0,2*np.pi,15)];T_furline(s,np.array(ring),np.array([p-(h+ax*L*t_)+ax*.004 for p in ring]),L_,.0045,cuff,5,[np.eye(s.nb)[BI['hand_'+sd]]]*15,.7,.1,3)
        if flower is not None:
            c=h+ax*L*.12+n*.0265*max(1,wd/.055);w=np.eye(s.nb)[BI['hand_'+sd]]
            for q in range(5):
                cc=c+(y*np.cos(q*np.pi/2+.78)+ax*np.sin(q*np.pi/2+.78))*.0085*(q<4);P=[cc+n*.002]+[cc+(y*np.cos(z)+ax*np.sin(z))*(.0062 if q<4 else .0034)+n*(.0006+.002*(q==4)) for z in np.linspace(0,2*np.pi,9)[:-1]];T=np.array([(0,1+z,1+(z+1)%8) for z in range(8)]);T=T if np.cross(P[1]-P[0],P[2]-P[0])@n>0 else T[:,::-1];s.out.add(np.array(P),T,np.tile(w,(9,1)),pt.lin(flower if q<4 else 0xb8443a),.25,uv=np.zeros((9,2)))
def boots_soft(s,col,top=-.47,fur=None,tie=0xd8c49a,pattern=False):
    """hide mukluk / slipper"""
    s.boots(col,top,.0105,sole=pt.lin(col)*.62,tris=1300,gloss=.0,sh=.006,flat=1)
    f=TF[C[TF].mean(1)[:,1]<top+.12];S_=Srf(s.S+s.SN*.013,f,s.SW,s.SN)
    for sd in'lr':
        kn,an=s.J['calf_'+sd],s.J['foot_'+sd];
        def ring(y,g=.0):
            c=an+(kn-an)*((y-an[1])/(kn[1]-an[1]));P=[];W=[];D=[]
            for a in np.linspace(0,2*np.pi,19):d=np.array([np.sin(a),0,np.cos(a)]);h=S_.ray(c,d,.2) or S_.near(c+d*.05);P.append(h[0]+d*g);W.append(h[2]);D.append(d)
            return np.array(P),np.array(W),np.array(D)
        ys=s.S[TV][np.abs(C[TV,1]-top)<.02][:,1].mean()
        if fur is not None:P,W,D=ring(ys-.012,.002);T_furline(s,P,D-np.array([0,.25,0]),.020,.006,fur,7,W,.6,.35,5)
        if tie is not None:
            y=an[1]+.030;P,W,D=ring(y,.002);tube(s,P[:-1],.0022,tie,W[:-1],.05,5,True)
            q=P[0]+[0,0,.002]
            for sg in(-1,1):tube(s,cr([q,q+[sg*.012,.004,.006],q+[sg*.016,-.012,.008],q+[sg*.010,-.030,.007]],8),.0016,tie,W[0],.05,4)
def ruff_down(s,col,tip,L=.085,n=16,back=.03):
    n0=s.J['neck_01'][1];c=s.J['neck_01'].copy();sw=s.J['upperarm_l'][0];P=[];D=[];W=[];m=27
    sr=Srf(s.S+s.SN*.03,TF[(C[TF].mean(1)[:,1]>.40)],s.SW,s.SN)
    for a in np.linspace(0,2*np.pi,m):
        d=np.array([np.sin(a),0,np.cos(a)]);p=np.array([c[0]+d[0]*sw*.62,n0+.014-.040*np.cos(a),c[2]+.012+d[2]*(.088 if d[2]>0 else .10)]);q,nn,w=sr.near(p);p[1]=max(p[1],q[1]+.010) if abs(p[0]-q[0])<.03 else p[1];P.append(p);D.append(d*.92+np.array([0,.24-.30*max(0,np.cos(a)),0]));ww=np.zeros(s.nb);ww[BI['spine_03']]=.72;ww[BI['neck_01']]=.28;W.append(ww)
    P,D=np.array(P),np.array(D);tube(s,P[:-1],.017,pt.lin(col)*.8,np.array(W)[:-1],0,7,True);T_furline(s,P,D,L,.0036,col,int(n*1.9),W,.85,.5,7,tip,2,.012);return P
def hood_down(s,col):
    """soft bag of the lowered hood behind the neck"""
    n0=s.J['neck_01'][1];c=np.array([0,n0-.005,s.J['neck_01'][2]-.055]);P=[];N=[];W=[];m,n=17,9;sw=s.J['upperarm_l'][0]
    for i in range(m):
        a=-np.pi*.62+1.24*np.pi*i/(m-1)
        for j in range(n):
            b=j/(n-1)*np.pi*.95;r=.030+.030*np.sin(b);q=c+np.array([np.sin(a)*sw*.70,.012-.055*np.cos(a)*(b/np.pi)-.018*j/(n-1),-np.cos(a)*.060])+np.array([np.sin(a)*.6,0,-np.cos(a)])*r*np.sin(b)*.9+np.array([0,np.cos(b)*r*1.15,0]);P.append(q);N.append([np.sin(a),.4,-np.cos(a)]);w=np.zeros(s.nb);w[BI['spine_03']]=.85;w[BI['neck_01']]=.15;W.append(w)
    T_piece(s,P,W,col,m,n,0,N)
def hood_up(s,col,ruff,tip,L=.075,per=15,HP=None):
    k=s.cfg['headScale']/1.45;V=s.V;f=F[FG=='body'];sk=Srf(V,f[bd.HW[f].min(1)>.5],np.zeros((len(V0),1)));q=np.where((bd.HW>.6)&(np.arange(len(V0))<13380))[0];c=np.array([0,(V[134,1]*.7+V[881,1]*.3),V[q,2].mean()-.01]);n0=s.J['neck_01'][1]
    fa=np.array([0,-.10,1.]);fa/=np.linalg.norm(fa);e1=np.array([1.,0,0]);e2=np.cross(fa,e1);m=34;ths=np.radians([66,72,82,95,110,125,140,155,168,179]);P=np.zeros((len(ths),m,3));D=np.zeros_like(P)
    for i,th in enumerate(ths):
        for j in range(m):
            a=2*np.pi*j/m;d=fa*np.cos(th)+(e1*np.cos(a)+e2*np.sin(a))*np.sin(th);h=sk.ray(c+d*.5,-d,.5);r=np.linalg.norm(h[0]-c) if h else .12;D[i,j]=d;P[i,j]=c+d*(max(r,.105*k)+(.030+.016*pt.ss(80,120,np.degrees(th)))*k)
    for i in range(len(ths)):# below the jaw drape to the shoulders
        for j in range(m):
            if P[i,j,1]<n0+.045:P[i,j,1]=n0+.045-(n0+.045-P[i,j,1])*.35;o=P[i,j]*[1,0,1]-s.J['neck_01']*[1,0,1];l=np.linalg.norm(o)+1e-6;P[i,j]+=o/l*max(0,.105-l)
    for _ in range(5):
        Q=P.copy();Q[1:-1]=(P[:-2]+P[2:]+2*P[1:-1])/4;Q=(np.roll(Q,1,1)+np.roll(Q,-1,1)+2*Q)/4;P=Q
    W=np.zeros((len(ths)*m,s.nb));y=P.reshape(-1,3)[:,1];w=pt.ss(n0-.01,n0+.10,y);W[:,BI['head']]=.95*w+.05;W[:,BI['spine_03']]=.95*(1-w);X=P.reshape(-1,3);s.out.add(X,orient(X,np.array([(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(len(ths)-1) for j in range(m)]),D.reshape(-1,3)),W,T_tint(s,X,col),0,uv=np.stack([np.tile(np.abs(np.linspace(-1,1,m))*.3,len(ths)),X[:,1]],1))
    # throat piece so no gap shows under the chin
    R0,D0=neck_ring(s,n0+.01,.03,24,-.01);
    e=np.r_[P[0],P[0][:1]];o=np.array([(p-c)-fa*((p-c)@fa) for p in e]);o/=np.linalg.norm(o,axis=1,keepdims=True);o=o*.92+fa*.42;We=np.r_[W[:m],W[:1]];tube(s,P[0],.014*k,pt.lin(ruff)*.8,W[:m],0,7,True);T_furline(s,e,o,L*k,.0034*k,ruff,int(per*1.7),We,.8,.28,9,tip,2,.010)
def flat_yoke(s,g,y0,y1,f=230.,a=.0022):
    P=g['P'];N=normals(P,g['F']);m=(P[:,2]>s.hipc[2]+.01)&(np.abs(P[:,0])<.15);w=pt.ss(y0,y0+.02,P[:,1])*pt.ss(y1+.01,y1-.012,P[:,1])*m;g['P']=P+N*(w*a*np.sin(P[:,0]*f))[:,None]
def dress2(o,HP,HT,s,c,k,arm,ax,G,flaps,cuffs):
    J=s.J;n0=J['neck_01'][1];X_={}
    def hang(cx,extra):return np.maximum.reduce([pt.ss(.50,.56,cx[:,1])*pt.ss(.24,.14,abs(cx[:,0])),s.wp(g_[0],cx)]+extra)
    g_=[None]
    def extra(name,fn):
        old=s.out;s.out=Out();fn();X_[name]=s.out.done();s.out=old
    if k=='blouse':
        top=G('color',0xe9dfc8);sk=G('skirt',0x2e2f33);yw=.215;wy=s.wy(yw);cf=lambda P:np.where((P[:,1]>wy)[:,None],pt.lin(top),pt.lin(sk))
        ea=.0095*(1-arm)+.0125*arm+.013*np.exp(-((ax-.40)/.05)**2)+.010*np.exp(-((ax-.205)/.05)**2)*pt.ss(.40,.52,C[:,1])+.006*np.exp(-((C[:,1]-.27)/.05)**2)*(1-arm)
        g=s.torso(ea,ytop=.622,yhip=yw,skirt=wy-G('hem',.10),flare=lambda u:.060*pt.ss(0,.22,u)+G('flare',.105)*u,wave=.13);cx=g['C'];g['K']=np.where(((g['P'][:,1]>wy)|((np.abs(cx[:,0])>.19)&(cx[:,1]>.2))|(np.abs(cx[:,0])>.3))[:,None],pt.lin(top),pt.lin(sk));flat_yoke(s,g,s.wy(.33),s.wy(.50));P=g['P']
        X=s.sim([dict(P=P,F=g['F'],pin=(g_.__setitem__(0,g['P']) or hang)(cx,[np.exp(-((P[:,1]-wy)/.016)**2)*(abs(cx[:,0])<.2),.3*(P[:,1]<P[:,1].min()+.03)]),shrink=-.055,grow=.003,mass=.3,bend=.8,stiff=12)],36)[0];sr=s.put(g,X,cf,G('tris',9800))
        T_band(s,sr,np.array([0,wy,s.hipc[2]]),[0,1,0],-.024,.026,sk,.0085,48,4,.35,0);shoulder_seams(s,sr,top)
        # round Peter Pan collar
        R,D=neck_ring(s,n0+.012,.008,41,-.020);m=41;pts=[];w=[];d=[]
        for i in range(m):a=2*np.pi*(i+.5)/m;q=min(a,2*np.pi-a);pts.append(R[i]);w.append(G('collarW',.052)*np.sqrt(max(0,1-(1-min(1,(q-.04)/.42))**2))+.001);d.append(D[i]*.75+[0,-.65,0])
        T_strip(s,sr,pts,d,w,G('collar',top),.0085,6,roll=.005);T_collar_tube(s,[(-.012,.006),(.004,.006),(.012,.0085),(.008,.0110)],G('collar',top),0,41,-.018,1.,vis='fall')
        ys=np.linspace(n0-.02,wy+.03,16);T_strip(s,sr,[sr.front(-.011,y)[0] for y in ys],[np.array([1.,0,0])]*16,[.022]*16,top,.0030,3);[T_button(s,sr,sr.front(0,y)[0]+[0,0,.003],.0050,0xf2ece0,.55,seg=7) for y in np.linspace(ys[1],ys[-2],6)]
        tw=np.zeros(s.nb);tw[BI['spine_03']]=.6;tw[BI['neck_01']]=.4;T_button(s,sr,None,.0082,0xe9dfc8,.45,(R[0]+[0,-.002,.0045],np.array([0,.15,.99]),tw),seg=10)
        # yoke seam
        for sg in(-1,1):yy=s.wy(.50);q=[sr.front(sg*x,yy+.10*x) for x in np.linspace(.012,.115,12)];tube(s,[a[0]+a[1]*.001 for a in q],.0015,pt.lin(top)*.8,np.array([a[2] for a in q]),0,4)
        cuffs(sr,top,.034,0xf2ece0,.003,.010)
        if G('patches',0):
            for sd in'lr':e=J['lowerarm_'+sd];patch(s,sr,e+np.array([0,-.01,-.09]),.052,.056,G('patchc',0x7d5a3c))
        if G('apron',0):
            ac=G('apron',0);P=[];W=[];N=[];h=wy+.012;m,n=31,24
            for j in range(n):
                v=j/(n-1);y=h-v*G('apronL',.50)
                for i in range(m):
                    u=i/(m-1)*2-1;z=u*(.92 if v<.9 else .92-.10*((v-.9)/.1)*abs(u)**3);a=z*1.05;c0=np.array([0,y,s.hipc[2]]);dv=np.array([np.sin(a),0,np.cos(a)]);q=sr.ray(c0+dv*.7,-dv,.75) or sr.near(c0+dv*.2);P.append(q[0]+dv*(.012+.002*np.sin(u*17)*v));W.append(q[2]);N.append(q[1])
            P=np.array(P).reshape(n,m,3);W=np.array(W).reshape(n,m,-1);N=np.array(N).reshape(n,m,3)
            for _ in range(5):
                for X_a in(P,W,N):X_a[1:-1]=(X_a[:-2]+2*X_a[1:-1]+X_a[2:])/4;X_a[:,1:-1]=(X_a[:,:-2]+2*X_a[:,1:-1]+X_a[:,2:])/4
            # smoothing may sink it: lift every point back in front of the skirt
            for j in range(n):
                for i in range(m):
                    dv=P[j,i]-np.array([0,P[j,i,1],s.hipc[2]]);dv/=np.linalg.norm(dv);h=sr.ray(P[j,i]+dv*.4,-dv,.6)
                    if h is not None:P[j,i]+=dv*max(0,.009-(P[j,i]-h[0])@dv)
            s.out.tag='apron';T_piece(s,P.reshape(-1,3),W.reshape(n*m,-1),ac,n,m,0,N.reshape(-1,3),uvs=.6);s.out.tag='';T_band(s,sr,np.array([0,wy+.004,s.hipc[2]]),[0,1,0],-.010,.012,ac,.0065,44,3,.35,0)
        c_=C[TF].mean(1);P,W,f,_=s.shell((c_[:,1]<-.12)&(c_[:,1]>-.66),np.full(len(V0),.0035),0,1);s.out.tag='stockings';s.out.add(P,f,W,T_tint(s,P,G('stockings',0x2c2a2c)),0,uv=np.zeros((len(P),2)));s.out.tag='';boots_soft(s,G('boots',0xa98458),-.60,None)
    if k=='parka':
        col=G('color',0x6b4a30);L=G('length',.36);furry=G('furry',1);ea=(G('ease',.030)*(1-arm)+G('easeArm',.026)*arm+.008*np.exp(-((C[:,1]-.25)/.14)**2)*(1-arm))*(1-.45*pt.ss(.52,.58,C[:,1])*(1-arm))
        g=s.torso(ea,ytop=.622,skirt=L,flare=lambda u:.014+G('flare',.075)*u,wave=.10);cx=g['C'];P=g['P'];X=s.sim([dict(P=P,F=g['F'],pin=(g_.__setitem__(0,g['P']) or hang)(cx,[]),shrink=G('shrink',-.09),legs=.022,grow=.014,mass=.55,bend=3.)],32)[0]
        cf=G('colorf',None);
        if furry:
            c0=pt.lin(col)
            def cf(P):
                n=pt.fbm(P[None]*[1,.55,1],14,3,8)[0];n2=pt.fbm(P[None],5,2,31)[0];return c0*(.70+.65*n)[:,None]*(1+.35*(n2-.5))[:,None]
        sr=s.put(g,X,cf or col,G('tris',5600));shoulder_seams(s,sr,col)
        r=np.random.default_rng(12)
        if furry:# sparse guard hairs: silhouette reads as fur
            n=G('tufts',520);t=g['F'];A=np.linalg.norm(np.cross(X[t[:,2]]-X[t[:,0]],X[t[:,3]]-X[t[:,1]]),axis=1);N=normals(X,t)
            for i in r.choice(len(t),n,p=A/A.sum()):
                b=r.dirichlet([1]*4);p=b@X[t[i]];nn=b@N[t[i]];w=b@g['W'][t[i]];dn_=np.array([0,-1.,0])-nn*(-nn[1]);dn_/=np.linalg.norm(dn_)+1e-9;cc0=c0*r.uniform(.42,.62);T_card(s,p-nn*.001,dn_+nn*.16+r.normal(0,.10,3),r.uniform(.024,.040),.0075,cc0,cc0,w,.15,nn,2,None,int(r.integers(0,3)),(1.,1.));s.out.K[-1][:,3]=.995
        # hem ring
        lo=min(loops(g['F']),key=lambda l:X[l][:,1].mean());H=X[lo];Wh=g['W'][lo];N=normals(X,g['F'])[lo];az=np.arctan2(H[:,0],H[:,2]-s.hipc[2]);i=np.argsort(az);H,Wh,N=H[i],Wh[i],N[i];m=72;aa=np.linspace(-np.pi,np.pi,m+1)[:-1];it=lambda A:np.stack([np.interp(aa,az[i],A[:,q],period=2*np.pi) for q in range(A.shape[1])],1);H=it(H);Wh=it(Wh);O=H-[0,0,s.hipc[2]];O[:,1]=0;O/=np.linalg.norm(O,axis=1,keepdims=True);hy=H[:,1].mean();H[:,1]=hy+(H[:,1]-hy)*.5
        ub=.012
        if G('border',0):
            pattern_band(s,[H+O*.004+[0,.012,0],H+O*.0045+[0,.046,0]],Wh,0x1c1a19,0xece6d8);
            for yy in(.010,.048):tube(s,H+O*.0045+[0,yy,0],.0022,0x1c1a19,Wh,0,4,True)
        if G('hemfur',None) is not None:T_furline(s,np.r_[H,H[:1]]+[0,.008,0],np.r_[O,O[:1]]*.55-[0,.8,0],.024,.0032,G('hemfur',0),7,np.r_[Wh,Wh[:1]],.55,.1,4)
        # cuffs
        for sd in'lr':
            a,b=J['lowerarm_'+sd],J['hand_'+sd];d=(b-a)/np.linalg.norm(b-a);e=b-d*.012;x=np.cross(d,[0,0,1.]);x/=np.linalg.norm(x);z=np.cross(d,x);P=[];D=[];W=[]
            for q in np.linspace(0,2*np.pi,15):v=x*np.cos(q)+z*np.sin(q);h=sr.ray(e,v,.12) or sr.near(e+v*.04);P.append(h[0]);D.append(v+d*.35);W.append(h[2])
            if G('cufffur',None) is not None:T_furline(s,np.array(P),np.array(D),.018,.0030,G('cufffur',0),13,W,.75,.15,6)
            if G('patches',0):patch(s,sr,a+np.array([0,-.01,-.10]),.060,.062,G('patchc',0x3c2c20))
        if G('belt',None) is not None:
            y=s.wy(.20);T_band(s,sr,np.array([0,y,s.hipc[2]]),[0,1,0],-.024,.024,G('belt',0),.004,44,4,.4,.55);q=sr.front(0,y);tube(s,[q[0]+[.030*np.sign(np.cos(a))*abs(np.cos(a))**.4,.026*np.sign(np.sin(a))*abs(np.sin(a))**.4,.010] for a in np.linspace(0,2*np.pi,17)[:-1]],.0035,0xb09a68,q[2],.95,5,True)
        if G('pocket',0):
            P=[];W=[];N=[];y=s.wy(.13)
            for a in np.linspace(-1,1,9):
                for b in np.linspace(0,1,6):q=sr.front(a*.105*(1-.12*(1-b)),y-b*.13+.0);P.append(q[0]+q[1]*(.0005 if (b>.95 or b<.02 or abs(a)>.98) else .008));W.append(q[2]);N.append(q[1])
            T_piece(s,P,W,col,9,6,0,N)
        if G('jumper',None) is not None:T_collar_tube(s,[(-.018,.010),(.005,.010),(.020,.013),(.034,.016),(.042,.012),(.036,.005)],G('jumper',0),0,40,-.014,2.2,rib=.0011)
        ru,ti=G('ruff',0xcdbd9f),G('rufftip',0x8d7450);RL=G('ruffL',.085)
        def dn():hood_down(s,cf if cf is not None else col);ruff_down(s,ru,ti,RL,G('ruffN',17))
        extra('hoodDown',dn);extra('hoodUp',lambda:hood_up(s,cf if cf is not None else col,ru,ti,RL*.92,G('ruffN',17)-2))
        if G('mittens',None) is not None:
            mc=G('mittens',0);mf=G('mitfur',0x4a3322);extra('mittens',lambda:mittens(s,mc,mf,True,G('flower',None)))
            if G('cord',None) is not None:# braided wool cord around the neck
                cc=G('cord',0)
                def cord():
                    n1=n0-.03;L_=[];A=s.wy(.47);wr=J['pelvis'][1]+.02
                    for sg in(1,-1):
                        p=[(sg*.070,n1+.025),(sg*.085,A+.02),(sg*.105,s.wy(.36)),(sg*.125,s.wy(.22)),(sg*.135,wr)];q=cr([np.r_[sr.front(x,y)[0]] for x,y in p],26);g_=[sr.near(z) for z in q];gp=np.array([a[0] for a in g_]);[gp.__setitem__(slice(1,-1),(gp[:-2]+2*gp[1:-1]+gp[2:])/4) for _ in range(6)];g_=[(gp[i],a[1],a[2]) for i,a in enumerate(g_)];tube(s,[a[0]+a[1]*(.006+.0014*np.sin(i*2.1)) for i,a in enumerate(g_)],.0043,cc,np.array([a[2] for a in g_]),0,5)
                        for t in(5,25):
                            for j in range(46):d=r.normal(0,1,3);d/=np.linalg.norm(d);T_tuft(s,g_[t][0]+g_[t][1]*.010,d,.0135,.0032,pt.lin(cc)*r.uniform(.6,1.),g_[t][2],0,2)
                    q=cr([sr.front(.083,A+.035)[0],sr.front(.045,A-.045)[0],sr.front(-.02,A-.052)[0],sr.front(-.083,A+.035)[0]],20);g_=[sr.near(z) for z in q];gp=np.array([a[0] for a in g_]);[gp.__setitem__(slice(1,-1),(gp[:-2]+2*gp[1:-1]+gp[2:])/4) for _ in range(6)];g_=[(gp[i],a[1],a[2]) for i,a in enumerate(g_)];tube(s,[a[0]+a[1]*(.006+.0014*np.sin(i*2.1)) for i,a in enumerate(g_)],.0043,cc,np.array([a[2] for a in g_]),0,5)
                cord()
        if G('skirt',None) is not None:# pleated underskirt below the hem
            P=[];N=[];m=88;yh=hy+.10;n=5;y1=G('skirtHem',.17)
            for a in np.arange(m)/m*2*np.pi:
                d=np.array([np.sin(a),0,np.cos(a)])
                for j in range(n):v=j/(n-1);R=(.105+.02*v)*(1+.05*v*np.sin(a*22));P.append(np.array([d[0]*R*1.12,yh+(y1-yh)*v,s.hipc[2]+d[2]*R*.95]));N.append(d)
            P=np.array(P);T_piece(s,P,s.skirtw(P),G('skirt',0),m,n,0,N,close=True,uvs=.1);boots_soft(s,G('boots',0x8a6844),-.45,G('bootfur',0x5a4030))
        else:s.trousers(G('trousers',0x3a332c),-.52,900,.006,-.10,-.02);s.boots(G('boots',0x4a3524),-.42,.0125,cuff=G('boots',0x4a3524),tris=1900,gloss=.3)
    if k in('sweater','undershirt'):
        col=G('color',0x3d4a55);kn=k=='sweater';ea=(.0125 if kn else G('ease',.016))*(1-arm)+(.0115 if kn else G('easeArm',.014))*arm+(.012*pt.ss(.22,.06,C[:,1])*(1-arm) if kn else 0);yb=s.wy(.44);top=n0+.006;hw=None if kn else (lambda y:0 if y<yb else .004+.030*((y-yb)/(top-yb))**.9)
        g=s.torso(ea,ytop=.622,skirt=.09 if not (kn and s.cfg.get('fit') and s.cfg.get('folds')) else .018,flare=lambda u:-.004*u+(0 if kn else .016*u),hw=hw);X=s.sim([dict(P=g['P'],F=g['F'],pin=(g_.__setitem__(0,g['P']) or hang)(g['C'],[]),shrink=-.09 if kn else -.13,grow=.004,mass=.4)],30)[0];sr=s.put(g,X,col,G('tris',5200));shoulder_seams(s,sr,col)
        if kn and G('lifebelt',0):extra('lifebelt',lambda:lifebelt(s,sr))
        pj=G('pyjama',None)
        if kn and pj is not None:
            T_collar_tube(s,[(-.020,.011),(.000,.012),(.007,.015),(.012,.015),(.010,.010),(-.002,.006)],col,0,44,-.020,2.2,rib=.0009)
            m=97;R,D=neck_ring(s,n0+.015,.0135,m,-.020);ca,cb=pt.lin(pj[0]),pt.lin(pj[1]);P=[];W=[];N=[];K=[];col_=lambda i:cb if i%6 in(0,1) else ca
            kk=[]
            for i in range(m):kk+=[col_(i)]*4
            T_collar_tube(s,[(-.010,.0070),(.006,.0085),(.0165,.0110),(.0160,.0135)],np.array(kk),0,m,-.020,.3)
            for i in range(m):# small flat collar with two short points
                a=2*np.pi*(i+.5)/m;q=min(a,2*np.pi-a);tip=np.exp(-((q-.27)/.20)**2);w_=(.026+.020*tip)*pt.ss(.07,.19,q)+.001;d=D[i]*(.50+.10*tip)+np.array([0,-.85,0]);d/=np.linalg.norm(d)
                for u in np.linspace(0,1,7):
                    fr=R[i]+d*w_*u+D[i]*.0035*np.sin(np.pi*min(1,u*2));g_q,nn,ww=sr.near(fr);fr=g_q+nn*.0050 if (fr-g_q)@nn<.0050 else fr;P.append(fr);W.append(ww);N.append(D[i]+[0,.5,0]);K.append(col_(i)*(.93+.07*(u<.9)))
            T_piece(s,P,W,np.array(K),m,7,0,N,close=True,uvs=.3)
        elif kn:T_collar_tube(s,[(-.018,.010),(.005,.010),(.020,.013),(.034,.017),(.044,.015),(.047,.009),(.040,.004)],col,0,44,-.014,2.2,rib=.0011)
        if kn:cuffs(sr,col,.045,None,.002,.012);T_band(s,sr,np.array([0,X[:,1].min()+.03,s.hipc[2]]),[0,1,0],-.026,.024,col,.002,48,4,.35,0,wave=lambda t,h:.0012*np.sin(t*40))
        else:
            for sg in(-1,1):T_strip(s,sr,[sr.near([sg*(hw(y)+.002),y,sr.front(sg*(hw(y)+.012),y)[0][2]])[0] for y in np.linspace(yb,top-.012,10)],[np.array([sg*1.,0,0])]*10,[.015]*10,pt.lin(col)*.9,.0025,3)
            [T_button(s,sr,sr.front(.004,y)[0],.0058,0xd9cdb4,.4,seg=7) for y in(yb-.012,yb-.045)];cuffs(sr,pt.lin(col)*.92,.035,None,.002,.010)
        s.trousers(G('trousers',0x35302b),-.52 if G('high',1) else -.735,1500,.012,.005,-.06);s.boots(G('boots',0x2f2119),-.42 if G('high',1) else -.655,.0125 if G('high',1) else .009,tris=1500,gloss=G('gloss',.62))
    if k=='battledress':
        col=G('color',0x6a6040);yw=.155;ea=.021*(1-arm)+.0165*arm+.010*np.exp(-((C[:,1]-.24)/.06)**2)*(1-arm);g=s.torso(ea,ytop=.622,yhip=yw,skirt=.022,flare=lambda u:-.012*u);X=s.sim([dict(P=g['P'],F=g['F'],pin=(g_.__setitem__(0,g['P']) or hang)(g['C'],[(g['P'][:,1]<g['P'][:,1].min()+.02)*.9]),shrink=-.10,grow=.007,mass=.45,bend=2.)],30)[0];sr=s.put(g,X,col,G('tris',5000));shoulder_seams(s,sr,col);wy=X[:,1].min()+.020
        T_band(s,sr,np.array([0,wy,s.hipc[2]]),[0,1,0],-.024,.022,col,.0045,44,4,.35,0);ys=np.linspace(n0-.020,wy-.018,18);T_strip(s,sr,[sr.front(.019,y)[0] for y in ys],[np.array([-1.,0,0])]*18,[.038]*18,col,.0035,4)
        q=sr.front(-.045,wy);tube(s,[q[0]+q[1]*.006+[.013*np.sign(np.cos(a))*abs(np.cos(a))**.5,.013*np.sign(np.sin(a))*abs(np.sin(a))**.5,0] for a in np.linspace(0,2*np.pi,13)[:-1]],.0018,0x6f6a55,q[2],.7,4,True)
        T_collar_tube(s,[(-.018,.0075),(.004,.0085),(.020,.0105),(.030,.013),(.032,.0165)],col,0,40,-.022,1.);R,D=neck_ring(s,n0+.030,.0165,41,-.022);pts=[];w=[];d=[]
        for i in range(41):a=2*np.pi*(i+.5)/41;q=min(a,2*np.pi-a);tip=np.exp(-((q-.26)/.22)**2);pts.append(R[i]);w.append((.044+.022*tip)*pt.ss(.02,.20,q)+.0015);d.append(D[i]*(.55+.15*tip)+np.array([0,-.85,0]))
        P=[];W=[];N=[]
        for i in range(41):
            dd=d[i]/np.linalg.norm(d[i])
            for u in np.linspace(0,1,6):
                fr=pts[i]+dd*w[i]*u+D[i]*.004*np.sin(np.pi*min(1,u*2));q,nn,ww=sr.near(fr);fr=q+nn*.0055 if (fr-q)@nn<.0055 else fr;P.append(fr);W.append(ww);N.append(D[i]+[0,.4,0])
        T_piece(s,P,W,col,41,6,0,N,close=True)
        for sg in(-1,1):# chest pockets with pleat and flap
            P=[];W=[];N=[];yy=s.wy(.445);x0=.086
            for a in np.linspace(-1,1,9):
                for b_ in np.linspace(0,1,7):q=sr.front(sg*x0+a*.050,yy-b_*.098);P.append(q[0]+q[1]*(.0005 if (b_>.97 or b_<.02 or abs(a)>.98) else .0075+.003*(abs(a)<.13)));W.append(q[2]);N.append(q[1])
            T_piece(s,P,W,col,9,7,0,N);P=[];W=[];N=[]
            for a in np.linspace(-1,1,9):
                for b,of in((0,.0),(0,.0095),(.5,.0125),(.95,.0120),(1,.0100),(1,.002)):q=sr.front(sg*x0+a*.053,yy+.006-.036*b*(1-.30*abs(a)**1.3));P.append(q[0]+q[1]*of);W.append(q[2]);N.append(q[1])
            T_piece(s,P,W,col,9,6,0,N)
            x1=s.J['upperarm_l'][0];Z=[];ps=[]
            for u in np.linspace(.40,1.02,8):
                q=sr.ray((sg*x1*u,n0+.3,s.J['upperarm_l'][2]+.004),(0,-1,0))
                if q is not None:ps.append(q[0])
            T_strip(s,sr,[p-[0,0,.018] for p in ps],[np.array([0,0,1.])]*len(ps),[.036]*len(ps),col,.0045,4)
        cuffs(sr,col,.040,None,.003,.012)
        s.trousers(G('trousers',col),-.665,2100,.017,.215,-.05);wb=G('web',0x8c825c)
        c_=C[TF].mean(1);P,W,f,_=s.shell((c_[:,1]<-.605)&(c_[:,1]>-.725),np.full(len(V0),.021),1,2);s.out.add(P,f,W,T_tint(s,P,wb),0,uv=P[:,:2]);s.boots(G('boots',0x1d1613),-.67,.0095,tris=1300,gloss=.35)
        def web():
            y=wy+.004;T_band(s,sr,np.array([0,y,s.hipc[2]]),[0,1,0],-.026,.026,wb,.0095,44,4,.4,0);q=sr.front(0,y);T_piece(s,[q[0]+[a*.024,b_*.021,.0125+.004*(1-abs(a))] for a in(-1,-.6,.6,1) for b_ in(-1,0,1)],[q[2]]*12,0x9a8347,4,3,.7,[[0,0,1.]]*12)
            for sg in(-1,1):
                ps=[]
                for u in np.linspace(0,1,12):yy=y+.02+(n0-.045-y-.02)*u;ps.append(sr.front(sg*(.085-.0*u),yy))
                for z in(.05,.02,-.02,-.05):
                    q=sr.ray((sg*.085,n0+.35,s.J['neck_01'][2]+z),(0,-1,0)) or ps[-1];ps.append(q)
                for u in np.linspace(1,0,12):yy=y+.02+(n0-.055-y-.02)*u;x=sg*(.085-.12*(1-u));q=sr.ray((x,yy,-.7),(0,0,1.)) or ps[-1];ps.append(q)
                X_=smooth(np.array([q[0]+q[1]*.0075 for q in ps]),2,adj(np.array([(i,i+1,i+1,i) for i in range(len(ps)-1)]),len(ps)));P=[];W=[];N=[]
                for q,x_ in zip(ps,X_):
                    for a in(-1,-.9,.9,1):P.append(x_+np.array([a*.0165,0,0])-q[1]*(.004*(abs(a)>.95)));W.append(q[2]);N.append(q[1])
                T_piece(s,P,W,wb,len(ps),4,0,N)
                pq=sr.front(sg*.088,y+.012);wv=pq[2];P=[];N=[]# ammunition pouch
                n_=pq[1]*[1,0,1];n_/=np.linalg.norm(n_);x_=np.cross([0,1.,0],n_)
                for b_,g_1,dz in((-1,.1,1),(-1,.97,1),(-.9,1,1),(.45,1,1.0),(.46,1.05,1.05),(.85,1.05,1.05),(1,.95,1),(1.02,.1,1)):
                    for a in range(16):
                        t=2*np.pi*a/16;u=np.sign(np.cos(t))*abs(np.cos(t))**.35*g_1;v=np.sign(np.sin(t))*abs(np.sin(t))**.35*g_1;P.append(pq[0]+x_*u*.040+n_*(.026+v*.024*dz)+[0,b_*.055,0]);N.append(x_*u+n_*v+[0,.4*b_,0])
                P=np.array(P);F_=orient(P,np.array([(i*16+a,(i+1)*16+a,(i+1)*16+(a+1)%16,i*16+(a+1)%16) for i in range(7) for a in range(16)]),np.array(N));s.out.add(P,F_,np.tile(wv,(len(P),1)),T_tint(s,P,wb),0)
        extra('webbing',web)
    if k=='child':
        col=G('color',0x5a4a3e);yb=s.wy(.40);top=n0+.006;hw=lambda y:0 if y<yb else .010+.034*((y-yb)/(top-yb))**.8;ea=.017*(1-arm)+.0125*arm;g=s.torso(ea,skirt=G('length',.09),flare=lambda u:.006+.026*u,hw=hw,wave=.05);cx=g['C'];y=g['P'][:,1];edge=(np.abs(g['P'][:,0])<hw(top)+.02)&(y>yb)&(g['P'][:,2]>s.hipc[2]);X=s.sim([dict(P=g['P'],F=g['F'],pin=(g_.__setitem__(0,g['P']) or hang)(cx,[edge*.8]),shrink=-.06,legs=.004,grow=.008,mass=.5,bend=2.5)],30)[0];sr=s.put(g,X,col,G('tris',4600));shoulder_seams(s,sr,col)
        sc_=0xbdb29c;sh_=s.shirt(sc_,.009,.38,.10,sr,uvs=0);ys_=np.linspace(n0-.010,yb+.004,9);T_strip(s,sh_,[sh_.front(-.007,y)[0] for y in ys_],[np.array([1.,0,0])]*9,[.014]*9,pt.lin(sc_)*.93,.0030,3)
        [T_button(s,sh_,sh_.front(0,y)[0]+[0,0,.003],.0042,0x6a5a48,.5,seg=7) for y in np.linspace(ys_[1],ys_[-2],3)]
        T_collar_tube(s,[(-.012,.006),(.004,.006),(.016,.0085),(.014,.011),(.000,.014)],sc_,.3,36,-.012,vis='fall')
        s.lapels(sr,yb,hw,n0-.012,col,G('lapel',.050),G('collar',.046),.014,.72,.2);hem=X[:,1].min()+.008;ys=np.linspace(yb+.002,hem,20);T_strip(s,sr,[sr.front(.003,y)[0] for y in ys],[np.array([-1.,0,0])]*20,[.040]*20,col,.0045,4)
        for y in(yb-.02,yb-.075,yb-.13):
            for x in(-.028,.036):q=sr.front(x,y);T_button(s,sr,None,.0085,0x2a211b,.6,(q[0]+q[1]*(.0065 if x<0 else 0),q[1],q[2]))
        y=s.wy(.19);T_band(s,sr,np.array([0,y,s.hipc[2]]),[0,1,0],-.014,.014,col,.0075,40,4,.35,0);flaps(sr,.070,s.wy(.10),.060,.032,col,-.04);cuffs(sr,col,.030,0x2a211b,.004)
        # shorts, stockings
        s.trousers(G('shorts',0x6e6558),-.29,1100,.016,.10,-.03,flat=0.);c_=C[TF].mean(1);sel=(c_[:,1]<-.18)&(c_[:,1]>-.72);P,W,f,_=s.shell(sel,np.full(len(V0),.0035),0,1);s.out.tag='stockings';s.out.add(P,f,W,T_tint(s,P,G('stockings',0x2a2726)),0,uv=np.zeros((len(P),2)));s.out.tag=''
        if G('slippers',0):
            boots_soft(s,G('boots',0x8a6a48),-.725,None,None);b=J['ball_r'];t=s.o['T']['ball_r'];d=(t-b)*[1,0,1];d/=np.linalg.norm(d);w=np.zeros(s.nb);w[BI['ball_r']]=1;c1=t+d*.003+np.array([.004,.003,0]);P=[];N=[];sr_=1.22
            for i in range(9):
                th=i/8*np.pi*.62
                for j in range(15):a=2*np.pi*j/14;e=np.cross(d,[0,1.,0]);q=d*np.cos(th)*1.35+(e*np.cos(a)+np.array([0,1.,0])*np.sin(a))*np.sin(th);P.append(c1+q*.0125*sr_);N.append(q)
            e=np.cross(d,[0,1.,0]);dk=[c1+d*.0035+(e*np.cos(a)*1.12+np.array([0,1.,0])*np.sin(a))*.0145*sr_*rr*(1+.10*np.sin(a*3+1)) for a in np.linspace(0,2*np.pi,13) for rr in(0,1.)]
            T_piece(s,dk,np.tile(w,(26,1)),0x120c09,13,2,0,[d]*26,uvs=0) # the dark hole
            def toe_():
                T_piece(s,P,np.tile(w,(135,1)),pt.lin(s.cfg['skin']['base'])*[1.0,.86,.82],9,15,.3,N,uvs=0)
                nq=[c1+(d*np.cos(.86+b_*.22)*1.385+(e*np.sin(a_*.42)*1.0+np.array([0,1.,0])*np.cos(a_*.42))*np.sin(.86+b_*.22)*1.045)*.0125*sr_ for a_ in(-1,-.5,0,.5,1) for b_ in(-1,0,1)];T_piece(s,nq,np.tile(w,(15,1)),pt.lin(0xdcae9c),5,3,.42,[d*.6+np.array([0,.8,0])]*15,uvs=0)
            extra('toe',toe_)
            for q in range(14):a=2*np.pi*q/14;e=np.cross(d,[0,1.,0]);v=e*np.cos(a)+np.array([0,1.,0])*np.sin(a);T_tuft(s,c1-d*.003+v*.0150*sr_,v*(.5+.4*(q%3))+d*.8,.007+.004*(q%2),.0030,pt.lin(G('boots',0x8a6a48))*.7,w,0,2)
        else:s.boots(G('boots',0x4a3222),-.60,.0065,tris=1300,gloss=.45)
    return X_

def torso_only(sr,s):
    """same surface, weights without the arms: what is strapped to the chest does not follow the shoulders"""
    W=sr.W.copy()
    for b,i in BI.items():
        if b.split('_')[0] in('clavicle','upperarm','lowerarm','hand'):W[:,BI['spine_03']]+=W[:,i];W[:,i]=0
    return Srf(sr.P,sr.T,W,sr.N)
def noarm(sr):
    a=sr.W[:,[i for b,i in BI.items() if b.split('_')[0] in('upperarm','lowerarm','hand')]].sum(1);return Srf(sr.P,sr.T[(a[sr.T]<.5).all(1)],sr.W,sr.N)
def lifebelt(s,sr,col=0xe4dcc6,lift0=.010):
    """Titanic cork lifebelt: canvas waistcoat with cork blocks, 3 rows x 2 columns front and back, shoulder straps, side tapes. Every block is rigid and rides on the chest"""
    sr=noarm(torso_only(sr,s)) if 0 else torso_only(noarm(sr),s);top,bot=s.wy(.500),s.wy(.185);gap=.007;h=(top-bot-2*gap)/3
    for side in(1,-1):
        look=(lambda x,y:sr.ray((x,y,.8),(0,0,-1)) or sr.near((x,y,.15))) if side>0 else (lambda x,y:sr.ray((x,y,-.8),(0,0,1.)) or sr.near((x,y,-.15)))
        m=9;n=7
        for sg in(-1,1):
            for r in range(3):
                yc=top-h/2-r*(h+gap);wd=.058+.003*r;xc=sg*(.068+.001*r);A=np.linspace(-1,1,m);B=np.linspace(-1,1,n);Q=np.array([[look(xc+a*wd,yc+b*h/2)[0] for b in B] for a in A]);cq=look(xc,yc);nn=np.array([(look(xc+a*.03,yc+b*.03) or cq)[1] for a in(-1,0,1) for b in(-1,0,1)]).mean(0);nn/=np.linalg.norm(nn)
                d=(Q-cq[0])@nn;G=np.c_[np.repeat(A,n),np.tile(B,m),np.ones(m*n),np.repeat(A,n)**2];co=np.linalg.lstsq(G,d.ravel(),rcond=None)[0];fit=(G@co).reshape(m,n);lift=max(0,(d-fit).max())*.7;base=Q-nn*(d-fit)[...,None]+nn*lift;P=[];K=[];N=[]
                c0=pt.lin(col)*(1+.05*np.sin(r*3+sg+side))
                for i,a in enumerate(A):
                    for j,b in enumerate(B):
                        e=(1-abs(a)**5)*(1-abs(b)**5);pf=.031*e**.45;P.append(base[i,j]+nn*(pf-.002));K.append(c0*(.50+.50*e**.35)*(1-.10*pt.noise(np.array([[base[i,j]]]),45,3)[0,0]))
                P=np.array(P);T_piece(s,P,np.tile(cq[2],(len(P),1)),np.array(K),m,n,0,np.tile(nn,(len(P),1)),uvs=.7)
        # canvas ground between the blocks
        m2,n2=13,9;P=[];W=[];N=[]
        for a in np.linspace(-1,1,m2):
            for b in np.linspace(0,1,n2):q=look(a*.128,top+.004-(top-bot+.008)*b);P.append(q[0]+q[1]*.006);W.append(q[2]);N.append(q[1])
        T_piece(s,P,W,pt.lin(col)*.62,m2,n2,0,N)
    for sg in(-1,1):# straps over the shoulders
        ps=[];n0=s.J['neck_01'][1]
        for u in np.linspace(0,1,5):ps.append(sr.front(sg*.072,top-.01+(n0-.045-top+.01)*u))
        for z in np.linspace(.055,-.060,7):ps.append(sr.ray((sg*.080,n0+.35,s.J['neck_01'][2]+z),(0,-1,0)) or ps[-1])
        for u in np.linspace(1,0,5):ps.append(sr.ray((sg*.072,top-.01+(n0-.055-top+.01)*u,-.8),(0,0,1.)) or ps[-1])
        X=np.array([q[0]+q[1]*lift0 for q in ps])
        for _ in range(4):X[1:-1]=(X[:-2]+2*X[1:-1]+X[2:])/4
        P=[];W=[];N=[]
        for q,x in zip(ps,X):
            for a in(-1,-.85,0,.85,1):P.append(x+np.array([a*.026,0,0])+q[1]*(.004*(1-a*a)-.006*(abs(a)>.95)));W.append(q[2]);N.append(q[1])
        T_piece(s,P,W,pt.lin(col)*.95,len(ps),5,0,N)
    f_=TF[np.abs(C[TF][:,:,0]).max(1)<.158];ts=Srf(s.S+s.SN*.024,f_,s.SW,s.SN)
    for y in(top-h*1.15,bot+h*.55):T_band(s,ts,np.array([0,y,s.hipc[2]]),[0,1,0],-.010,.010,pt.lin(col)*.90,.0065,40,4,.4,0)
