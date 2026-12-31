import sys,json,os,concurrent.futures as cf; sys.path[:0]=['/home/claude/filme/audio','/home/claude/filme/audio/shorts']
import importlib.util as iu; sp=iu.spec_from_file_location('ftakes','/home/claude/filme/audio/takes.py'); T=iu.module_from_spec(sp); sp.loader.exec_module(T)
from tts import say; from script import S
P='/home/claude/filme/audio/shorts/pick.json'; PK=json.load(open(P)) if os.path.exists(P) else {}
for s in (sys.argv[1:] or S):
    for i,q in enumerate(S[s]['items']):
        if q['k']!='n': continue
        L=q['L']
        with cf.ThreadPoolExecutor(3) as ex: list(ex.map(lambda a:say(*a),T.jobs(L)))
        J=sorted(T.jobs(L),key=lambda j:T.cost(say(*j),L,False)); rk=[]
        for z in(0,3,6): 
            rk+=[(float(T.cost(say(*j),L)),say(*j),j[0],j[2]) for j in J[z:z+3]]
            if any(T.FE[r[1]]['wer']==0 for r in rk): break
        rk.sort(key=lambda r:r[0]); PK[f'{s}.{i}']=[dict(file=x,text=t,rate=r,cost=round(c,2),**{k:T.FE[x][k] for k in('f0','rng','wps','sp','asr','wer','lp','worst')}) for c,x,t,r in rk]; g=PK[f'{s}.{i}'][0]
        print(f"{s}.{i} {g['cost']:.1f} rate {g['rate']} {g['sp']:.2f}s wps {g['wps']:.2f} f0 {g['f0']:.0f} wer {g['wer']:.2f} | {g['asr']}",flush=True); json.dump(PK,open(P,'w'),indent=1,ensure_ascii=False)
    json.dump(T.FE,open(T.P,'w'))
