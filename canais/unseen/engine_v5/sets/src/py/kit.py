# Modelling kit (numpy + mathutils BVH AO). Units m, Y up, +z forward. Material string: kind|hexTint|rough|metal|normal|snow|metresPerTile
import bpy,numpy as np,sys,math
sys.path.insert(0,'py');from glb import GLB
R=np.random.RandomState(7)
def rot(ax,a):
    c,s=math.cos(a),math.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],float)
def eu(rx=0,ry=0,rz=0):return rot('y',ry)@rot('x',rx)@rot('z',rz)
def tile(m):
    p=m.split('|');return float(p[6]) if len(p)>6 and p[6] else 1.
class Part:
    def __init__(s,P,F,UV,mat,col=None,smooth=True):s.P=np.asarray(P,float);s.F=np.asarray(F,int).reshape(-1,3);s.UV=np.asarray(UV,float);s.mat=mat;s.col=np.ones((len(s.P),3)) if col is None else np.asarray(col,float)*np.ones((len(s.P),3));s.smooth=smooth;s.N=None
    def tag(s,**k):s.__dict__.update(k);return s
    def m(s,M=None,t=(0,0,0),k=1):
        P=s.P*np.asarray(k);s.P=(P@M.T if M is not None else P)+np.asarray(t,float);return s
    def c(s,col):s.col=s.col*np.asarray(col);return s
    def copy(s):q=Part(s.P.copy(),s.F.copy(),s.UV.copy(),s.mat,s.col.copy(),s.smooth);return q
    def warp(s,f):s.P=f(s.P);return s
    def normals(s):
        P,F=s.P,s.F;n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        if s.smooth is False:
            s.P=P[F.ravel()];s.UV=s.UV[F.ravel()];s.col=s.col[F.ravel()];n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12);s.N=np.repeat(n,3,0);s.F=np.arange(len(F)*3).reshape(-1,3);return
        key=np.round(P,5);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();A=np.zeros((inv.max()+1,3))
        for k in range(3):np.add.at(A,inv[F[:,k]],n)
        s.N=(A/np.maximum(np.linalg.norm(A,axis=1,keepdims=True),1e-12))[inv]
