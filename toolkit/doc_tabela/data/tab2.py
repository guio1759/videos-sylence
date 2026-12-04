import json, statistics
from tab import ms, TEAMS
from datetime import datetime, timedelta
def snap(cut):
    s={t:dict(P=0,J=0,V=0,GP=0,GC=0) for t in TEAMS}
    for m in ms:
        if m['utcDate']>cut: continue
        h,a=m['homeTeam']['shortName'],m['awayTeam']['shortName']; gh,ga=m['score']['fullTime']['home'],m['score']['fullTime']['away']
        for t,gf,gc in ((h,gh,ga),(a,ga,gh)):
            x=s[t]; x['J']+=1; x['GP']+=gf; x['GC']+=gc
            if gf>gc: x['V']+=1; x['P']+=3
            elif gf==gc: x['P']+=1
    return sorted(s.items(), key=lambda kv:(-kv[1]['P'],-kv[1]['V'],-(kv[1]['GP']-kv[1]['GC']),-kv[1]['GP'],kv[0]))
cuts={}
for r in range(1,39):
    ds=sorted(m['utcDate'] for m in ms if m['matchday']==r)
    # cutoff: end of the main block (the 7th earliest date + 4 days window)
    base=datetime.fromisoformat(ds[len(ds)//2][:19]); 
    blk=[d for d in ds if abs((datetime.fromisoformat(d[:19])-base).days)<=3]
    cuts[r]=max(blk)
out={}
for r in range(1,39):
    tb=snap(cuts[r]); out[r]={'cut':cuts[r][:10],'t':[(t,x['P'],x['J'],x['V'],x['GP']-x['GC']) for t,x in tb]}
    print(r,cuts[r][:10],' | '.join(f"{i+1}.{t[:9]} {x['P']}({x['J']})" for i,(t,x) in enumerate(tb[:3]))+' ... '+' | '.join(f"{i+17}.{t[:9]} {x['P']}({x['J']})" for i,(t,x) in enumerate(tb[16:])))
json.dump(out,open('rounds2.json','w'),ensure_ascii=False)
