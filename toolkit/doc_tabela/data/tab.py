import json
from collections import defaultdict
d=json.load(open('/home/claude/doc/data/bsa2026.json'))
ms=[m for m in d['matches']]
TEAMS=sorted({m['homeTeam']['shortName'] for m in ms})
def table(upto, key='matchday'):
    s={t:dict(P=0,J=0,V=0,E=0,D=0,GP=0,GC=0) for t in TEAMS}
    for m in ms:
        if m['matchday']>upto: continue
        h,a=m['homeTeam']['shortName'],m['awayTeam']['shortName']; gh,ga=m['score']['fullTime']['home'],m['score']['fullTime']['away']
        for t,gf,gc in ((h,gh,ga),(a,ga,gh)):
            x=s[t]; x['J']+=1; x['GP']+=gf; x['GC']+=gc
            if gf>gc: x['V']+=1; x['P']+=3
            elif gf==gc: x['E']+=1; x['P']+=1
            else: x['D']+=1
    return sorted(s.items(), key=lambda kv:(-kv[1]['P'],-kv[1]['V'],-(kv[1]['GP']-kv[1]['GC']),-kv[1]['GP'],kv[0]))
if __name__=='__main__':
    out={}
    for r in range(1,39):
        tb=table(r); out[r]=[(t,x['P'],x['J'],x['V'],x['GP']-x['GC']) for t,x in tb]
        print(r, ' | '.join(f"{i+1}.{t[:10]} {x['P']}({x['J']})" for i,(t,x) in enumerate(tb)))
    json.dump(out,open('rounds.json','w'),ensure_ascii=False)
