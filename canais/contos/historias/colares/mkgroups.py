import json, script as S, sscript as SS
def grp(items, lim):
    out=[];cur=[];n=0
    for k,t in items:
        if cur and n+len(t)>lim: out.append(cur);cur=[];n=0
        cur.append((k,t)); n+=len(t)+15
    return out+[cur]
G=[["N",g] for g in grp([(k,t) for k,s,t in S.L if s=="N"],1300)]+[["C",[(k,t) for k,s,t in S.L if s=="C"]],["O",[(k,t) for k,s,t in S.L if s=="O"]]]
sv=[(f"s{n}_{i}",t) for n,c in SS.SH.items() for i,t in enumerate(c["b"]) if isinstance(t,str)]+[("END",SS.END)]
G2=[["N",g] for g in grp(sv,1300)]
json.dump(G,open("groups.json","w"),ensure_ascii=False); json.dump(G2,open("sgroups.json","w"),ensure_ascii=False)
V=dict(N="V4EwucLeOdud0GK978gm",C="b9WZGn6U6yGxqFJBqfPP",O="1CWqQZXgRzahz8DfQHYe")
for nm,GG in (("g",G),("s",G2)):
    for i,(s,g) in enumerate(GG): print(nm,i,json.dumps({"voice":V[s],"intent":{"language":"pt-BR","optimizeFor":"accuracy"},"constraints":{"allowedProviders":{"tts":["elevenlabs:eleven_v3"]}},"text":"\n[long pause]\n".join(t for _,t in g)},ensure_ascii=False)); print()
