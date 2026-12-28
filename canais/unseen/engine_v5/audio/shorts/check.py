import json
O='/home/claude/filme/audio/shorts/'; L=json.load(open(O+'shot_limits.json'))
for k in range(1,7):
    d=json.load(open(O+f's{k}.json')); Z=d['segments']; assert all(abs(a['t1']-b['t0'])<.002 for a,b in zip(Z,Z[1:])) and Z[0]['t0']==0 and abs(Z[-1]['t1']-d['total'])<.002; lip=[]
    for z in Z:
        if z['in'] is not None: assert z['in']>=L[z['shot']][0]-.001 and z['out']<=L[z['shot']][1]+.001,(k,z,L[z['shot']])
    for l in d['lines']:
        if l['lipsync']: lip+=[f"{z['shot']} {1000*((z['in']-z['t0'])-(l['film']-l['t0'])):.0f} ms" for z in Z if z['in'] is not None and z['t0']<l['t1'] and z['t1']>l['t0']+.05]
    print(f"s{k} ok, {d['total']} s, end line {d['lines'][-1]['t0']}-{d['lines'][-1]['t1']}, lip offset {lip}"); print('   ',' | '.join(c['text'] for c in d['captions']))
    print('   ',' '.join(f"{z['shot']}[{z['in']}-{z['out']}]@{z['t0']}" for z in Z))
