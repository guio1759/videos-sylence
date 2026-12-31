# Sculpted hair: tapered ribbon clumps traced over the head surface ("clay" groom), beards, brows.
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from mh import *
import body as bd,paint as pt
class Surf:
    def __init__(s,o):
        f=[i for i in np.where(FG=='body')[0] if HWM[F[i]].min()>.2];s.f=F[[i for i in f if bd.EARS[F[i]].max()<.3]];t=np.concatenate([s.f[:,[0,1,2]],s.f[:,[0,2,3]]]);s.t=t;s.V=o['V'];s.N=normals(o['V'],F);s.o=o
        s.w=BVHTree.FromPolygons(s.V.tolist(),t.tolist());s.c=BVHTree.FromPolygons(C.tolist(),t.tolist())
        a=s.V[t];s.area=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)
    def bary(s,V,i,p):
        a,b,c=V[s.t[i]];v0=b-a;v1=c-a;v2=p-a;d00=v0@v0;d01=v0@v1;d11=v1@v1;d20=v2@v0;d21=v2@v1;d=d00*d11-d01*d01+1e-18;v=(d11*d20-d01*d21)/d;w=(d00*d21-d01*d20)/d;return np.clip(np.array([1-v-w,v,w]),0,1)
    def near(s,p):
        q,n,i,d=s.w.find_nearest(Vector(p));q=np.array(q);b=s.bary(s.V,i,q);T=s.t[i];N=b@s.N[T];return q,N/np.linalg.norm(N),b@C[T],T[np.argmax(b)]
    def fromC(s,p):
        q,n,i,d=s.c.find_nearest(Vector(p));b=s.bary(C,i,np.array(q));T=s.t[i];N=b@s.N[T];return b@s.V[T],N/np.linalg.norm(N),b@C[T],T[np.argmax(b)]
