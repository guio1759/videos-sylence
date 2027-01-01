import json,numpy as np
z=np.load("/home/claude/ese/simpl.npz");m=json.load(open("/home/claude/ese/pl_meta.json"));C=m["C"];J=m["J"];I={c:i for i,c in enumerate(C)};f,p=I["FLA"],I["PAL"];T=z["TAB"];PT=z["PTS"];E=z["E"];GH,GA=z["GH"],z["GA"]
q=lambda r,a,b:[i for i,j in enumerate(J) if j[0]==r and j[2]==a and j[3]==b][0]
d1,d2=q(2,"FLA","PAL"),q(32,"PAL","FLA")
def res(s,c):
    o=[]
    for i,j in enumerate(J):
        if c in j[2:]: o.append((j[0],("C" if j[2]==c else "F")+(j[3] if j[2]==c else j[2]),int(GH[s,i] if j[2]==c else GA[s,i]),int(GA[s,i] if j[2]==c else GH[s,i])))
    return o
out=[]
for s in range(10000):
    ef,ep=E[s,f],E[s,p]
    tf,tp=T[1:39,s,f],T[1:39,s,p]
    sc=0
    if abs(PT[37,s,f]-PT[37,s,p])<=3: sc+=3
    l17=sorted(PT[37,s])[::-1]; 
    vivo=lambda c: abs(PT[37,s,c]-(l17[16] if T[37,s,c]>17 else l17[17]))<=3 and 12<=T[37,s,c]<=19
    if vivo(f): sc+=3
    if vivo(p): sc+=3
    if T[19,s,f]<=9 and T[19,s,p]>=17: sc+=3
    if T[19,s,p]<=9 and T[19,s,f]>=17: sc+=2
    if T[37,s,p]>=18 and ep<18: sc+=3
    if T[37,s,f]<18 and ef>=18: sc+=3
    if (ef>=18)!=(ep>=18): sc+=2
    if T[10,s,f]<=5: sc+=1
    if GH[s,d2]>GA[s,d2]: sc+=1
    if GH[s,d1]>GA[s,d1]: sc+=1
    sc+= .15*(np.abs(np.diff(tp)).sum()+np.abs(np.diff(tf)).sum())/10
    out.append((sc,s))
out.sort(reverse=True)
if __name__=="__main__":
    for sc,s in out[:22]:
        print(round(sc,2),s,"FLA fim",E[s,f],"PAL fim",E[s,p],"pts",PT[38,s,f],PT[38,s,p],"R37",T[37,s,f],T[37,s,p],"derbis",GH[s,d1],GA[s,d1],"|",GH[s,d2],GA[s,d2]);print("  F",*T[1:39,s,f]);print("  P",*T[1:39,s,p])
