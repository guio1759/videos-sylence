import json
A=json.load(open('alin.json'))
def st(i,ws,t0=None,t1=None):
    d={}
    for w,a,b,k in ws:
        c=[x for x in A[i]['ws'] if x[0]==w]; c[k][1:]=[a,b]
    if t0 is not None: A[i]['t0']=t0
    if t1 is not None: A[i]['t1']=t1
st('a1',[('julho',28.1,28.68,0)],28.1)
st('b1',[('nove',60.12,60.36,0)],60.12)
D='ela 80.77 80.9 achou 80.9 81.14 a 81.14 81.28 corda 81.28 81.6 que 81.6 81.68 fechava 81.68 82.06 o 82.06 82.2 saco 82.2 82.55 e 82.75 82.84 foi 82.84 83.04 puxando 83.04 83.58 devagarinho 84.06 84.88 so 86.06 86.18 que 86.18 86.32 a 86.32 86.4 outra 86.4 86.64 ponta 86.64 87.08 da 87.08 87.14 corda 87.14 87.66 tava 88.04 88.16 amarrada 88.16 88.68 no 88.68 88.8 pulso 88.8 89.26 do 89.26 89.38 velho 89.38 89.78'.split()
D=[[D[i],float(D[i+1]),float(D[i+2])] for i in range(0,len(D),3)]; assert [x[0] for x in D]==[x[0] for x in A['d5']['ws']],[x[0] for x in A['d5']['ws']]; A['d5'].update(ws=D,t0=80.77,t1=89.78)
st('g2',[('a',32.87,32.95,0),('bia',32.95,33.26,0)],32.87); st('b10',[('teo',30.8,31.13,0),('teo',31.67,31.85,1)],30.8)
st('e5',[('o',52.78,52.86,0)],52.78)
for i,x in A.items():
    ws=x['ws']; n=len(ws)
    for k in range(n):
        if ws[k][1] is None:
            j=k
            while j<n and ws[j][1] is None: j+=1
            a=ws[k-1][2] if k else x['t0']; b=ws[j][1] if j<n else x['t1']+.02
            if b-a<.06*(j-k): b=a+.12*(j-k)
            for q in range(k,j): ws[q][1:]=[round(a+(b-a)*(q-k)/(j-k),2),round(a+(b-a)*(q-k+1)/(j-k),2)]
            print(i,ws[k:j])
json.dump(A,open('alinf.json','w'))