HWM=bd.HW;C=bd.C
class Groom:
    def __init__(s,o,seed=1):
        s.S=Surf(o);s.o=o;s.r=np.random.default_rng(seed);s.P=[];s.N=[];s.UV=[];s.T=[];s.K=[];s.R=[];s.A=[];s.n=0;s.k=o['cfg']['headScale']
    def roots(s,maskf,dist,cand=9000):
        dist=dist*(.55+.45*s.o['cfg']['hair'].get('fine',1));r=s.r;S=s.S;i=r.choice(len(S.t),cand,p=S.area/S.area.sum());b=r.dirichlet([1,1,1],cand);p=(S.V[S.t[i]]*b[...,None]).sum(1);c=(C[S.t[i]]*b[...,None]).sum(1);m=maskf(c);p,c=p[m>0],c[m>0]
        k=[]
        for a in range(len(p)):
            if not k or np.min(((p[k]-p[a])**2).sum(1))>(dist*s.k)**2:k.append(a)
        return p[k],c[k]
    def clump(s,p0,flow,length,width,height,col,seg=7,thick=.35,snap=lambda u:1,grav=(0,0,0),rows=4,tip=.12,wpow=1.6,curl=0,hprof=None,root=None):
        fi=s.o['cfg']['hair'].get('fine',1) if root is None else 1;width=width*fi;height=height*fi
        k=s.k;ds=length*k/seg;q,n,c,vi=s.S.near(p0);root=vi if root is None else root;pts=[];nn=[];d=None;p=q.copy();cc=c
        for i in range(seg+1):
            u=i/seg;h=(hprof(u) if hprof else np.interp(u,[0,.25,.75,1],[-.0015,1,.95,.55]))*height*k
            pts.append(p+n*h);nn.append(n)
            f=np.asarray(flow(cc,u),float)+np.asarray(grav)*u;f=f/np.linalg.norm(f);sn=snap(u)
            if sn>.5:
                f=f-n*(f@n);f/=np.linalg.norm(f)+1e-9;p=p+f*ds;p,n2,cc,_=s.S.near(p);n=n2
            else:
                p=p+f*ds;n=n-f*(n@f);n/=np.linalg.norm(n);q,n2,cc,_=s.S.near(p)
                if (p-q)@n2<.001*k:p=q+n2*.001*k
        pts=np.array(pts);nn=np.array(nn);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;b=np.cross(t,nn);b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9;nn=np.cross(b,t)
        U=np.linspace(0,1,seg+1);w=width*k*np.minimum(1,.55+U*2.2)*(tip+(1-tip)*(1-U**wpow))
        a=np.linspace(-1,1,rows);th=s.r.uniform(-.25,.25)
        X=[];NN=[];u0=s.r.uniform(0,1)
        for j in a:
            hh=np.sqrt(max(0,1-j*j*.98));X.append(pts+b*(w*j)[:,None]+nn*(w*thick*2*hh+w*th*j*.6)[:,None]);NN.append(nn*(hh+.25)+b*j*.95)
        X=np.array(X);NN=np.array(NN);NN/=np.linalg.norm(NN,axis=2,keepdims=True);m=seg+1
        s.P.append(X.reshape(-1,3));s.N.append(NN.reshape(-1,3));s.UV.append(np.stack(np.meshgrid(U*length*9+u0,u0+np.linspace(0,1,rows)*.22),-1)[...,::-1].reshape(-1,2))
        sh=np.interp(U,[0,.3,1],[.55,.95,1.12]);s.K.append(np.repeat((np.asarray(col)*(1+(.4 if s.o['cfg']['hair'].get('style')=='swept' else 1)*s.r.uniform(-.14,.14)))[None],rows*m,0)*np.tile(sh,rows)[:,None])
        q=[(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(rows-1) for i in range(seg)];q=np.array(q)+s.n
        s.T.append(np.concatenate([q[:,[0,2,1]],q[:,[0,3,2]]]));s.R.append(np.full(rows*m,root));s.n+=rows*m
    def wisp(s,p0,flow,length,width,lift,col,seg=3,snap=lambda u:1,grav=(0,0,0),colm=None,root=None):
        """alpha-tested strand card lying on (or leaving) the surface"""
        k=s.k;ds=length*k/seg;q,n,c,vi=s.S.near(p0);root=vi if root is None else root;p=q.copy();cc=c;pts=[];nn=[]
        for i in range(seg+1):
            u=i/seg;pts.append(p+n*lift*k*np.interp(u,[0,.3,1],[.25,1,1.15]));nn.append(n);f=np.asarray(flow(cc,u),float)+np.asarray(grav)*u;f/=np.linalg.norm(f)
            if snap(u)>.5:f=f-n*(f@n);f/=np.linalg.norm(f)+1e-9;p=p+f*ds;p,n,cc,_=s.S.near(p)
            else:
                p=p+f*ds;g,n2,cc,_=s.S.near(p);n=n*.7+n2*.3;n/=np.linalg.norm(n)
                if (p-g)@n2<.001*k:p=g+n2*.0015*k
        pts=np.array(pts);nn=np.array(nn);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);b=np.cross(t,nn);b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9;m=seg+1;cid=s.r.integers(0,3) if colm is None else colm
        P=np.concatenate([pts-b*width*k,pts+b*width*k]);s.P.append(P);s.N.append(np.r_[nn-b*.5,nn+b*.5]/1.118);v=np.linspace(0,1,m);s.UV.append(np.r_[np.c_[np.full(m,cid/4+.01),v],np.c_[np.full(m,(cid+1)/4-.01),v]]);s.K.append(np.repeat((np.asarray(col)*s.r.uniform(.85,1.15))[None],2*m,0));q_=np.array([(i,i+1,m+i+1,m+i) for i in range(seg)])+s.n;s.T.append(np.concatenate([q_[:,[0,1,2]],q_[:,[0,2,3]]]));s.R.append(np.full(2*m,root));s.A.append((s.n,2*m));s.n+=2*m
    def out(s):
        P=np.concatenate(s.P);N=np.concatenate(s.N);T=np.concatenate(s.T);a=P[T];g=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);fl=(g*N[T].mean(1)).sum(1)<0;T[fl]=T[fl][:,[0,2,1]]
        al=np.ones(len(P))
        for a,m in s.A:al[a:a+m]=.5
        s.alpha=al;return P,N,np.concatenate(s.UV),T,np.concatenate(s.K),np.concatenate(s.R),al
