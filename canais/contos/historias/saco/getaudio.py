import json,base64,glob,sys,re
D=glob.glob('/root/.claude/projects/-home-claude-videos-sylence/*/tool-results/')[0]
def ext(k,out):
    p=glob.glob(D+f'*{k}*')[0]; s=open(p).read(); J=json.loads(s); best=None
    def walk(o):
        global B
        if isinstance(o,str):
            if len(o)>100000:
                try: walk(json.loads(o)); return
                except Exception: B=o
        elif isinstance(o,dict):
            for q,v in o.items():
                if q in('cost_usd','balance_after_usd','content_type','contentType','sample_rate','sampleRate'): print(q,v,end=' ')
                walk(v)
        elif isinstance(o,list): [walk(v) for v in o]
    walk(J); b=B.split(',')[-1] if B.startswith('data:') else B; raw=base64.b64decode(b); open(out+'.raw','wb').write(raw); print(raw[:12],len(raw))
for a in sys.argv[1:]: k,o=a.split('='); ext(k,o)
