import sys,json;sys.path.insert(0,'/home/claude/w4');sys.path.insert(0,'/home/claude/videos-sylence/shorts_src/sab26_mundo4_v3')
from extra import *
sys.modules.pop('scripts',None);sys.path.insert(0,'/home/claude/videos-sylence/shorts_src/sab26_mundo4_v3'); from scripts import MUNDO
S=Short('/home/claude/mundo6/m',[(s,1,0) for s in MUNDO],[],'x','dark','x',0)
out=[];w=[dict(w=c['w'],t0=float(c['t0'])) for c in S.caps]; seg=[]
i=0
for k,s in enumerate(MUNDO):
    for _ in s.split():
        if i<len(w): w[i]['s']=k; w[i]['raw']=_; i+=1
print(len(w),i)
json.dump({'segs':[list(map(float,x)) for x in S.segs],'words':w,'total':float(S.segs[-1][1])},open('/home/claude/m6/js/src/dados.json','w'),ensure_ascii=False)
print([ (x['w'],x['raw']) for x in w if norm(x['w'])!=norm(x['raw'])][:5])