def groom(o):
    cfg=o['cfg'];h=cfg['hair'];G=Groom(o,h.get('seed',3));r=G.r;col=pt.lin(h['color']);k=G.k;st=h.get('style','sidepart');tipc=1
    vk=.45 if st=='swept' else .5 if st=='gibson' and cfg.get('fit') else 1.
    var=lambda c:np.clip(c*(1+vk*r.normal(0,.07)+np.array([.02,0,-.02])*r.normal()),0,1)
    grey=h.get('grey',0);gc=lambda:col+(pt.lin(0xa9a49a)-col)*(r.uniform(.2,.75) if r.random()<grey*1.5 else r.uniform(0,.15) if grey else 0)
    if st in('sidepart','short'):
        px=h.get('part',.024);bk=h.get('back',0);ms=h.get('messy',0)
        def fl(c,u):
            top=pt.ss(.795,.822,c[1]);sd=1 if c[0]>px else -1;side=np.array([0.05*np.sign(c[0]),-1,-.75 if c[2]<.09 else -.45]);tp=np.array([sd*(1.0-.75*bk),-.15,-.75-.6*(c[2]<.06)-.4*bk])+(np.array([np.sin(c[0]*190+c[2]*90),np.sin(c[2]*210)*.6,np.cos(c[0]*150)])*ms if ms else 0);return side*(1-top)+tp*top
        p,c=G.roots(lambda c:bd.scalp(c,cfg)+.0015,h.get('dist',.0122)*(1.3 if cfg.get('lod') else 1))
        for a in np.argsort(c[:,1]):
            t=pt.ss(.79,.825,c[a,1]);fr=pt.ss(.09,.125,c[a,2])*t;hat=.6 if h.get('underHat') else 1
            G.clump(p[a],fl,(.040+.022*t+.008*fr)*r.uniform(.8,1.25),(.0066+.0054*t)*(1.25 if cfg.get('lod') else 1)*r.uniform(.75,1.25),(.0028+.0075*t*hat+.007*fr*hat)*h.get('vol',1)*r.uniform(.8,1.25),var(gc()),seg=6,rows=3 if t<.5 else 4,tip=.05,wpow=1.35,thick=.22+.10*t)
    if st=='swept':# combed straight back; wet=1: heavy flat strands, a few fall on the forehead
        px=h.get('part',.018);wet=h.get('wet',0);ln=h.get('len',1.);Lo=cfg.get('lod');side_=h.get('side',.35)
        def fl(c,u):
            top=pt.ss(.785,.815,c[1]);sd=1 if c[0]>px else -1;fr=pt.ss(.085,.118,c[2]);nape=pt.ss(.752,.722,c[1])
            tp=np.array([sd*side_*(1+.6*fr),.15*fr-.1,-1.25]);sideb=np.array([.06*np.sign(c[0]),-.38-.9*nape-.35*pt.ss(.03,-.02,c[2]),-1.])
            v=tp*top+sideb*(1-top);w_=.10+.10*wet;return v+np.array([np.sin(c[1]*170+c[2]*60),np.sin(c[2]*150+c[0]*90)*.7,0])*w_
        p,c=G.roots(lambda c:bd.scalp(c,cfg)+.0012,h.get('dist',.0088)*(1.35 if Lo else 1),14000)
        for a in np.argsort(c[:,1]):
            t=pt.ss(.785,.82,c[a,1]);fr=pt.ss(.085,.118,c[a,2])*t;hat=.55 if h.get('underHat') else 1;edge=pt.ss(.012,.0,bd.scalp(c[a],cfg))
            sbn=pt.ss(.772,.758,c[a,1])*pt.ss(.030,.045,c[a,2])# side-whiskers: short, no spike along the jaw
            G.clump(p[a],fl,(.034+.026*t+.006*fr)*ln*r.uniform(.8,1.25)*(1-.72*sbn),(.0052+.0034*t)*(1.35 if Lo else 1)*r.uniform(.7,1.3)*(1-.35*edge),(.0020*(1+(h.get('sv',1)-1)*(1-t)*(1-.6*edge)*pt.ss(.735,.765,c[a,1]))+.0042*t*hat+.0058*fr*hat)*h.get('vol',1)*(1-.45*wet)*r.uniform(.75,1.25),var(gc()),seg=7 if not Lo else 5,rows=3,tip=.06,wpow=1.6,thick=.20+.08*t,hprof=lambda u,fr=fr:np.interp(u,[0,.18,.65,1],[-.25,.75+.25*fr,1,.45]))
        for a in range(h.get('drop',0)):# wet locks over the forehead
            x=[-.018,.010,-.030,.024,-.004,.034,-.040][a%7]+r.normal(0,.0015);q,_,_,_=G.S.fromC([x,.828,.122]);G.clump(q,lambda c,u,x=x:np.array([.35*np.sign(x)+.25*np.sin(u*5+x*200),-1.,.10]),(.030+.014*r.random()),.0030*r.uniform(.7,1.2),.0014,var(gc())*.9,seg=6,rows=3,tip=.02,wpow=1.2,thick=.22,hprof=lambda u:np.interp(u,[0,.2,1],[0,1,.7]))
    if st=='balding':
        def fl(c,u):return np.array([.15*np.sign(c[0]),-.8,-.9])
        p,c=G.roots(lambda c:np.minimum(bd.scalp(c,cfg)-.0005,(.806-.018*(c[:,2]>.075))-c[:,1]),.0095)
        for a in np.argsort(c[:,1]):G.clump(p[a],fl,.044*r.uniform(.8,1.3),.0056*r.uniform(.7,1.3),.0062*r.uniform(.5,1.4),var(gc()),seg=6,rows=3,tip=.04,wpow=1.3,thick=.26)
        def f2(c,u):return np.array([-1.,0,-.45])
        for a in range(9):# wisps combed over
            q,_,_,_=G.S.fromC([.040-.004*r.random(),.812+.012*r.random(),.085-.011*a]);G.clump(q,f2,.062,.0035*r.uniform(.8,1.3),.0022,var(gc()),seg=9,rows=3)
    if st=='fringe':
        crown=np.array([0,.858,.015]);ye=h.get('fringeY',.786)
        def fl(c,u):d=c-crown;return np.array([d[0]*1.1,-.35-6*max(0,.84-c[1]),d[2]+.02])
        p,c=G.roots(lambda c:bd.scalp(c,cfg)+.001,.0098,12000)
        for a in np.argsort(c[:,1]):
            fr=pt.ss(.07,.10,c[a,2]);end=ye*fr+.722*(1-fr);L=np.clip((c[a,1]-end)*1.15+.008,.014,.055)
            G.clump(p[a],fl,L*r.uniform(.9,1.1),.0062*r.uniform(.8,1.25),.0052*r.uniform(.8,1.2),var(gc()),seg=5,rows=3,tip=.12,wpow=1.8,thick=.22,snap=lambda u,fr=fr:0 if fr>.5 and u>.55 else 1,grav=(0,-.6,0))
    if st=='centrepart':
        gx,gy,gz=h.get('gather',(.064,.700,.022))
        def fl(c,u):
            s_=np.sign(c[0]) if abs(c[0])>.0008 else (1 if r.random()<.5 else -1);g=np.array([s_*gx,gy,gz])-c;d=np.linalg.norm(g);top=pt.ss(.80,.835,c[1]);return g/d*(1-.55*top)+np.array([s_*1.0,-.10,-.55*pt.ss(.02,.10,c[2])])*top*.9
        p,c=G.roots(lambda c:bd.scalp(c,cfg)+.0008,h.get('dist',.0092)*(1.35 if cfg.get('lod') else 1),14000)
        for a in np.argsort(c[:,1]):
            s_=np.sign(c[a,0]);g=np.linalg.norm(np.array([s_*gx,gy,gz])-c[a]);L=min(.105,g*.98)*(.55 if c[a,1]<.778 and c[a,2]>.040 else 1.);hl=pt.ss(.012,.0,bd.scalp(c[a],cfg));ed=pt.ss(.03,.0,g)
            G.clump(p[a],fl,max(.02,L)*r.uniform(.85,1.05),(.0046+.0022*(1-hl))*r.uniform(.75,1.3),(.0022+.0042*(1-hl))*h.get('vol',1)*r.uniform(.8,1.25),var(gc()),seg=6,rows=3,tip=.22,wpow=2.2,thick=.20,hprof=lambda u:np.interp(u,[0,.2,.7,1],[-.2,.55,1,.35]))
        # parting: a fine row lying along each side of the middle
        for i in range(h.get('partn',26)):
            z=.118-.150*i/26;q,_,cc,_=G.S.fromC([.0016*(1 if i%2 else -1),.90,z]);
            if bd.scalp(np.array(cc),cfg)<-.002:continue
            G.clump(q,fl,.10,.0062*r.uniform(.8,1.2),.0052*h.get('vol',1),var(gc()),seg=8,rows=3,tip=.25,wpow=2.,thick=.2,hprof=lambda u:np.interp(u,[0,.15,.7,1],[-.25,.45,1,.8]))
    if st=='gibson':
        bun=np.array([0,.853,.012]);bw,bn,_,_=G.S.fromC(bun)
        def fl(c,u):return bun-c+np.array([0,.012*(1-u),0])
        H=h.get('vol',1)
        for layer,(lo,d) in enumerate([(-.001,.0066),(.012,.0125),(.026,.016)]):
            p,c=G.roots(lambda c:np.minimum(bd.scalp(c,cfg)-lo,lo+(.010 if layer==0 else .014)-bd.scalp(c,cfg)+.004*np.sin(c[:,0]*330+layer*2)),d)
            for a in range(len(p)):
                L=np.linalg.norm((c[a]-bun))*1.12;lum=r.uniform(.92,1.10) if cfg.get('fit') else r.uniform(.8,1.25);fr=pt.ss(.03,.11,c[a,2]);nape=pt.ss(.74,.70,c[a,1])
                G.clump(p[a],fl,L,(.0062 if layer==0 else .0085)*r.uniform(.7,1.3),(.019+.015*fr-.010*nape)*H*r.uniform(.86,1.12),np.clip(var(gc())*lum,0,1),seg=10,rows=4,tip=.45,wpow=2.2,hprof=lambda u:np.sin(np.pi*min(1,u*.80+.02))**(1.5 if layer==0 else .9) if u>0 else -.05)
        # coiled bun
        up=bn;e1=np.cross(up,[1,0,0]);e1/=np.linalg.norm(e1);e2=np.cross(up,e1);cen=bw+up*.018*k;R0=.024*k*h.get('bun',1)
        for a in range(26):
            ph=r.uniform(0,6.283);R=R0*(.35+.65*np.sqrt((a+.5)/26));hh=np.sqrt(max(0,1-(R/R0/1.08)**2))*.022*k;seg=9;ang=ph+np.linspace(0,1.9,seg+1)
            pts=np.array([cen+up*(hh+.002*np.sin(3*x))+e1*np.cos(x)*R+e2*np.sin(x)*R for x in ang]);s=G;nn=pts-(cen-up*.01*k);nn/=np.linalg.norm(nn,axis=1,keepdims=True);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True);b=np.cross(t,nn);U=np.linspace(0,1,seg+1);w=.0095*k*np.sin(np.pi*np.clip(U*.9+.06,0,1))**.5
            cc=var(gc());X=[];NN=[]
            for j in np.linspace(-1,1,4):
                q=np.sqrt(max(0,1-j*j*.98));X.append(pts+b*(w*j)[:,None]+nn*(w*.6*q)[:,None]);NN.append(nn*(q+.25)+b*j*.9)
            X=np.array(X);NN=np.array(NN);NN/=np.linalg.norm(NN,axis=2,keepdims=True);m=seg+1;s.P.append(X.reshape(-1,3));s.N.append(NN.reshape(-1,3));s.UV.append(np.stack(np.meshgrid(U*.6,np.linspace(0,1,4)*.22),-1)[...,::-1].reshape(-1,2)+r.random());s.K.append(np.repeat((cc*r.uniform(.85,1.1))[None],4*m,0))
            q=np.array([(j*m+i,j*m+i+1,(j+1)*m+i+1,(j+1)*m+i) for j in range(3) for i in range(seg)])+s.n;s.T.append(np.concatenate([q[:,[0,2,1]],q[:,[0,3,2]]]));s.R.append(np.full(4*m,881));s.n+=4*m
    b=cfg.get('beard')
    if b:
        bc=pt.lin(b.get('color',h['color']));bg=b.get('grey',0);gb=lambda:bc+(pt.lin(0xa8a094)-bc)*(r.uniform(.25,.8) if r.random()<bg*2 else r.uniform(0,.12))
        if b.get('full',1):
            Lb=b.get('length',.04)
            p,c=G.roots(lambda c:bd.beardmask(c)-.5,b.get('dist',.0089)*(1.25 if b.get('soft',1) else 1)*(1.35 if cfg.get('lod') else 1),16000)
            def fl(c,u):return np.array([-c[0]*(5+8*u),-1,.30+.25*pt.ss(.09,.13,c[2])-.5*u])
            short=Lb<=.026;soft=b.get('soft',1)
            if short:p=p[:0]
            for a in np.argsort(-c[:,1])[:len(p)]:
                ch=pt.ss(.05,.0,abs(c[a,0]))*pt.ss(.69,.665,c[a,1]);und=pt.ss(.11,.08,c[a,2]);sb=pt.ss(.10,.06,c[a,2])*pt.ss(.68,.71,c[a,1]);L=(.024+(Lb-.024)*max(ch,.35*pt.ss(.72,.69,c[a,1])))*(1-.35*und)*r.uniform(.8,1.3)
                G.clump(p[a],fl,L,(.0056+.0034*ch)*(1.3 if cfg.get('lod') else 1)*r.uniform(.75,1.3),(.0030+.0035*ch+.0015*pt.ss(.05,.03,abs(c[a,0])))*(1-.45*sb)*r.uniform(.7,1.3),var(gb()),seg=5,rows=3,tip=.05,wpow=1.2,thick=.26,snap=lambda u,ch=ch:u<(.75-.35*ch))
            if soft:# fine strands over (or instead of) the clumps
                p,c=G.roots(lambda c:bd.beardmask(c)-.35,b.get('fdist',.0056 if short else .0094)*(1.35 if cfg.get('lod') else 1),16000);Ls=Lb if short else .022
                for a in np.argsort(c[:,1]):
                    ch=pt.ss(.05,.0,abs(c[a,0]))*pt.ss(.69,.665,c[a,1]);e_=pt.ss(.35,.85,bd.beardmask(c[a]));L=Ls*(.55+.45*ch)*(.55+.45*e_)*r.uniform(.75,1.25)
                    G.wisp(p[a],fl,L,.0046*r.uniform(.8,1.2),(.0016 if short else .0030+.0020*ch),var(gb())*r.uniform(.97,1.10),seg=2,snap=lambda u:u<.6,colm=(3 if e_<.5 else None))
        if b.get('moustache',1):
            Lm=b.get('mLength',.022);mc=.55 if b.get('msoft',1) else 1.
            if b.get('msoft',1):
                nn_=26 if not cfg.get('lod') else 18
                for layer in(0,1):
                    for s in(-1,1):
                        for a in range(nn_):
                            f_=(a+r.random())/nn_;x=.0008+b.get('mX',.0225)*f_**.95;yy=(.7030-.0014*(x>.0055) if b.get('mX',.0225)>.02 else .7010)-(.0030*layer)-.30*max(x-.012,0)+r.normal(0,.0005);w,_,cc,vi=G.S.fromC([s*x,yy,.16])
                            def fl(c,u,s=s,f_=f_):return np.array([s*(.30+.95*f_+.3*u*b.get('mCurl',0)),-1.0+(.7*u if b.get('mCurl') else .15*u),.20-.5*f_])
                            G.wisp(w,fl,min(Lm,.021)*(.52+.42*f_)*r.uniform(.85,1.15),.0036,.0026+.0012*(1-layer)*(1-f_),var(gb())*r.uniform(.97,1.10),seg=3,root=vi,colm=int(r.integers(0,3)))
            for s in(-1,1):
                for a in range(b.get('mN',13)):
                    x=.0014+b.get('mX',.0225)*(a/max(1,b.get('mN',13)-1))**.9;q=[s*x,((.7000 if mc<1 else .7025) if b.get('mX',.0225)>.02 else .7006)-.30*max(x-.012,0)+r.normal(0,.0006),.16];w,_,cc,vi=G.S.fromC(q)
                    if mc<1 and (a%2 or Lm<.018):continue
                    def fl(c,u,s=s,a=a):return np.array([s*((.55+.9*a/12+.4*u*b.get('mCurl',0)) if b.get('mX',.0225)>.02 else .10+.30*a/12),-1.0+(.95*u if b.get('mCurl') else .2*u),.25-.6*(a/12)])
                    G.clump(w,fl,min(Lm,.021 if mc<1 else 9)*(.62+.5*(a/12))*r.uniform(.9,1.1)*(.85 if mc<1 else 1),.0046*b.get('mW',1),.0052*b.get('mW',1)*mc,var(gb()),seg=6,rows=4,snap=lambda u:u<.30,root=vi)
    # brows: painted in the skin texture; men get a few flat strands for relief
    bw=cfg.get('brow',1.);bcol=pt.lin(cfg.get('browColor',h['color']));nb_=int(cfg.get('browN',0))
    for s in(-1,1):
        for a in range(nb_):
            f=r.random();x=.0125+.036*f;y=float(bd.browline(np.array(f),cfg))+r.normal(0,.0011*(1-.5*f));w,_,cc,vi=G.S.fromC([s*x,y,.16-.03*f]);ang=np.radians(np.interp(f,[0,.12,.35,.7,1],[70,48,22,-4,-20]))
            G.wisp(w,lambda c,u,s=s,ang=ang,f=f:np.array([s*np.cos(ang),np.sin(ang),-.35*f]),.0105*r.uniform(.8,1.2),.0022*(.6+.4*bw),.0006+.0006*bw,bcol*1.1,seg=2,root=vi)
    # hairline: strand cards that break the hard edge, plus a few flyaways
    if st not in('bald',):
        nw=h.get('wisps',150 if not cfg.get('lod') else 60);cand,cc_=G.roots(lambda c:(np.abs(bd.scalp(c,cfg)-.0035)<.0045)*1.*(c[:,1]>.735)-.5,.0042,9000);ix=r.permutation(len(cand))[:nw]
        for a in ix:
            c0=cc_[a];sg=np.sign(c0[0]) or 1
            if st=='centrepart':fl_=lambda c,u,sg=sg:np.array([sg*1.0,-.62-.5*u-.9*pt.ss(.03,.06,abs(c[0])),-.10-.9*pt.ss(.035,.065,abs(c[0]))])
            elif st=='gibson':fl_=lambda c,u:np.array([c[0]*2,1.,-1.2])
            elif st=='fringe':fl_=lambda c,u:np.array([c[0]*2,-1.,.1])
            elif st=='swept':fl_=lambda c,u:np.array([.25*np.sign(c[0]),.75*pt.ss(.785,.80,c[1])-.35*pt.ss(.05,.065,abs(c[0])),-1.])
            else:
                px_=h.get('part',.024);fl_=lambda c,u,px_=px_:np.array([.9*(1 if c[0]>px_ else -1)*(1-.8*pt.ss(.05,.065,abs(c[0]))),.55*pt.ss(.79,.80,c[1])-.8*pt.ss(.05,.065,abs(c[0])),-1.])
            G.wisp(cand[a],fl_,r.uniform(.020,.038),.0044,.0012,var(col)*.92,seg=3,colm=(3 if a%3==0 else None))
        for a in range(h.get('fly',16)):
            q0,_,cq,_=G.S.fromC([r.normal(0,.045),.85,r.uniform(-.02,.09)]);d=r.normal(0,1,3);G.wisp(q0,lambda c,u,d=d:np.array([np.sign(c[0])*.8+d[0]*.3,.35-.9*u+d[1]*.25,-.6+d[2]*.4]),r.uniform(.022,.042),.0055,.002,var(col),seg=4,snap=lambda u:u<.30,colm=3)
    if h.get('loose',0):# loose strands at the temples
        for sg in(-1,1):
            for a in range(h['loose']):
                q0,_,_,_=G.S.fromC([sg*(.055+.003*a),.775-.010*a,.095-.012*a]);G.wisp(q0,lambda c,u,sg=sg,a=a:np.array([sg*(.30-.35*u),-1,.12-.1*a]),r.uniform(.045,.075),.0048,.0016,var(col),seg=5,snap=lambda u:u<.55,colm=3)
    return G.out()
