#!/usr/bin/env python3
"""build_char.py [id ...] [--face]  -> out/<id>.glb   (see README.md)"""
import sys,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,bpy
from mh import *
import body as bd,hair as hr,eyes as ey,paint as pt,blend
from glb import GLB,split
from cfgs import CFG
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out');os.makedirs(OUT,exist_ok=True)
def vnorm(P,T):
    n=np.zeros_like(P);g=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3):np.add.at(n,T[:,k],g)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def teeth(o):
    """arched rows of separate rounded teeth following the base jaw helpers; returns P,T,C,R(weights ref)"""
    P=[];T=[];K=[];R=[];n=0;ks=o['cfg']['headScale']
    for g,up in(('helper-upper-teeth',1),('helper-lower-teeth',0)):
        q=group(g);V=o['V'][q];zf=V[:,2].max();w=np.abs(V[:,0]).max();y=(V[:,1].min() if up else V[:,1].max());h=(V[:,1].max()-V[:,1].min());zb=V[:,2].min();sg=1 if up else -1;y-=(.0020 if up else .0082)*ks
        L=lambda t:np.array([w*.80*np.sin(t*1.50)/np.sin(1.50),0,zf-.0022*ks-(zf-zb)*1.02*abs(t)**1.75])
        # tooth boundaries as arch parameter (central incisors widest)
        wd=np.array([1.,.82,.92,.86,.9,1.1,1.1]) if up else np.array([.66,.70,.82,.86,.9,1.1,1.1]);e=np.r_[0,np.cumsum(wd)];e=e/e[-1]*.92;e=np.r_[-e[:0:-1],e]
        hh=h*(.50 if up else .40);tt=[];ph=[]
        for a in range(len(e)-1):
            u=np.linspace(0,1,(3 if o['cfg'].get('lod') else 5))[:-1] if a<len(e)-2 else np.linspace(0,1,(3 if o['cfg'].get('lod') else 5));tt+=list(e[a]+(e[a+1]-e[a])*u);ph+=list(u*2-1)
        X=[];K0=[];vs=np.array([0,.08,.35,1.]);nv=len(vs)+3
        for t,u in zip(tt,ph):
            c=L(t);d=L(t+.01)-L(t-.01);d/=np.linalg.norm(d);out=np.cross(d,[0,1,0]);out=out*(1 if out@np.array([c[0],0,.02])>0 else -1);gap=abs(u)**9
            for v in vs:
                X.append(c*[1,0,1]+out*ks*(.0016*(1-.45*gap)*np.sin(np.pi*min(1,.28+v*.62)))+[0,y+(.0042*ks*t*t if up else .0020*ks*t*t)+sg*hh*(v+ (.10*u*u+.06*gap)*(1-v)),0]);K0.append(np.array([1.12,1.05,.94])*(1-.14*gap)*(.86+.14*min(1,v*4))*(1-.72*abs(t)**1.6)*(1.-.42*v**1.5)*(1. if up else .72))
            for b_ in range(3):
                an=b_/2;X.append(c*[1,0,1]+out*ks*(.0022*np.sin(np.pi*min(.75,.25+an*.5))+.0002)+[0,y+(.0042*ks*t*t if up else .0020*ks*t*t)+sg*(hh*(.93-.16*gap)+h*.35*an),0]);K0.append(np.array([.44,.15,.14])*(1-.5*an)*(1-.6*abs(t)))
        X=np.array(X);m=len(tt);f=np.array([(a*nv+b_,(a+1)*nv+b_,(a+1)*nv+b_+1,a*nv+b_+1) for a in range(m-1) for b_ in range(nv-1)])
        tr=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]];cN=np.cross(X[tr[:,1]]-X[tr[:,0]],X[tr[:,2]]-X[tr[:,0]]);
        if cN[:,2].sum()<0:tr=tr[:,[0,2,1]]
        P.append(X);T.append(tr+n);K.append(np.array(K0));R.append(np.full(len(X),q[np.argmax(V[:,2])] if up else 724));n+=len(X)
    q=group('helper-tongue');im=-np.ones(len(V0),int);im[q]=np.arange(len(q));f=F[FG=='helper-tongue'];X=o['V'][q].copy();T.append(np.r_[im[f][:,[0,1,2]],im[f][:,[0,2,3]]]+n);P.append(X);K.append(np.tile([.56,.22,.20],(len(X),1))*(.60+.40*pt.ss(.07,.12,bd.C[q,2]))[:,None]);R.append(q)
    P=np.concatenate(P);T=np.concatenate(T);N=vnorm(P,T);fl=N@np.array([0,0,1.])
    return P,N,T,np.concatenate(K),np.concatenate(R)