def box(sx,sy,sz,mat,t=(0,0,0),M=None,bev=None,grain=None,wob=0,sub=1,col=1):
    """chamfered box, uv along the grain (longest axis)"""
    S=np.array([sx,sy,sz])/2;b=bev if bev is not None else min(.006,min(sx,sy,sz)*.18);g=grain if grain is not None else int(np.argmax(S));P=[];F=[];U=[];o=R.rand(2)*7;tl=tile(mat)
    k=max(1,sub)
    def quad(c,n0,n1):
        i=len(P);P.extend(c);V=np.array(c)
        a=[x for x in range(3)];ax=[0,1,2];nrm=np.cross(V[1]-V[0],V[-1]-V[0]);d=int(np.argmax(np.abs(nrm)));r=[x for x in ax if x!=d];vax=g if g in r else r[1];uax=[x for x in r if x!=vax][0]
        U.extend([[v[uax]/tl+o[0]+d*.37,v[vax]/tl+o[1]] for v in V])
        for j in range(1,len(c)-1):F.append([i,i+j,i+j+1])
    for d in range(3):
        u,v=(d+1)%3,(d+2)%3
        for s in(-1,1):
            nu=k if u==g else 1;nv=k if v==g else 1
            eu_=np.linspace(-(S[u]-b),S[u]-b,nu+1);ev=np.linspace(-(S[v]-b),S[v]-b,nv+1)
            for i in range(nu):
                for j in range(nv):
                    c=[]
                    for(a,e)in((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
                        p=np.zeros(3);p[d]=s*S[d];p[u]=eu_[a];p[v]=ev[e];c.append(p)
                    quad(c if s>0 else c[::-1],0,0)
    for d in range(3): # edge bevels along axis d
        u,v=(d+1)%3,(d+2)%3;nd=k if d==g else 1;ed=np.linspace(-(S[d]-b),S[d]-b,nd+1)
        for su in(-1,1):
            for sv in(-1,1):
                for i in range(nd):
                    def q(e,w):
                        p=np.zeros(3);p[d]=e;p[u]=su*(S[u]-(0 if w==0 else b));p[v]=sv*(S[v]-(b if w==0 else 0));return p
                    c=[q(ed[i],0),q(ed[i+1],0),q(ed[i+1],1),q(ed[i],1)];quad(c if su*sv<0 else c[::-1],0,0)
    for sx_ in(-1,1):
        for sy_ in(-1,1):
            for sz_ in(-1,1):
                s=np.array([sx_,sy_,sz_]);c=[s*(S-b*(1-np.eye(3)[i])) for i in range(3)];quad(c if sx_*sy_*sz_>0 else c[::-1],0,0)
    q=Part(P,F,U,mat,col)
    if wob:
        ph=R.rand(6)*6;w=lambda P:P+np.stack([wob*np.sin(P[:,g]*(2.1/S[g])+ph[a])*(a!=g) for a in range(3)],1);q.warp(w)
    return q.m(M,t)
def frames(P):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9);u=np.array([0,1,0.]) if abs(T[0][1])<.9 else np.array([1.,0,0]);N=[]
    n=np.cross(T[0],u);n/=np.linalg.norm(n)
    for t in T:n=n-t*(n@t);n/=np.linalg.norm(n);N.append(n)
    N=np.array(N);return T,N,np.cross(T,N)
def rod(P,r,mat,n=8,closed=False,caps=True,noise=0,col=1,flat=1.,seed=None):
    P=np.asarray(P,float);k=len(P);r=np.ones(k)*r if np.isscalar(r) else np.interp(np.linspace(0,1,k),np.linspace(0,1,len(r)),r);tl=tile(mat);T,N,B=frames(P);a=np.linspace(0,2*np.pi,n+1);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];rn=R if seed is None else np.random.RandomState(seed)
    jit=1+noise*(rn.rand(k,n)-.5)*2 if noise else np.ones((k,n));jit=np.c_[jit,jit[:,:1]];o=rn.rand(2)*5
    V=P[:,None]+(np.cos(a)[None,:,None]*N[:,None]+np.sin(a)[None,:,None]*B[:,None]*flat)*(r[:,None]*jit)[...,None];circ=max(1,round(2*np.pi*r.max()/tl*2)/2) if r.max()>.03 else 2*np.pi*r.max()/tl
    UV=np.stack([np.broadcast_to(a/(2*np.pi)*circ+o[0],(k,n+1)),np.broadcast_to(L[:,None]/tl+o[1],(k,n+1))],2);i=np.arange(k*(n+1)).reshape(k,n+1);A,B_,C,D=i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[1:,1:];F=np.stack([A,B_,C,B_,D,C],-1).reshape(-1,3);V=V.reshape(-1,3);UV=UV.reshape(-1,2)
    if caps and not closed:
        for e,fl in((0,1),(k-1,0)):
            c=len(V);ring=P[e]+(np.cos(a)[:,None]*N[e]+np.sin(a)[:,None]*np.cross(T[e],N[e])*flat)*(r[e]*jit[e])[:,None];V=np.r_[V,ring,[P[e]]];UV=np.r_[UV,np.c_[np.cos(a),np.sin(a)]*r[e]/tl+o,[o]];q=np.arange(n);F=np.r_[F,np.c_[c+q+1,c+q,np.full(n,c+n+1)] if fl else np.c_[c+q,c+q+1,np.full(n,c+n+1)]]
    p=Part(V,F,UV,mat,col);p.capsmooth=1;return p
