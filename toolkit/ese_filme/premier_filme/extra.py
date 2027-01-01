from busca import *
# escapar do último lugar a 7 rodadas do fim
for c,n in((p,"PAL"),(f,"FLA")):
    m_=(T[31][:,c]==20);g9=m_;print(n,"ultimo na 31:",m_.sum(),"salvou:",(m_&(E[:,c]<18)).sum())
m_=(T[13][:,f]<=4);print("FLA top4 na 13:",m_.sum(),"caiu:",(m_&(E[:,f]>=18)).sum());m_=(T[13][:,p]<=4);print("PAL",m_.sum(),(m_&(E[:,p]>=18)).sum())
both=((T[31][:,p]==20)&(E[:,p]<18)|(T[31][:,f]==20)&(E[:,f]<18)).sum();print(both)
print("mesmos pontos na 37 e um cai outro nao",((PT[37][:,p]==PT[37][:,f])&((E[:,p]>=18)!=(E[:,f]>=18))).sum())
print("fla pts<=38 caiu",(z['P'][:,f]<=38).sum());w=(z['P'][:,p]<=41)
# derbis
import collections
gd=np.concatenate([GH[:,d1]-GA[:,d1],-(GH[:,d2]-GA[:,d2])]);print("derbis FLA v/e/d",(gd>0).sum(),(gd==0).sum(),(gd<0).sum())
# distancias
import math
L=dict(FLA=(52.448,-1.496),PAL=(53.746,-.368),ARS=(51.555,-.108),MCI=(53.483,-2.200),MUN=(53.463,-2.291),AVL=(52.509,-1.885),LIV=(53.431,-2.961),BOU=(50.735,-1.838),BHA=(50.862,-.084),NEW=(54.976,-1.622),BRE=(51.491,-.289),CHE=(51.482,-.191),NOT=(52.940,-1.133),CRY=(51.398,-.086),FUL=(51.475,-.222),LEE=(53.778,-1.572),EVE=(53.425,-3.003),TOT=(51.604,-.066),IPS=(52.055,1.145),SUN=(54.914,-1.388))
def km(a,b):
    r=math.radians;x=math.sin(r(b[0]-a[0])/2)**2+math.cos(r(a[0]))*math.cos(r(b[0]))*math.sin(r(b[1]-a[1])/2)**2;return 12742*math.asin(x**.5)
for c in("PAL","FLA"):
    o={k:km(L[c],v) for k,v in L.items() if k!=c};print(c,"soma ida e volta",round(2*sum(o.values())),"maior",max(o.items(),key=lambda q:q[1]));print({k:round(v) for k,v in o.items()})
s=8867
print("sequencia FLA sem vencer", "ult vitoria r24"); print("nota desvio forma na 8867")