def build(cid,face=False):
    t0=time.time();cfg=CFG[cid];log=lambda *a:print(f'[{cid} {time.time()-t0:5.1f}s]',*a,flush=True)
    o=bd.build(cfg);V=o['V'];vi,uv,t=bd.skin_mesh(cfg);t0_=t;vi0,uv0=vi,uv;log('eyecal',[round(float(x),2) for x in o['cal']],'lid',round(o['lid'],2),'gaze',round(o['gaze'],2),'gx',round(o['gazeX'],2));log('meas',{k:round(v,2) for k,v in (o['meas'] or {}).items()},'lipgap mm',round(o['gapmm'],2));log('body',V[:13380,1].max().round(3),'m head h',round(V[:13380,1].max()-V[591,1],3))
    HP,HN,HU,HT,HK,HRo,HA=hr.groom(o);log('hair tris',len(HT))
    cloth=None
    if not face:
        import outfit;cloth=outfit.dress(o,HP,HT);addnails(o,cloth,cfg);log('outfit tris',len(cloth['T']))
    bf=F[FG=='body'];card=HA<.9;parts=dict(skin=(V,bf),hair=(HP,HT[~card[HT].any(1)]))
    if cloth:parts['cloth']=(cloth['P'],cloth['T'])
    A=blend.ao(parts,dist=.09,samples=40 if '--fast' in sys.argv else 72);blend.reset();log('ao');A['hair']=np.where(card,.95,A['hair'])
    for q in range(9):A['skin']=A['skin']*.5+.5*(AD@np.r_[A['skin'],np.ones(len(V0)-len(A['skin']))])[:len(A['skin'])] if len(A['skin'])<len(V0) else A['skin']*.5+.5*(AD@A['skin'])
    col,nor,orm=bd.skin_texture(o,vi,uv,t,A['skin'][vi],1024 if '--fast' in sys.argv or cfg.get('lod') else 2048);log('skin tex')
    if cfg.get('skinTris',6800 if cfg.get('lod') else 15200):
        import qem;c=bd.C[vi];imp=1+24*np.exp(-(((np.abs(c[:,0]))/.052)**4+((c[:,1]-.722)/.062)**4))*(c[:,2]>.085)*(1-(bd.INM[vi]>.5)*.93)+2*(bd.EARS[vi]>.3);imp=np.where((c[:,1]>.6)&(bd.scalp(c,cfg)>.006)&(cfg['hair'].get('style')!='balding'),.12,imp);hnd=np.maximum(bd.handw('l'),bd.handw('r'))[vi];imp=np.where(np.abs(c[:,0])>.3,.9,imp);imp=np.where(hnd>.5,4. if cfg.get('lod') else 1e4,imp)
        ey_=np.min([np.linalg.norm((c-e)*[1,1,.8],axis=1) for e in bd.EYC],0);imp=np.where(ey_<.0235,1e5,imp)
        t=qem.simplify(V[vi],t,cfg.get('skinTris',6800 if cfg.get('lod') else 15200),imp);u_,iv=np.unique(t,return_inverse=True);t=iv.reshape(-1,3);vi,uv=vi[u_],uv[u_]
    if '--tex' in sys.argv:open(f'{OUT}/{cid}_skin.jpg','wb').write(bd.enc(col))
    g=GLB();g.j['samplers'][0]
    names=list(BONES);par={b:(RIG[b]['parent'] or None) for b in BONES};pos=dict(o['J'])
    pos['Root']=np.zeros(3);X=np.eye(len(names));extra=[]
    skirt=cloth['bones'] if cloth else {}
    for b,(p,pp) in skirt.items():names.append(b);par[b]=p;pos[b]=pp
    xt={};bra=None
    if cfg.get('braids'):
        cy=o['J']['neck_01'][1];fz=(cloth['P'][(abs(abs(cloth['P'][:,0])-.07)<.02)&(abs(cloth['P'][:,1]-(cy-.12))<.03)][:,2].max() if cloth else o['V'][(abs(bd.C[:,1]-.50)<.02)&(abs(bd.C[:,0])<.1)][:,2].max());bl=cfg.get('braidL',.21);bra=hr.braids(o,[np.array([.075,cy-bl,fz+.010]),np.array([.080,cy-.015,fz*.45+.030+cfg.get('braidOut',0)])],outfit.Srf(cloth['P'],cloth['T'],cloth['W'],cloth['N']) if cloth else None)
        for b,(p,pp) in bra[6].items():names.append(b);par[b]=p;pos[b]=pp
    for s,i in(('L',0),('R',1)):names.append('eye'+s);par['eye'+s]='head';pos['eye'+s]=o['eye'][i]
    g.skin(names,par,pos);nb=len(names);W=np.zeros((len(V0),nb));W[:,:len(BONES)]=WT;hb=names.index('head')
    for q in('helper-l-eye',):pass
    mc=g.image(bd.enc(col),'image/jpeg');mn=g.image(bd.enc(nor,88,1024),'image/jpeg');mo=g.image(bd.enc(orm,85,1024),'image/jpeg')
    msk=g.material('skin',mc,mo,mn,1.);S=o['shapes']
    def nd(P,N,T,d):return vnorm(P+d,T)-vnorm(P,T)
    N=normals(V,F);mor={}
    for n,d in S.items():
        dn=normals(V+d,F)-N;dn[np.abs(dn).max(1)<1e-4]=0;mor[n]=(d[vi],dn[vi])
    g.mesh('skin',V[vi],N[vi],uv,t,msk,W[vi],mor)
    # hair (+lashes)
    sm=smooth(np.stack(list(S.values())).transpose(1,0,2).reshape(len(V0),-1),5).reshape(len(V0),len(S),3)
    ha=np.clip(A['hair'],0,1)**.9;hc=HK*(.30+.70*ha[:,None])
    LP,LN,LT,LI,LWt=lashes(o,bf,cfg);n0=len(HP);HP2=np.r_[HP,LP];HT2=np.r_[HT,LT+n0];HN2=np.r_[HN,LN];HU2=np.r_[HU,np.zeros((len(LP),2))];lc_=pt.lin(cfg.get('lashColor',0x17100d));hc2=np.r_[hc,np.tile(lc_,(len(LP),1))];HR2=np.r_[HRo,LI[:,0]];q=LP
    HW2=W[HR2].copy();HW2[:]=0;HW2[:,hb]=1;lm=np.r_[np.zeros(n0,bool),np.ones(len(q),bool)];cr_=bd.C[HR2];br=(~lm)&(cr_[:,1]>.755)&(cr_[:,1]<.795)&(cr_[:,2]>.10)&(np.abs(cr_[:,0])<.055);from scipy.spatial import cKDTree as KD;fv=np.where((bd.HW>.5)&(np.arange(len(V0))<13380)&(bd.C[:,2]>.08)&(bd.C[:,1]>.752))[0];dd,ii=KD(V[fv]).query(HP2[br],8);ww=1/(dd+.002)**2;ww/=ww.sum(1,keepdims=True);SF={n:sm[HR2,i].copy() for i,n in enumerate(S)}
    for n in S:SF[n][n0:]=(S[n][LI]*LWt[...,None]).sum(1)
    lashclear(o,bf,S,LP,SF,n0)
    for i,n in enumerate(S):SF[n][br]=(S[n][fv][ii]*ww[...,None]).sum(1)
    hm={n:(SF[n],np.zeros_like(HP2)) for i,n in enumerate(S)}
    hatd=None
    if cloth and cfg.get('hat'):
        import outfit as of;hatd=of.hat(o,*cfg['hat']);pc,pn=hatd['plane'];d=(HP2-pc)@pn;from mathutils.bvhtree import BVHTree;from mathutils import Vector
        bt=BVHTree.FromPolygons(V.tolist(),np.r_[bf[:,[0,1,2]],bf[:,[0,2,3]]].tolist());Q=np.array([np.array(bt.find_nearest(Vector(p))[0]) for p in HP2]);k_=pt.ss(-.012,.012,d)*(1-lm);cen=pc*[1,0,1]+[0,1,0]*HP2;tq=Q+(HP2-Q)*.10;hm['hat']=((tq-HP2)*k_[:,None],np.zeros_like(HP2))
    a,b=hr.streaks();mh_=g.material('hair',g.image(bd.enc(a,85),'image/jpeg'),None,g.image(bd.enc(b,85),'image/jpeg'),.62,double=True)
    g.mesh('hair',HP2,HN2,HU2,HT2,mh_,HW2,hm,color=np.c_[pow_(hc2),np.r_[HA,np.zeros(len(q))]])
    # mouth
    MP,MN,MT,MK,MR=teeth(o);mW=np.zeros((len(MP),nb));mW[:,hb]=1;g.mesh('mouth',MP,MN,np.zeros((len(MP),2)),MT,g.material('mouth',rough=.28,double=True),mW,{n:(sm[MR,i],np.zeros_like(MP)) for i,n in enumerate(S)},color=np.c_[pow_(MK),np.ones(len(MK))])
    # eyes (rigid, skinned to their own bones)
    EP,EN,EU,ET=ey.eyeball(o['eyeR'],m=14 if cfg.get('lod') else 24);me=g.material('eye',g.image(bd.enc(ey.iris_tex(cfg['eye'],1024,cfg.get('iris',.50)),92,512),'image/jpeg'),rough=.12)
    P2=np.r_[EP+o['eye'][0],EP+o['eye'][1]];w2=np.zeros((len(P2),nb));w2[:len(EP),names.index('eyeL')]=1;w2[len(EP):,names.index('eyeR')]=1
    g.mesh('eyes',P2,np.r_[EN,EN],np.r_[EU,EU],np.r_[ET,ET+len(EP)],me,w2)
    if cloth:
        cw=np.zeros((len(cloth['P']),nb));cw[:,:cloth['W'].shape[1]]=cloth['W'];ca=np.where((cloth['K'][:,3]>.985)|(np.abs(cloth['K'][:,3]-.02)<.004)|(np.abs(cloth['K'][:,3]-.42)<.001),.72,np.clip(A['cloth'],0,1))
        import outfit;ct,cn=outfit.weave(cfg.get('weave','twill'));mcl=g.material('cloth',g.image(bd.enc(ct,88),'image/jpeg'),None,g.image(bd.enc(cn,88),'image/jpeg'),.9,double=True)
        K=cloth['K'].copy();K[:,:3]=pow_(K[:,:3]*(.60+.40*ca[:,None]**.9));gh=np.abs(K[:,3]-.995)<.002
        if gh.any():# guard hairs become part of the coat: same colour, same normal, visible only at the silhouette
            from scipy.spatial import cKDTree as KD;sf=np.where((K[:,3]<.01)&(np.abs(cloth['UV']).sum(1)>0))[0];root=np.where(gh)[0].reshape(-1,6);cen=cloth['P'][root[:,[0,3]]].mean(1);dd,ii=KD(cloth['P'][sf]).query(cen,3);ww=1/(dd+1e-3);ww/=ww.sum(1,keepdims=True);kc=(K[sf][ii][...,:3]*ww[...,None]).sum(1);nn=(cloth['N'][sf][ii]*ww[...,None]).sum(1);nn/=np.linalg.norm(nn,axis=1,keepdims=True)
            v=np.array([1.,1.03,1.12,1.,1.03,1.12]);K[root,:3]=kc[:,None]*v[None,:,None];cloth['N']=cloth['N'].copy();cloth['N'][root]=nn[:,None]
        g.mesh('cloth',cloth['P'],cloth['N'],cloth['UV'],cloth['T'],mcl,cw,None,color=K)
    if hatd:
        hw_=np.zeros((len(hatd['P']),nb));hw_[:,hb]=1;K=hatd['K'].copy();K[:,:3]=pow_(K[:,:3]);g.mesh('hat',hatd['P'],hatd['N'],hatd['UV'],hatd['T'],mcl,hw_,None,color=K)
    for n_,e_ in (cloth.get('extra') or {}).items() if cloth else ():
        ew=np.zeros((len(e_['P']),nb));ew[:,:e_['W'].shape[1]]=e_['W'];K=e_['K'].copy();K[:,:3]=pow_(K[:,:3]);g.mesh(n_,e_['P'],e_['N'],e_['UV'],e_['T'],mcl,ew,None,color=K);xt[n_]=len(e_['T'])
    if bra:
        BP,BN,BU,BT,BK,BB,_=bra;bw=np.zeros((len(BP),nb))
        for i,(nbs,q) in enumerate(BB):f=min(3.,max(0,q*4-.5));a=int(f);bw[i,names.index(nbs[a])]=1-(f-a);bw[i,names.index(nbs[min(3,a+1)])]+=f-a
        g.mesh('braids',BP,BN,BU,BT,mh_,bw,None,color=np.c_[pow_(BK),np.ones(len(BK))]);xt['braids']=len(BT)
    tj=o['T'];meta=dict(hem=float(cloth['P'][np.abs(cloth['W'][:,len(BONES):]).sum(1)>.5][:,1].min()) if cloth and (np.abs(cloth['W'][:,len(BONES):]).sum(1)>.5).any() else .5,tears=tearpaths(o),id=cid,lid=o['lid'],gaze=o['gaze'],gazeX=o['gazeX'],height=float(V[:13380,1].max()),eyeR=float(o['eyeR']),tips={b:[float(x) for x in tj[b]-o['J'][b]] for b in BONES if b!='Root'},sole=float(o['J']['foot_l'][1]),skirt=list(skirt),kind=cfg.get('outfit',{}).get('kind',''),hip=float(o['J']['pelvis'][1]))
    g.save(f'{OUT}/{cid}.glb.tmp',meta);os.replace(f'{OUT}/{cid}.glb.tmp',f'{OUT}/{cid}.glb');tr=dict(skin=len(t),hair=len(HT2),mouth=len(MT),eyes=2*len(ET),cloth=len(cloth['T']) if cloth else 0);tr.update(xt);tr['total']=sum(tr.values());log(tr,os.path.getsize(f'{OUT}/{cid}.glb')//1024,'KB')
def addnails(o,cloth,cfg):
    """finger nails join the cloth mesh (vertex alpha = gloss)"""
    base=pt.lin(cfg['skin']['base']);w_=cloth['W'].shape[1];n0=len(cloth['P'])
    for X,N,T,b,u in bd.nails(o):
        c=np.array([base*[1.10,.98,.95]*.80+[.10,.055,.055]]*len(X));c=np.where((u>.93)[:,None],np.array([.88,.83,.76])*.95,c);c=np.where((u<.10)[:,None],np.array([.90,.80,.76])*.95,c);W=np.zeros((len(X),w_));W[:,BI[b]]=1;k=dict(P=X,N=N,UV=np.zeros((len(X),2)),T=T+n0,K=np.c_[np.clip(c,0,1),np.full(len(X),.42)],W=W);n0+=len(X)
        for q in k:cloth[q]=np.concatenate([cloth[q],k[q]])
def lashes(o,bf,cfg):
    """upper lash line: one clean tapered band that follows the lid margin (3 rows), bound to the nearest lid vertices"""
    from mathutils.bvhtree import BVHTree;from mathutils import Vector;from scipy.spatial import cKDTree
    V=o['V'];f=bf[bd.HW[bf].min(1)>.5];bv=BVHTree.FromPolygons(V.tolist(),np.r_[f[:,[0,1,2]],f[:,[0,2,3]]].tolist());R=o['eyeR'];P=[];N=[];T=[];I=[];Wt=[];n0=0;fem=cfg.get('lash',0);LL=cfg.get('lashLen',1. if fem else .45)
    for i,e in enumerate(o['eye']):
        sg=1 if i==0 else -1;pts=[];ys=np.linspace(-R*.2,R*1.02,110)
        for x in np.linspace(-R*.99,R*.99,56):
            op=[]
            for y in ys:
                q=R*R-x*x-y*y;h=bv.ray_cast(Vector((e[0]+x,e[1]+y,e[2]+.2)),Vector((0,0,-1)),.3)[0];zb=e[2]+(np.sqrt(q) if q>0 else -.5*R);op.append(q>0 and (h is None or h[2]<zb-.0004))
            op=np.array(op)
            if not op.any():continue
            k=np.where(op)[0].max();h=bv.ray_cast(Vector((e[0]+x,e[1]+ys[min(k+1,109)]+.0002,e[2]+.2)),Vector((0,0,-1)),.3)[0]
            if h is not None:pts.append(np.array(h))
        pts=np.array(pts);pts=pts[np.argsort(pts[:,0]*sg)];pts=pts[int(len(pts)*.10):max(8,int(len(pts)*.985))]
        for _ in range(4):pts[1:-1]=(pts[:-2]+2*pts[1:-1]+pts[2:])/4
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];m=15;u=np.linspace(0,1,m);p=np.stack([np.interp(u*L[-1],L,pts[:,j]) for j in range(3)],1);k_=o['cfg']['headScale']/1.42
        ou=p-e;ou/=np.linalg.norm(ou,axis=1,keepdims=True);tp=np.minimum(1,u*3.2)**1.1*np.minimum(1,(1-u)*3.6+.06);band=(.00040+.00070*u)*tp*k_*cfg.get('lashBand',1.);tip=(.0006+.0034*u**1.3)*tp*k_*LL
        side=np.array([sg,0,0]);q0=p-np.array([0,.0020,0])*(k_*np.minimum(1,tp*1.6)*1.15)[:,None]-e;r0=e+q0/np.linalg.norm(q0,axis=1,keepdims=True)*R*1.052;r1=p+np.array([0,1,0])*band[:,None]+ou*(.0002+.0013*tp)[:,None];r2=r1+(ou*.80+np.array([0,.42,0])+side*(u[:,None]*.55))*tip[:,None]
        if u is not None:pass
        X=np.concatenate([r0,r1,r2]);P.append(X);N.append(np.concatenate([ou]*3));q=np.array([(a*m+j,a*m+j+1,(a+1)*m+j+1,(a+1)*m+j) for a in range(2) for j in range(m-1)])+n0;T+=[q[:,[0,1,2]],q[:,[0,2,3]]];n0+=3*m
        c=bd.C;cand=np.where((np.arange(len(V))<13380)&(np.linalg.norm(c-bd.EYC[i],axis=1)<.027)&(c[:,1]>bd.EYC[i][1]-.0015)&(c[:,2]>bd.EYC[i][2]+.002))[0];dd,ii=cKDTree(V[cand]).query(p,4);w=1/(dd+.0003)**2;w/=w.sum(1,keepdims=True);I.append(np.tile(cand[ii],(3,1)));Wt.append(np.tile(w,(3,1)))
    return np.concatenate(P),np.concatenate(N),np.concatenate(T),np.concatenate(I),np.concatenate(Wt)