def seg(a,b,r,mat,n=8,k=6,bend=0,noise=0,**kw):
    a,b=np.array(a,float),np.array(b,float);u=np.linspace(0,1,k)[:,None];d=R.rand(3)-.5;P=a+(b-a)*u+np.sin(u*np.pi)*d*2*bend;return rod(P,r,mat,n,noise=noise,**kw)
def lathe(pr,mat,n=24,axis='y',col=1,flute=None,arc=1.):
    pr=np.asarray(pr,float);k=len(pr);a=np.linspace(0,2*np.pi*arc,n+1);tl=tile(mat);L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];rr=pr[:,0].max();V=np.stack([pr[:,0][:,None]*np.sin(a),np.broadcast_to(pr[:,1][:,None],(k,n+1)),pr[:,0][:,None]*np.cos(a)],2)
    UV=np.stack([np.broadcast_to(a/(2*np.pi)*max(1,round(2*np.pi*rr/tl)),(k,n+1)),np.broadcast_to(L[:,None]/tl,(k,n+1))],2);i=np.arange(k*(n+1)).reshape(k,n+1);A,B,C,D=i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[1:,1:];F=np.stack([A,B,C,B,D,C],-1).reshape(-1,3);p=Part(V.reshape(-1,3),F,UV.reshape(-1,2),mat,col)
    if axis=='z':p.m(rot('x',np.pi/2))
    if axis=='x':p.m(rot('z',-np.pi/2))
    return p
def sheet(f,nu,nv,mat,two=0,col=1,uv=None):
    """f(u,v)->(...,3), u,v in 0..1; two = thickness for a double sided slab"""
    v,u=np.meshgrid(np.linspace(0,1,nv),np.linspace(0,1,nu),indexing='ij');P=np.asarray(f(u,v));du=np.linalg.norm(np.diff(P,axis=1),axis=2).mean(0);dv=np.linalg.norm(np.diff(P,axis=0),axis=2).mean(1);tl=tile(mat);o=R.rand(2)*3;UV=np.stack(np.broadcast_arrays(np.r_[0,np.cumsum(du)][None,:]/tl+o[0],np.r_[0,np.cumsum(dv)][:,None]/tl+o[1]),2) if uv is None else np.stack(uv(u,v),2)
    i=np.arange(nu*nv).reshape(nv,nu);A,B,C,D=i[:-1,:-1],i[:-1,1:],i[1:,:-1],i[1:,1:];F=np.stack([A,B,C,B,D,C],-1).reshape(-1,3);p=Part(P.reshape(-1,3),F,UV.reshape(-1,2),mat,col)
    if two:
        p.normals();Q=p.P-p.N*two;n=len(p.P);e=np.r_[i[0,:],i[1:,-1],i[-1,-2::-1],i[-2:0:-1,0],i[0,0]];F2=p.F[:,::-1]+n;S=np.array([[a,b+n,b] for a,b in zip(e[:-1],e[1:])]+[[a,a+n,b+n] for a,b in zip(e[:-1],e[1:])]);p=Part(np.r_[p.P,Q],np.r_[p.F,F2,S],np.r_[p.UV,p.UV+.5],mat,np.r_[p.col,p.col]);p.closed=1
    return p
def ico(sub=2):
    t=(1+5**.5)/2;V=np.array([[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]],float);V/=np.linalg.norm(V[0]);F=np.array([[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]])
    for _ in range(sub):
        m={};V=list(V);G=[]
        def mid(a,b):
            k=(min(a,b),max(a,b))
            if k not in m:p=(V[a]+V[b])/2;V.append(p/np.linalg.norm(p));m[k]=len(V)-1
            return m[k]
        for a,b,c in F:x,y,z=mid(a,b),mid(b,c),mid(c,a);G+=[[a,x,z],[b,y,x],[c,z,y],[x,y,z]]
        F=np.array(G);V=np.array(V)
    return np.array(V),F
