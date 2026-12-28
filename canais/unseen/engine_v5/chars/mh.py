# MakeHuman/MPFB CC0 base mesh access + stylisation maths. Units: metres, y up, z forward, character's left = +x.
import numpy as np,gzip,json,os,glob
from scipy import sparse
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'cc0')
def load_obj():
    V=[];VT=[];F=[];FT=[];G=[];g=''
    for l in open(D+'/3dobjs/base.obj'):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):g=l.split()[1]
        elif l.startswith('f '):
            q=[p.split('/') for p in l.split()[1:]];a=[int(p[0])-1 for p in q];b=[int(p[1])-1 for p in q]
            if len(a)==3:a.append(a[-1]);b.append(b[-1])
            F.append(a);FT.append(b);G.append(g)
    return np.array(V)*.1,np.array(VT),np.array(F),np.array(FT),np.array(G)
V0,VT,F,FT,FG=load_obj()
VG=json.load(open(D+'/mesh_metadata/basemesh_vertex_groups.json'))
def group(n):return np.concatenate([np.arange(a,b+1) for a,b in VG[n]])
_c={}
def tgt(n):
    if n not in _c:
        p=D+'/targets/'+n+'.target.gz';d=np.zeros_like(V0)
        for l in gzip.open(p,'rt'):
            q=l.split()
            if len(q)==4 and q[0][0]!='#':d[int(q[0])]=[float(x)*.1 for x in q[1:]]
        _c[n]=d
    return _c[n]
def lr(n,w):# both sides
    p,f=n.split('/');return [(f'{p}/{s}-{f}',w) for s in'lr']
def macro(sex,age,muscle=.5,weight=.5,race='caucasian',height=0.):
    """sex 0 f..1 m ; age 0=1y .1875=~10y .5=25y 1=90y ; race name or {name:share}; returns list of (target,weight)"""
    if age>=.5:a=[('young',min(1,2*(1-age))),('old',max(0,2*age-1))]
    elif age>=.1875:u=(age-.1875)/.3125;a=[('child',1-u),('young',u)]
    else:a=[('baby',1-age/.1875),('child',age/.1875)]
    g=[('female',1-sex),('male',sex)];R=race if isinstance(race,dict) else {race:1.}
    m=[('minmuscle',max(0,1-2*muscle)),('averagemuscle',1-abs(2*muscle-1)),('maxmuscle',max(0,2*muscle-1))]
    w=[('minweight',max(0,1-2*weight)),('averageweight',1-abs(2*weight-1)),('maxweight',max(0,2*weight-1))]
    L=[]
    for gn,gw in g:
        for an,aw in a:
            for rn,rw in R.items():L.append((f'macrodetails/{rn}-{gn}-{an}',gw*aw*rw))
            for mn,mw in m:
                for wn,ww in w:
                    k=gw*aw*mw*ww;L.append((f'macrodetails/universal-{gn}-{an}-{mn}-{wn}',k))
                    if height and an!='baby':L.append((f"macrodetails/height/{gn}-{an}-{mn}-{wn}-{'max' if height>0 else 'min'}height",k*abs(height)))
    return [x for x in L if abs(x[1])>1e-4]
def apply(V,L):
    V=V.copy()
    for n,w in L:
        try:V+=w*tgt(n)
        except FileNotFoundError:print('missing target',n)
    return V
_r=json.load(open(D+'/rigs/standard/rig.game_engine.json'));RIG=_r.get('bones',_r)
_w=json.load(open(D+'/rigs/standard/weights.game_engine.json'))['weights']
def topo():
    o=[]
    def go(n):
        o.append(n)
        for k in RIG:
            if RIG[k]['parent']==n:go(k)
    go([k for k in RIG if not RIG[k]['parent']][0]);return o
BONES=topo();BI={b:i for i,b in enumerate(BONES)}
WT=np.zeros((len(V0),len(BONES)))
for b,l in _w.items():
    for i,x in l:WT[int(i),BI[b]]=x
WT/=np.maximum(WT.sum(1,keepdims=True),1e-9)
def cube(V,n):return V[group(n)].mean(0)
def joints(V):return {b:(cube(V,RIG[b]['head']['cube_name']) if RIG[b]['head'].get('cube_name') else V[RIG[b]['head']['vertex_indices']].mean(0)) for b in BONES}
def tails(V):return {b:(cube(V,RIG[b]['tail']['cube_name']) if RIG[b]['tail'].get('cube_name') else V[RIG[b]['tail']['vertex_indices']].mean(0)) for b in BONES}
def adj(F,n):
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);e=e[e[:,0]!=e[:,1]]
    A=sparse.coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr();A.data[:]=1
    d=np.asarray(A.sum(1)).ravel();return sparse.diags(1/np.maximum(d,1))@A
AD=adj(F,len(V0))
def smooth(X,it,A=None,lam=.5):
    A=AD if A is None else A
    for _ in range(it):X=X+lam*(A@X-X)
    return X
def ss(a,b,x):
    t=np.clip((x-a)/(b-a+1e-12),0,1);return t*t*(3-2*t)
def normals(V,F):
    n=np.zeros_like(V);a=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]])
    for k in range(4):np.add.at(n,F[:,k],a)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
