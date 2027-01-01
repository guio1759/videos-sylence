import sys;from busca import *
s=int(sys.argv[1])
for c in("PAL","FLA"):
    print(c);tot=0
    for r,a,x,y in res(s,c): print(r,a,f"{x}-{y}","VED"[0 if x>y else 1 if x==y else 2],"pos",T[r,s,I[c]],"pts",PT[r,s,I[c]],end=" | ")
    print()
for r in(5,12,16,19,25,31,32,33,35,36,37,38):
    o=np.argsort(T[r,s]);print(r,[(C[i],int(PT[r,s,i])) for i in o][0:5],"...",[(C[i],int(PT[r,s,i])) for i in o][11:])
for r in(36,37,38):print(r,[(j[2],int(GH[s,i]),int(GA[s,i]),j[3]) for i,j in enumerate(J) if j[0]==r])
g=z["G"][s];print({C[i]:int(g[i]) for i in np.argsort(E[s])})