def n3(P,f,seed=0):
    P=np.asarray(P)*f;s=0
    r=np.random.RandomState(seed)
    for k in range(4):
        d=r.randn(3,3)*(1.55**k);ph=r.rand(3)*6.28;s=s+np.sin(P@d[0]+ph[0]+1.3*np.sin(P@d[1]+ph[1]))*np.cos(P@d[2]+ph[2])*.62**k
    return s/1.6
def lump(r,mat,sub=2,noise=.1,f=1.5,seed=0,t=(0,0,0),k=(1,1,1),M=None,col=1,flat0=None):
    V,F=ico(sub);d=1+noise*n3(V,f,seed);P=V*d[:,None]*r*np.array(k)
    if flat0 is not None:P[:,1]=np.maximum(P[:,1],flat0+.15*(P[:,1]-flat0))
    tl=tile(mat);UV=np.c_[np.arctan2(V[:,0],V[:,2])*r/tl,P[:,1]/tl*1.2];return Part(P,F,UV,mat,col).m(M,t)
def extr(O,th,mat,bev=.003,M=None,t=(0,0,0),col=1):
    """extrude closed 2D outline (x,y) by th in z with a soft chamfer; outline must be star-shaped around its centroid"""
    O=np.asarray(O,float);
    if np.sum(O[:,0]*np.roll(O[:,1],-1)-np.roll(O[:,0],-1)*O[:,1])<0:O=O[::-1]
    c=O.mean(0);n=len(O);tl=tile(mat);d=O-c;l=np.linalg.norm(d,axis=1,keepdims=True);I=O-d/np.maximum(l,1e-9)*bev;z=th/2;rings=[np.c_[I,np.full(n,z)],np.c_[O,np.full(n,z-bev)],np.c_[O,np.full(n,-z+bev)],np.c_[I,np.full(n,-z)]];P=np.concatenate(rings+[[[*c,z]],[[*c,-z]]]);F=[]
    for k in range(3):
        for i in range(n):j=(i+1)%n;a=k*n;F+=[[a+i,a+n+i,a+j],[a+j,a+n+i,a+n+j]]
    for i in range(n):j=(i+1)%n;F+=[[i,j,4*n],[3*n+j,3*n+i,4*n+1]]
    per=np.r_[0,np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))];UV=np.r_[I/tl,O/tl,O/tl+.1,I/tl,[c/tl],[c/tl]];return Part(P,F,UV,mat,col,smooth='auto').m(M,t)
def tri_earclip_ok():pass
def fur(Ps,Ns,L,mat,w=.006,grav=.35,comb=(0,0,0),col=(1,1,1),var=.25,seed=1,seg_=2):
    """blades: root points, normals"""
    r=np.random.RandomState(seed);n=len(Ps);N=Ns+r.randn(n,3)*.28+np.asarray(comb);N/=np.linalg.norm(N,axis=1,keepdims=True);ln=(L*(1+(r.rand(n)-.5)*.7))[:,None];side=np.cross(N,r.randn(n,3));side/=np.maximum(np.linalg.norm(side,axis=1,keepdims=True),1e-6);ww=(w*(.6+.8*r.rand(n)))[:,None];g=np.array([0,-1,0])*grav
    a=Ps-side*ww;b=Ps+side*ww;m1=Ps+N*ln*.55+g*ln*.12;c=m1-side*ww*.8;d=m1+side*ww*.8;e=Ps+N*ln+g*ln*.5;P=np.stack([a,b,c,d,e],1).reshape(-1,3);i=np.arange(n)[:,None]*5;F=np.concatenate([i+[0,1,2],i+[1,3,2],i+[2,3,4]]);v=1+(r.rand(n)-.5)*2*var;C=np.asarray(col)*v[:,None];C5=np.stack([C*.45,C*.45,C*.85,C*.85,C*1.12],1).reshape(-1,3);p=Part(P,F,np.tile([[0,0],[.01,0],[0,.02],[.01,.02],[.005,.04]],(n,1)),mat,C5);p.N=np.repeat(N*.6+Ns*.4,5,0);p.N/=np.linalg.norm(p.N,axis=1,keepdims=True);p.isfur=1;return p
