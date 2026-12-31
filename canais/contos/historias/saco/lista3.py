import json,math
c=lambda x:math.ceil(x*24-1e-6)
R=[(274.87,286.78),(339.51,341.64),(403.04,405.62),(427.54,430.62),(458.32,461.26),(470.65,476.12),(488.93,494.33)]
with open('pat3.txt','w') as f:
    for a,b in R:
        i,j=c(a),c(b)
        while i<j: k=min(j,i+120); f.write(f'{i} {k}\n'); i=k
with open('sh3.txt','w') as f:
    for s in (2,3,4,5,6,7):
        q=json.load(open(f'short{s}.json'))['q']; o=json.load(open(f'planos_v2/short{s}.json'))['q']; n=len(q)-47
        for a in range(0,n,120):
            b=min(a+120,n)
            if q[a:b]!=o[a:b] or b!=min(a+120,len(o)-47) or any(x-.05<=t<=y+.05 for t in q[a:b] for x,y in R): f.write(f'{s} {a} {b}\n')
