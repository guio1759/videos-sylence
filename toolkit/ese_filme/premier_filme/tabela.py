import json,numpy as np
from busca import *
s=8867;g=np.zeros(20,int);pt=np.zeros(20,int);gf=np.zeros(20,int);TB=[];JG={"PAL":[],"FLA":[]}
for r in range(1,39):
    for i,j in enumerate(J):
        if j[0]!=r: continue
        a,b,x,y=j[2],j[3],int(GH[s,i]),int(GA[s,i]);A_,B_=I[a],I[b];g[A_]+=x-y;g[B_]+=y-x;gf[A_]+=x;gf[B_]+=y;pt[A_]+=3*(x>y)+(x==y);pt[B_]+=3*(y>x)+(x==y)
        for c in JG:
            if c in(a,b): JG[c].append([a,x,y,b])
    o=sorted(range(20),key=lambda k:T[r,s,k]);assert all((pt[o[q]],g[o[q]],gf[o[q]])>=(pt[o[q+1]],g[o[q+1]],gf[o[q+1]]) for q in range(19))
    TB.append([[C[k],int(pt[k]),int(g[k])] for k in o])
rng=np.random.default_rng(5)
json.dump(dict(tab=TB,jogos=JG,pf=[int(v) for v in (E[:,p]<E[:,f]).astype(int)]),open("temp.json","w"));print(TB[36][13:],TB[37][13:])
