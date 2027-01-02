import json, random, sys
from collections import Counter
R=json.load(open("d/cem.json")); N={r["nome"]:r for r in R.values()}
D="Tarauacá,Macapá,Boa Vista,Manaus,Petrolina,Vitória da Conquista,Fortaleza,Três Lagoas,Dourados,Brasília,São Paulo,Curitiba".split(",")
ALT=dict(zip(D,[170,16,85,92,376,923,21,319,430,1172,760,935])); ANO=dict(zip(D,[1913,1758,1890,1669,1870,1840,1726,1915,1935,1960,1554,1693]))
val={d:dict(pop=N[d]["pop"],area=N[d]["area"],pib=N[d]["pibpc"],arv=N[d]["arv"],alt=ALT[d],jovem=-N[d]["idm"],antiga=-ANO[d],leste=N[d]["lon"]) for d in D}
Q=list(val["Macapá"])
def perto(q,a,b):
    x,y=abs(val[a][q]),abs(val[b][q]); return {"jovem":abs(x-y)<1,"antiga":abs(x-y)<10,"leste":abs(x-y)<1,"alt":abs(x-y)<30}.get(q,abs(x-y)/max(x,y)<.04)
def duelo(rn,a,b,alvo):
    qs=Q[:]; rn.shuffle(qs); p={a:0,b:0}; L=[]
    for q in qs:
        if perto(q,a,b): continue
        w=a if val[a][q]>val[b][q] else b; p[w]+=1; L.append((q,w))
        if p[w]==alvo: return w,L
    return None,L
def torneio(s):
    rn=random.Random(s); v=D[:]; rn.shuffle(v); out=[]
    for alvo in (2,2):
        nv=[]; J=[]
        for i in range(0,len(v),2):
            w,L=duelo(rn,v[i],v[i+1],alvo)
            if not w: return None
            J.append((v[i],v[i+1],w,L)); nv.append(w)
        out.append(J); v=nv
    qs=Q[:]; rn.shuffle(qs)
    for q in qs:
        o=sorted(v,key=lambda d:val[d][q])
        if not perto(q,o[0],o[1]): break
    out.append((v,q,o[0])); f=[d for d in v if d!=o[0]]
    w,L=duelo(rn,f[0],f[1],3)
    if not w: return None
    out.append((f[0],f[1],w,L)); return out
if __name__=="__main__":
    C=Counter(); T=Counter(); B=[]
    for s in range(20000):
        t=torneio(s)
        if not t: continue
        C[t[3][2]]+=1
        for d in t[2][0]: T[d]+=1
        sc=0; f=set(t[3][:2]); L=t[3][3]
        sc+=3*(len(L)==5)+2*("Tarauacá" in t[2][0])+2*("Tarauacá" in f)+ (len(L)==5 and L[3][1]==t[3][2])
        al=[q for r in t[:2] for j in r for q,_ in j[3]]+[q for q,_ in L]; sc+= -max(Counter(al).values())*.3
        sc+=.35*sum(len(j[3])==3 for r in t[:2] for j in r)
        a="São Paulo"; sc+=1.5*(a in [x for j in t[1] for x in j[:2]] )
        sc+=1.5*(f!= {"São Paulo","Brasília"} and ("São Paulo" in t[2][0]))
        B.append((round(sc,2),s,t[3][2],t[3][0]+"x"+t[3][1],[x for x in t[2][0]]))
    n=sum(C.values()); print({k:round(100*v/n,1) for k,v in C.most_common()}); print("top3",{k:round(100*v/n) for k,v in T.most_common()})
    B.sort(reverse=True)
    for c in D: print(c,[b for b in B if b[2]==c][:3])