def scatter(part,n,seed=0,mask=None):
    P,F=part.P,part.F;part.normals() if part.N is None else 0;P,F=part.P,part.F;a=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)
    if mask is not None:a=a*mask(P[F].mean(1),part.N[F].mean(1))
    r=np.random.RandomState(seed);f=r.choice(len(F),n,p=a/a.sum());u=r.rand(n,2);u=np.where(u.sum(1,keepdims=True)>1,1-u,u);w=np.c_[1-u.sum(1),u];Q=(P[F[f]]*w[...,None]).sum(1);N=(part.N[F[f]]*w[...,None]).sum(1);return Q,N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def split_smooth(p,ang=42):
    """crease-aware normals: duplicates vertices on hard edges"""
    P,F=p.P,p.F;fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ar=np.linalg.norm(fn,axis=1,keepdims=True);u=fn/np.maximum(ar,1e-14);_,inv=np.unique(np.round(P,5),axis=0,return_inverse=True);inv=inv.ravel()
    from collections import defaultdict
    d=defaultdict(list)
    for i,f in enumerate(F):
        for v in f:d[inv[v]].append(i)
    c=math.cos(math.radians(ang));N=np.zeros((len(F),3,3))
    for i,f in enumerate(F):
        for k,v in enumerate(f):
            L=np.array(d[inv[v]]);w=u[L]@u[i]>c;N[i,k]=fn[L[w]].sum(0)
    N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-14);p.UV=p.UV[F.ravel()];p.col=p.col[F.ravel()];p.P=P[F.ravel()];p.N=N.reshape(-1,3);p.F=np.arange(len(F)*3).reshape(-1,3)
    key=np.round(np.c_[p.P*1e4,p.N*50,p.UV*2e3,p.col*200]).astype(np.int64);_,ix,iv=np.unique(key,axis=0,return_index=True,return_inverse=True);p.P,p.N,p.UV,p.col=p.P[ix],p.N[ix],p.UV[ix],p.col[ix];p.F=iv.ravel()[p.F];return p
def ao(parts,dist=.5,rays=40,floor=None,extra=[],power=1.):
    from mathutils.bvhtree import BVHTree;from mathutils import Vector
    V=[];F=[];o=0
    for p in list(parts)+list(extra):
        if getattr(p,'isfur',0) or getattr(p,'noocc',0):continue
        V.append(p.P);F.append(p.F+o);o+=len(p.P)
    if not V:return
    V=np.concatenate(V);F=np.concatenate(F)
    if floor is not None:
        n=len(V);V=np.r_[V,[[-9,floor,-9],[9,floor,-9],[9,floor,9],[-9,floor,9]]];F=np.r_[F,[[n,n+2,n+1],[n,n+3,n+2]]]
    T=BVHTree.FromPolygons(V.tolist(),F.tolist());g=(1+5**.5)/2;i=np.arange(rays);z=1-(i+.5)/rays;th=2*np.pi*i/g;r=np.sqrt(1-z*z);D=np.c_[r*np.cos(th),r*np.sin(th),z]
    for p in parts:
        if getattr(p,'isfur',0):p.ao=np.ones(len(p.P));continue
        key,ix,iv=np.unique(np.round(np.c_[p.P*1e4,p.N*8]).astype(np.int64),axis=0,return_index=True,return_inverse=True);o=np.zeros(len(ix))
        for q,j in enumerate(ix):
            N=p.N[j];a=np.array([0,1,0.]) if abs(N[1])<.9 else np.array([1.,0,0]);t=np.cross(a,N);t/=np.linalg.norm(t)+1e-12;b=np.cross(N,t);W=D[:,:1]*t+D[:,1:2]*b+D[:,2:]*N;s=Vector(p.P[j]+N*.0015);h=0;w=0
            for d,cz in zip(W,D[:,2]):
                w+=cz;hit=T.ray_cast(s,Vector(d),dist)
                if hit[0] is not None:h+=cz*(1-(hit[3]/dist)**.8)
            o[q]=1-h/w
        p.ao=np.clip(o[iv.ravel()],0,1)**power