def braids(o,ends,srf=None):
    """two plaits: returns mesh + bone chain {bone:(parent,pos)} + weights per vertex over those bones"""
    cfg=o['cfg'];h=cfg['hair'];S=Surf(o);k=cfg['headScale'];r=np.random.default_rng(9);col=pt.lin(h['color']);P=[];N=[];UV=[];T=[];K=[];B=[];n=0;bones={}
    gx,gy,gz=h.get('gather',(.064,.700,.022))
    for s_,sd in((1,'L'),(-1,'R')):
        a,nn,_,_=S.fromC([s_*gx,gy,gz]);a=a+nn*.004*k;e=ends[0]*[s_,1,1];m=ends[1]*[s_,1,1];M=60;u=np.linspace(0,1,M)[:,None];path=(1-u)**3*a+3*(1-u)**2*u*(a+[s_*.012*k,-.035*k,.012])+3*(1-u)*u*u*(m+[0,.03,0])+u**3*e
        if srf is not None:
            for i in range(M):
                g=srf.ray((path[i,0],path[i,1],.6),(0,0,-1))
                if g is not None and u[i,0]>.18:path[i,2]=max(path[i,2],g[0][2]+.013*k/1.45)
            for _ in range(6):path[1:-1]=(path[:-2]+2*path[1:-1]+path[2:])/4
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))];tot=L[-1];at=lambda q:np.array([np.interp(q*tot,L,path[:,j]) for j in range(3)])
        nb=[f'br{sd}{i}' for i in range(4)]
        for i,b in enumerate(nb):bones[b]=('head' if i==0 else nb[i-1],at(i/4))
        nl=int(h.get('lobes',20));w0=.0105*k*h.get('braidW',1)
        # smooth core so no gaps open between the strands
        cm=10;cl_=26
        for A in range(cl_):
            f=A/(cl_-1);c=at(f*.985);t=at(min(1,f+.02))-at(max(0,f-.02));t/=np.linalg.norm(t);x=np.cross(t,[0,0,1.]);x/=np.linalg.norm(x);z=np.cross(x,t)
            for b in range(cm+1):an=2*np.pi*b/cm;d=x*np.cos(an)+z*np.sin(an);P.append(c+(x*np.cos(an)*1.02+z*np.sin(an)*.72)*w0*(1-.35*f)*.86);N.append(d);UV.append([b/cm*.2,f*1.2]);K.append(col*.62);B.append((nb,f))
        e_=np.array([(A*(cm+1)+b,(A+1)*(cm+1)+b,(A+1)*(cm+1)+b+1,A*(cm+1)+b+1) for A in range(cl_-1) for b in range(cm)])+n;T+=[e_[:,[0,1,2]],e_[:,[0,2,3]]];n+=cl_*(cm+1)
        for i in range(nl):
            q=(i+.5)/nl;c=at(q);t=at(min(1,q+.02))-at(max(0,q-.02));t/=np.linalg.norm(t);x=np.cross(t,[0,0,1.]);x/=np.linalg.norm(x);z=np.cross(x,t);sg=1 if i%2 else -1;w=w0*(1-.35*q);c=c+x*sg*w*.40
            ax=t*.90+x*(-sg)*.40;ax/=np.linalg.norm(ax);bx=np.cross(z,ax);R1=tot/nl*1.75;cc=col*r.uniform(.94,1.08);g=[];sm=5;ln=5
            for A in range(ln):
                f=A/(ln-1);rr=np.sin(np.pi*(f*.90+.05))**.55
                for b in range(sm+1):an=2*np.pi*b/sm;d=bx*np.cos(an)*w*.62+z*np.sin(an)*w*.80;q0_=c+ax*(f-.5)*2*R1+d*rr;P.append(q0_);v=d/w*.75+ax*(f-.5)*.35+(q0_-at(q))/w*.55;N.append(v/np.linalg.norm(v));UV.append([b/sm*.16+i*.13,f*.25]);K.append(cc*(.80+.25*np.sin(np.pi*f)));B.append((nb,q))
            e_=np.array([(A*(sm+1)+b,(A+1)*(sm+1)+b,(A+1)*(sm+1)+b+1,A*(sm+1)+b+1) for A in range(ln-1) for b in range(sm)])+n;T+=[e_[:,[0,1,2]],e_[:,[0,2,3]]];n+=ln*(sm+1)
        # tie + brush end
        t=at(1.)-at(.97);t/=np.linalg.norm(t)
        for i in range(9):
            an=i*2.4;d0=np.array([np.cos(an),0,np.sin(an)])*w0*.32;ln=4;c0=at(.99)+d0
            for A in range(ln):
                f=A/(ln-1);w=w0*.30*(1-f*.8)
                for b in(-1,0,1):P.append(c0+t*f*.030*k+d0*f*.6+np.array([np.sin(an),0,-np.cos(an)])*w*b);N.append(d0/np.linalg.norm(d0)+np.array([0,.05,0]));UV.append([b*.05+i*.1,f*.2]);K.append(col*r.uniform(.8,1.1));B.append((nb,1.))
            e_=np.array([(A*3+b,(A+1)*3+b,(A+1)*3+b+1,A*3+b+1) for A in range(ln-1) for b in range(2)])+n;T+=[e_[:,[0,1,2]],e_[:,[0,2,3]]];n+=ln*3
        c0=at(.985);x=np.cross(t,[0,0,1.]);x/=np.linalg.norm(x);z=np.cross(x,t);m_=8
        for A in range(3):
            for b in range(m_+1):an=2*np.pi*b/m_;d=(x*np.cos(an)+z*np.sin(an));P.append(c0+t*(A-1)*.006*k+d*w0*(.62 if A==1 else .5));N.append(d);UV.append([0,0]);K.append(pt.lin(h.get('tie',0x7a2f2a)));B.append((nb,.98))
        e_=np.array([(A*(m_+1)+b,(A+1)*(m_+1)+b,(A+1)*(m_+1)+b+1,A*(m_+1)+b+1) for A in range(2) for b in range(m_)])+n;T+=[e_[:,[0,1,2]],e_[:,[0,2,3]]];n+=3*(m_+1)
    P=np.array(P);N=np.array(N);T=np.concatenate(T);g=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);fl=(g*N[T].mean(1)).sum(1)<0;T[fl]=T[fl][:,[0,2,1]];return P,N,np.array(UV),T,np.clip(np.array(K),0,1),B,bones
def streaks(n=512,seed=4):
    r=np.random.default_rng(seed);x=np.arange(n);v=np.zeros(n)
    for f,a in((9,.5),(23,.6),(57,.7),(121,.5)):v+=a*np.sin(2*np.pi*(f*x/n)+r.uniform(0,6.28,1)+.8*np.sin(2*np.pi*x*3/n+r.uniform(0,6)))
    y=np.arange(n)[:,None];H=np.stack([np.interp((x+5*np.sin(2*np.pi*yy/n)+2*np.sin(2*np.pi*2*yy/n+1))%n,x,v) for yy in range(n)]);H+=pt.ni.gaussian_filter1d(r.normal(0,1.2,(n,n)),40,axis=0,mode='wrap')*4
    H=(H-H.min())/(H.max()-H.min());A=np.clip(222+95*(H-.5),0,255).astype(np.uint8);return np.repeat(A[...,None],3,2),pt.normal_from_height(H*3,1.5)
