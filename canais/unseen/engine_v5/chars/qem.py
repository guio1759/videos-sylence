# Half-edge-collapse simplifier: survivors are original vertices, so uv, weights and morphs stay exact.
import numpy as np,heapq
def simplify(P,T,target,imp):
    P=np.asarray(P);T=[tuple(map(int,t)) for t in T];n=len(P);vt=[set() for _ in range(n)];Q=np.zeros((n,4,4));ec={}
    for i,t in enumerate(T):
        a,b,c=P[list(t)];m=np.cross(b-a,c-a);l=np.linalg.norm(m)
        if l>1e-14:
            m=m/l;q=np.append(m,-m@a);K=np.outer(q,q)*l
            for v in t:Q[v]+=K
        for v in t:vt[v].add(i)
        for k in range(3):e=(min(t[k],t[(k+1)%3]),max(t[k],t[(k+1)%3]));ec[e]=ec.get(e,0)+1
    lock=np.zeros(n,bool)
    for (a,b),c in ec.items():
        if c!=2:lock[a]=lock[b]=True
    nb=lambda v:{w for i in vt[v] for w in T[i]}-{v}
    def cost(u,v):# collapse u into v
        x=np.append(P[v],1);return (x@(Q[u]+Q[v])@x+1e-9*((P[u]-P[v])**2).sum()*30)*imp[u]
    st=np.zeros(n,int);H=[]
    def push(u):
        if lock[u]:return
        b=min(((cost(u,v),v) for v in nb(u)),default=None)
        if b:heapq.heappush(H,(b[0],u,b[1],st[u]))
    for u in range(n):push(u)
    alive=len(T);dead=np.zeros(len(T),bool)
    while H and alive>target:
        c,u,v,s=heapq.heappop(H)
        if s!=st[u] or not vt[u]:continue
        if v not in nb(u):st[u]+=1;push(u);continue
        if len(nb(u)&nb(v))>2:st[u]+=1;continue
        ok=True
        for i in vt[u]:
            t=T[i]
            if v in t:continue
            a=P[list(t)];b=P[[v if w==u else w for w in t]];n0=np.cross(a[1]-a[0],a[2]-a[0]);n1=np.cross(b[1]-b[0],b[2]-b[0])
            if n0@n1<.25*np.linalg.norm(n0)*np.linalg.norm(n1)+1e-20:ok=False;break
        if not ok:st[u]+=1;continue
        for i in list(vt[u]):
            t=T[i]
            if v in t:
                for w in t:vt[w].discard(i)
                dead[i]=True;alive-=1
            else:T[i]=tuple(v if w==u else w for w in t);vt[v].add(i)
        vt[u]=set();Q[v]+=Q[u]
        for w in nb(v)|{v}:st[w]+=1;push(w)
    return np.array([t for i,t in enumerate(T) if not dead[i]])
