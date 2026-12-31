"""subtitles.srt from timeline.json word times: up to 2 lines, 42 characters each, never across a beat"""
import json,re,textwrap
A='/home/claude/filme/audio/'; T=json.load(open(A+'timeline.json')); S=[]; import sys; sys.path[:0]=[A]; import listen as E
def wrap(t):
    if len(t)<=42: return [t]
    best=None
    for m in re.finditer(' ',t):
        a,b=t[:m.start()],t[m.end():]
        if len(a)<=42 and len(b)<=42:
            c=abs(len(a)-len(b))-(12 if a[-1] in ',.?!' else 0)+(8 if re.search(r"\b(a|the|of|to|her|his|and|in|on|at|for)$",a) else 0)
            if best is None or c<best[0]: best=(c,[a,b])
    return best and best[1]
for b in T['beats']:
    s=b['speech']
    if not s: continue
    tk=s['text'].split(); n=[len([w for w in re.findall(r"[A-Za-zñÑ'’\-]+",re.sub(r'\d+',lambda m:E.num(m[0]),k)) if re.search('[A-Za-z]',w)]) for k in tk]; assert sum(n)==len(s['words']),b['id']; W=[];i=0
    for k,q in zip(tk,n): W.append((k,s['words'][i]['t0'],s['words'][i+q-1]['t1'])); i+=q
    cur=[]; sent=[]
    for k in W:
        cur.append(k)
        if k[0].rstrip('"”')[-1:] in '.?!': sent.append(cur); cur=[]
    if cur: sent.append(cur)
    out=[]
    for q in sent:      # long sentences are split at a comma or at the longest pause
        todo=[q]
        while todo:
            z=todo.pop(0); t=' '.join(k[0] for k in z)
            if wrap(t): out.append(z); continue
            c=max(range(1,len(z)),key=lambda i:(3*(z[i-1][0][-1] in ',;:')+2*min(1,z[i][1]-z[i-1][2])-abs(i/len(z)-.5)*4)); todo[:0]=[z[:c],z[c:]]
    m=[]
    for z in out:       # join very short neighbours
        whole=m and (len(m)<2 or m[-2][-1][0].rstrip('"')[-1] in '.?!')
        if m and (whole or z[0] not in [q[0] for q in sent]) and z[0][1]-m[-1][-1][2]<.7 and wrap(' '.join(k[0] for k in m[-1]+z)) and (z[-1][2]-z[0][1]<1.1 or m[-1][-1][2]-m[-1][0][1]<1.1): m[-1]=m[-1]+z
        else: m.append(z)
    S+=[[z[0][1]-.04,z[-1][2]+.25,wrap(' '.join(k[0] for k in z))] for z in m]
for a,b in zip(S,S[1:]+[[T['total'],0,0]]):
    a[1]=min(max(a[1],a[0]+max(1.0,sum(map(len,a[2]))/20)),b[0]-.04)
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
open(A+'subtitles.srt','w',encoding='utf-8').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n"+'\n'.join(l)+'\n' for i,(a,b,l) in enumerate(S)))
cps=[sum(map(len,l))/(b-a) for a,b,l in S]; print(len(S),'subtitles, longest line',max(len(x) for _,_,l in S for x in l),'max chars/s %.0f'%max(cps),'shortest %.2f s'%min(b-a for a,b,_ in S))