def lashclear(o,bf,S,LP,SF,n0):
    """closed and half closed eyes: the lash band lies on the lid as one clean line"""
    from mathutils.bvhtree import BVHTree;from mathutils import Vector
    V=o['V'];f=bf[bd.HW[bf].min(1)>.5];t=np.r_[f[:,[0,1,2]],f[:,[0,2,3]]].tolist();k=len(LP)//2;m=k//3
    for i,s in enumerate('LR'):
        e=o['eye'][i];ix=np.arange(i*k,(i+1)*k)
        def fix(D,X,shut=False,ex_=1.):# D surface, X lash points (3 rows)
            bv=BVHTree.FromPolygons(D.tolist(),t);X=X.copy();row=X[:m]
            for q in range(len(X)):
                d=X[q]-e;r=np.linalg.norm(d);d/=r;h=bv.ray_cast(Vector(e+d*o['eyeR']*2.6),Vector(-d),o['eyeR']*1.7)
                if h[0] is not None:rs=np.linalg.norm(np.array(h[0])-e);X[q]=e+d*max(r,rs+[.0003,.0006,.0009][q//m]*ex_)
            if shut:# where the lids do not quite meet, the lash band covers the gap
                R=o['eyeR'];xs=np.linspace(X[m][0],X[2*m-1][0],m)-e[0];c=np.zeros(m);w=np.zeros(m);ou=np.argsort(X[m:2*m][:,0]);
                for a in range(m):
                    x=xs[a];y0=float(np.interp(x+e[0],X[m:2*m][ou,0],X[m:2*m][ou,1]))-e[1];op=[]
                    for y in np.linspace(y0-R*.40,y0+R*.28,60):
                        qq=R*R-x*x-y*y
                        if qq<=0:continue
                        h=bv.ray_cast(Vector((e[0]+x,e[1]+y,e[2]+.2)),Vector((0,0,-1)),.3)[0]
                        if h is None or h[2]<e[2]+np.sqrt(qq)+.0002:op.append(y)
                    c[a],w[a]=((min(op)+max(op))/2,(max(op)-min(op))/2+.0005) if op else (y0,.0003)
                u=np.linspace(-1,1,m);c=np.polyval(np.polyfit(u,c,3),u);g=w.copy()
                for a in range(m):w[a]=max(g[max(0,a-1):a+2])
                for _ in range(2):w[1:-1]=(w[:-2]+2*w[1:-1]+w[2:])/4
                tp=np.minimum(1,np.minimum((u+1)*2.2,(1-u)*2.8)+.10);w=np.maximum(np.maximum(np.minimum(w,.0022)*tp**.5,np.where(g>.0004,np.minimum(g,.0022),0)),.00018);LL=o['cfg'].get('lashLen',1. if o['cfg'].get('lash',0) else .45)
                for r_,yy,dz in((0,c-w,0),(1,c+w,.0001),(2,c-w-(.0006+.0016*LL*(u+1)/2)*tp,.0006+.0010*LL)):
                    for a in range(m):
                        x,y=xs[a],yy[a];z=np.sqrt(max(1e-9,(R*1.03)**2-x*x-y*y));h=bv.ray_cast(Vector((e[0]+x,e[1]+y,e[2]+.2)),Vector((0,0,-1)),.3)[0]
                        X[r_*m+a]=e+[x,y,max(z,(h[2]-e[2]) if h is not None else -1)+.0005+dz]
                return X
            for a in range(3):
                R_=X[a*m:(a+1)*m]
                for _ in range(3):R_[1:-1]=(R_[:-2]+2*R_[1:-1]+R_[2:])/4
            return X
        b,h=S['blink'+s],S['mid'+s];x1=fix(V+b,LP[ix]+SF['blink'+s][n0+ix],True);SF['blink'+s][n0+ix]=x1-LP[ix];xh=fix(V+b*.5+h,LP[ix]+SF['blink'+s][n0+ix]*.5+SF['mid'+s][n0+ix],ex_=2.2);SF['mid'+s][n0+ix]=xh-LP[ix]-SF['blink'+s][n0+ix]*.5
def tearpaths(o):
    S=hr.Surf(o);R=[]
    for sg in(1,-1):
        p=[]
        for y,x in((.7395,.031),(.735,.0325),(.727,.034),(.716,.0345),(.704,.0335),(.692,.0315),(.680,.029),(.668,.026)):q,n,_,_=S.fromC([sg*x,y,.135]);p.append([round(float(v),4) for v in q+n*.0006])
        R.append(p)
    return R
def pow_(c):return np.where(np.clip(c,0,1)<=.04045,np.clip(c,0,1)/12.92,((np.clip(c,0,1)+.055)/1.055)**2.4)
if __name__=='__main__':
    ids=[a for a in sys.argv[1:] if not a.startswith('--')] or list(CFG)
    for c in ids:build(c,'--face' in sys.argv)
