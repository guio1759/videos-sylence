import json, script as S, sscript as SS
def grp(items, lim):
    out=[];cur=[];n=0
    for k,t in items:
        if cur and n+len(t)>lim: out.append(cur);cur=[];n=0
        cur.append((k,t)); n+=len(t)+15
    if cur: out.append(cur)
    return out
G=[]
G+=[["N",g] for g in grp([(k,t) for k,s,t in S.L if s=="N"],1250)]
G+=[["V",[(k,t) for k,s,t in S.L if s in "V"]]]
G+=[["A",[(k,t) for k,s,t in S.L if s in "A"]]]
G+=[["K",[(k,t) for k,s,t in S.L if s=="K"]]]
json.dump(G,open("groups.json","w"),ensure_ascii=False)
sv=[(f"s{n}_{i}",b[2]) for n,c in SS.SH.items() for i,b in enumerate(c["beats"]) if b[0]=="v"]+[("END",SS.END)]
G2=[["N",g] for g in grp(sv,1250)]
json.dump(G2,open("sgroups.json","w"),ensure_ascii=False)
for nm,GG in (("L",G),("S",G2)):
    for i,(s,g) in enumerate(GG): print("=====",nm,i,s,sum(len(t) for _,t in g)); print("\n[long pause]\n".join(t for _,t in g))