def orient(p):
    if getattr(p,'isfur',0) or getattr(p,'keep',0):return
    P,F=p.P,p.F;c=P.mean(0);a,b,d=P[F[:,0]]-c,P[F[:,1]]-c,P[F[:,2]]-c;n=np.cross(b-a,d-a);V=(a*np.cross(b,d)).sum()/6;Ar=np.linalg.norm(n,axis=1).sum()/2
    if abs(V)<.004*Ar**1.5 and not getattr(p,'closed',0):V=n.sum(0)@np.array([.05,1,.3])
    if V<0:p.F=F[:,::-1].copy()
def keep(*L):
    for p in L:p.keep=1
    return list(L) if len(L)>1 else L[0]
class Kit:
    def __init__(s):s.g=GLB();s.mats={};s.stats={}
    def mat(s,n):
        if n not in s.mats:s.mats[n]=s.g.material(n)
        return s.mats[n]
    def add(s,name,parts,aod=.35,rays=40,floor=None,power=1.,extra=[],crease=42):
        parts=[q for p in parts for q in(p if isinstance(p,(list,tuple)) else[p])]
        for p in parts:
            orient(p)
            if getattr(p,'isfur',0):continue
            if p.smooth is False:p.normals()
            elif p.N is None or 1:split_smooth(p,crease)
        ao(parts,aod,rays,floor,extra,power);by={}
        for p in parts:
            if getattr(p,'fixN',None) is not None:p.N=np.tile(np.asarray(p.fixN,float),(len(p.P),1)) if np.ndim(p.fixN)==1 else p.fixN;p.ao=np.maximum(p.ao,getattr(p,'minao',.85))
        for p in parts:by.setdefault(p.mat,[]).append(p)
        tri=0;i=0
        for m,L in by.items():
            o=0;F=[]
            for p in L:F.append(p.F+o);o+=len(p.P)
            P=np.concatenate([p.P for p in L]);col=np.c_[np.concatenate([p.col for p in L]),np.concatenate([p.ao for p in L])];UV=np.concatenate([p.UV for p in L]);UV[:,1]=1-UV[:,1];s.g.mesh(f'{name}#{i}',P,np.concatenate([p.N for p in L]),UV,np.concatenate(F),s.mat(m),color=col);i+=1;tri+=sum(map(len,F))
        s.stats[name]=tri
    def save(s,f):s.g.save(f);print(f,sum(s.stats.values()),s.stats)
# palettes
WOOD='wood|ffffff||0|1||.9';DRIFT='wood|d9cdbd||0|1.1||.8';PLANK='plank|b8a58e||0|1||1.1';DARK='wood|8a6a4c||0|1||.9';IRON='iron|6a6664|.62|.6|.7||.7';STEEL='plate|b8bcc0|.38|.85|.5||.6';TIN='plate|cfd2d2|.32|.9|.35||.5';BRASS='plate|d8a850|.32|.9|.3||.5';BLACK='plate|3a3a3c|.45|.5|.4||.4';CANV='weave|d8cbb0|.95|0|.6||.22';HIDE='leather|d8c3a0|.85|0|.8||.4';LEATH='leather|7a5236|.6|0|1||.4';PAPER='linen|f2ead6|.95|0|.15||.15';ROPE='weave|b59c74|.95|0|1||.06';FURM='fleece|ffffff|.95|0|0||.3';STOCK='table|b88058|.42|0|.5||.45';CLOTH='weave|7d8a90|.95|0|.9||.12'
