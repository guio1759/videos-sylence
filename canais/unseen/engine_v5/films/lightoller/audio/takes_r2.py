import sys,json,concurrent.futures as cf; sys.path[:0]=['/home/claude/filme/audio']
import takes as T; from tts import say; from lines_r2 import R2
P='/home/claude/filme/audio/pick_r2.json'; PK=json.load(open(P)) if __import__('os').path.exists(P) else {}; R2={k:v for k,v in R2.items() if not sys.argv[1:] or k in sys.argv[1:]}
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda a:say(*a),[j for L in R2.values() for j in T.jobs(L)]))
for k,L in R2.items():
    J=sorted(T.jobs(L),key=lambda j:T.cost(say(*j),L,False))[:12 if 'duck' not in L['variants'][0] else 40]
    rk=sorted((float(T.cost(say(*j),L)),say(*j),j[0],j[2]) for j in J); ok=sum(T.FE[r[1]]['wer']==0 for r in rk)
    PK[k]=[dict(file=f,text=t,rate=r,cost=round(c,2),**{z:T.FE[f][z] for z in('f0','rng','wps','sp','asr','lp','wer','worst')}) for c,f,t,r in rk]
    print(k,f'{ok}/{len(rk)} heard right'); [print('   ',round(q['cost'],1),q['rate'],round(q['sp'],2),round(q['f0']),round(q['lp'],2),q['asr']) for q in PK[k][:5]]
    json.dump(PK,open(P,'w'),indent=1,ensure_ascii=False); json.dump(T.FE,open(T.P,'w'))
