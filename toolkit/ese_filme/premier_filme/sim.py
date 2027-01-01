"""Simulação "E SE Flamengo e Palmeiras jogassem a Premier League" — python3 sim.py
Nota de cada clube = Opta Power Rankings de 31/07/2026 (antes da temporada). Quanto vale 1 ponto de nota = aprendido nos 180 jogos reais da Premier League 2026/27 já disputados (Poisson).
Flamengo entra na vaga e na tabela do Coventry; Palmeiras, na do Hull. Variação de forma por time (a nota não acerta tudo) também estimada nos dados."""
import json,os,numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln
H=os.path.dirname(os.path.abspath(__file__));N=10000
R={"ARS":100.0,"MCI":98.2,"MUN":96.1,"AVL":95.2,"LIV":94.7,"BOU":94.7,"BHA":93.7,"NEW":93.3,"BRE":93.1,"CHE":92.6,"NOT":92.4,"CRY":92.0,"FUL":91.8,"LEE":91.5,"EVE":91.2,"TOT":90.8,"COV":90.7,"IPS":90.5,"SUN":90.3,"HUL":90.0}  # NEW (13º; a fonte traz 98,3, erro de digitação evidente), SUN (42º) e HUL (47º): nota aproximada pela posição
M=json.load(open(H+"/pl26.json"))["matches"]
D=[(R[m["homeTeam"]["tla"]]-R[m["awayTeam"]["tla"]],m["score"]["fullTime"]["home"],m["score"]["fullTime"]["away"],m["homeTeam"]["tla"],m["awayTeam"]["tla"]) for m in M if m["status"]=="FINISHED"]
d=np.array([x[0] for x in D]);x=np.array([x[1] for x in D]);y=np.array([x[2] for x in D])
def nll(p):
    a,h,b=p;l=np.exp(a+h+b*d);m=np.exp(a-b*d);return -(x*np.log(l)-l+y*np.log(m)-m).sum()
a,h,b=minimize(nll,[.3,.1,.03]).x
print("jogos",len(D),"gols/j",(x+y).mean(),"a,h,b",a,h,b,"gols casa x fora iguais",np.exp(a+h),np.exp(a),"erro b",)
# erro-padrão de b
eps=1e-3;f=lambda q:nll([a,h,q]);se=1/np.sqrt((f(b+eps)-2*f(b)+f(b-eps))/eps**2);print("b ±",se)
# forma: sd do desvio (em log) de cada time além do acaso
T=sorted({q for z in D for q in z[3:]});dev=[];
for t in T:
    o=e=0
    for dd,gx,gy,A,B in D:
        if A==t:o+=gx-gy;e+=np.exp(a+h+b*dd)-np.exp(a-b*dd)
        if B==t:o+=gy-gx;e+=np.exp(a-b*dd)-np.exp(a+h+b*dd)
    dev.append((o-e)/18)
v=np.var(dev);print("sd saldo/jogo além do esperado",v**.5,"acaso",(2.75/18)**.5);print(dict(zip(T,np.round(dev,2))))
FORMA=round(float(np.sqrt(v-2.82/18)/(2*(x+y).mean()/2*b)),2);print("FORMA (sd em pontos de nota)",FORMA)
rng=np.random.default_rng(2027);R["FLA"]=90.4;R["PAL"]=90.4
S={"COV":"FLA","HUL":"PAL"};s_=lambda q:S.get(q,q)
J=sorted([(m["matchday"],m["utcDate"],s_(m["homeTeam"]["tla"]),s_(m["awayTeam"]["tla"])) for m in M])
C=sorted({j[2] for j in J});I={c:i for i,c in enumerate(C)};assert len(C)==20 and len(J)==380
rt=np.array([R[c] for c in C])[None]+rng.normal(0,FORMA,(N,20))
hi=np.array([I[j[2]] for j in J]);ai=np.array([I[j[3]] for j in J]);dd=rt[:,hi]-rt[:,ai]
GH=rng.poisson(np.exp(a+h+b*dd)).astype(np.int16);GA=rng.poisson(np.exp(a-b*dd)).astype(np.int16)
P=np.zeros((N,20),int);G=np.zeros((N,20),int);F=np.zeros((N,20),int)
TAB=np.zeros((39,N,20),int)
K=lambda:P*1e6+G*1e3+F+rng.random((N,20))*.1
pos=lambda:(-K()).argsort(1).argsort(1)+1
PTS=np.zeros((39,N,20),int)
md=np.array([j[0] for j in J])
for r in range(1,39):
    for q in np.where(md==r)[0]:
        g1,g2=GH[:,q],GA[:,q];i,k=hi[q],ai[q]
        P[:,i]+=3*(g1>g2)+(g1==g2);P[:,k]+=3*(g2>g1)+(g1==g2);G[:,i]+=g1-g2;G[:,k]+=g2-g1;F[:,i]+=g1;F[:,k]+=g2
    TAB[r]=pos();PTS[r]=P
fl,pa=I["FLA"],I["PAL"];E=TAB[38]
if __name__=="__main__":
    for c in C: print(c,"tit %.1f top4 %.1f z3 %.1f pts %.1f"%((E[:,I[c]]==1).mean()*100,(E[:,I[c]]<=4).mean()*100,(E[:,I[c]]>=18).mean()*100,P[:,I[c]].mean()))
    f_,p_=E[:,fl],E[:,pa]
    print("ambos caem",((f_>=18)&(p_>=18)).sum(),"so fla",((f_>=18)&(p_<18)).sum(),"so pal",((p_>=18)&(f_<18)).sum(),"nenhum",((p_<18)&(f_<18)).sum(),"PAL na frente",(p_<f_).sum())
    print("campeao fla",(f_==1).sum(),"pal",(p_==1).sum(),"top5",(f_<=5).sum(),(p_<=5).sum(),"melhor",f_.min(),p_.min(),"pts max",P[:,fl].max(),P[:,pa].max())
    np.savez_compressed("/home/claude/ese/simpl.npz",GH=GH,GA=GA,E=E,P=P,TAB=TAB.astype(np.int8),PTS=PTS.astype(np.int16),G=G);json.dump(dict(C=C,J=J,FORMA=FORMA,a=a,h=h,b=b),open("/home/claude/ese/pl_meta.json","w"))
