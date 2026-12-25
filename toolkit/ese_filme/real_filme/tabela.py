import json,numpy as np
R='''Fluminense x Mirassol; Vasco x Corinthians; Palmeiras x Fortaleza; São Paulo x Bahia; Novorizontino x Coritiba; Atlético-MG x Juventude; Grêmio x Red Bull Bragantino; Athletico-PR x Santos; Vitória x Cruzeiro; Vila Nova x Flamengo
Flamengo x Athletico-PR; Red Bull Bragantino x Vitória; Corinthians x Fluminense; Santos x Atlético-MG; Mirassol x Grêmio; Cruzeiro x Palmeiras; Juventude x São Paulo; Coritiba x Vasco; Bahia x Novorizontino; Fortaleza x Vila Nova
Fluminense x Bahia; Red Bull Bragantino x Mirassol; Palmeiras x Vasco; São Paulo x Cruzeiro; Novorizontino x Santos; Atlético-MG x Corinthians; Grêmio x Flamengo; Athletico-PR x Juventude; Vitória x Vila Nova; Fortaleza x Coritiba
Flamengo x Fortaleza; Vasco x Novorizontino; Corinthians x Red Bull Bragantino; Santos x Vitória; Mirassol x São Paulo; Cruzeiro x Fluminense; Juventude x Palmeiras; Coritiba x Grêmio; Bahia x Atlético-MG; Vila Nova x Athletico-PR
Fluminense x Grêmio; Vasco x Flamengo; Palmeiras x Mirassol; São Paulo x Corinthians; Novorizontino x Red Bull Bragantino; Atlético-MG x Cruzeiro; Juventude x Vila Nova; Athletico-PR x Coritiba; Bahia x Vitória; Fortaleza x Santos
Flamengo x Juventude; Red Bull Bragantino x Coritiba; Corinthians x Novorizontino; Santos x Palmeiras; Mirassol x Fortaleza; Cruzeiro x Bahia; Grêmio x Atlético-MG; Athletico-PR x Fluminense; Vitória x São Paulo; Vila Nova x Vasco
Fluminense x Vila Nova; Vasco x Athletico-PR; Palmeiras x Flamengo; São Paulo x Grêmio; Novorizontino x Vitória; Atlético-MG x Red Bull Bragantino; Juventude x Cruzeiro; Coritiba x Mirassol; Bahia x Santos; Fortaleza x Corinthians
Fluminense x Atlético-MG; Red Bull Bragantino x São Paulo; Corinthians x Coritiba; Santos x Flamengo; Mirassol x Bahia; Cruzeiro x Vasco; Grêmio x Fortaleza; Athletico-PR x Novorizontino; Vitória x Juventude; Vila Nova x Palmeiras
Flamengo x Cruzeiro; Vasco x Grêmio; Palmeiras x Athletico-PR; Santos x São Paulo; Novorizontino x Mirassol; Atlético-MG x Vitória; Juventude x Fluminense; Coritiba x Vila Nova; Bahia x Corinthians; Fortaleza x Red Bull Bragantino
Fluminense x Flamengo; Red Bull Bragantino x Juventude; Palmeiras x Corinthians; São Paulo x Novorizontino; Mirassol x Cruzeiro; Atlético-MG x Coritiba; Grêmio x Santos; Athletico-PR x Fortaleza; Vitória x Vasco; Vila Nova x Bahia
Flamengo x Vitória; Vasco x Atlético-MG; Corinthians x Vila Nova; Santos x Mirassol; Novorizontino x Palmeiras; Cruzeiro x Athletico-PR; Juventude x Grêmio; Coritiba x São Paulo; Bahia x Red Bull Bragantino; Fortaleza x Fluminense
Fluminense x Santos; Red Bull Bragantino x Cruzeiro; Corinthians x Juventude; São Paulo x Vasco; Mirassol x Flamengo; Atlético-MG x Vila Nova; Grêmio x Athletico-PR; Coritiba x Bahia; Vitória x Palmeiras; Fortaleza x Novorizontino
Flamengo x Corinthians; Vasco x Red Bull Bragantino; Palmeiras x Atlético-MG; Santos x Coritiba; Novorizontino x Fluminense; Cruzeiro x Grêmio; Juventude x Mirassol; Athletico-PR x Vitória; Bahia x Fortaleza; Vila Nova x São Paulo
Fluminense x Vasco; Red Bull Bragantino x Palmeiras; Corinthians x Santos; São Paulo x Athletico-PR; Novorizontino x Vila Nova; Atlético-MG x Mirassol; Grêmio x Vitória; Coritiba x Cruzeiro; Bahia x Flamengo; Fortaleza x Juventude
Flamengo x Novorizontino; Vasco x Bahia; Palmeiras x São Paulo; Santos x Red Bull Bragantino; Mirassol x Corinthians; Cruzeiro x Fortaleza; Juventude x Coritiba; Athletico-PR x Atlético-MG; Vitória x Fluminense; Vila Nova x Grêmio
Fluminense x Palmeiras; Red Bull Bragantino x Vila Nova; Corinthians x Cruzeiro; Santos x Juventude; Mirassol x Vasco; Atlético-MG x São Paulo; Grêmio x Novorizontino; Coritiba x Flamengo; Bahia x Athletico-PR; Fortaleza x Vitória
Flamengo x Red Bull Bragantino; Vasco x Fortaleza; Palmeiras x Grêmio; São Paulo x Fluminense; Novorizontino x Atlético-MG; Cruzeiro x Santos; Juventude x Bahia; Athletico-PR x Corinthians; Vitória x Coritiba; Vila Nova x Mirassol
Flamengo x São Paulo; Red Bull Bragantino x Fluminense; Corinthians x Vitória; Santos x Vila Nova; Mirassol x Athletico-PR; Cruzeiro x Novorizontino; Juventude x Vasco; Coritiba x Palmeiras; Bahia x Grêmio; Fortaleza x Atlético-MG
Fluminense x Coritiba; Vasco x Santos; Palmeiras x Bahia; São Paulo x Fortaleza; Novorizontino x Juventude; Atlético-MG x Flamengo; Grêmio x Corinthians; Athletico-PR x Red Bull Bragantino; Vitória x Mirassol; Vila Nova x Cruzeiro'''
N={"Flamengo":"FLA","Palmeiras":"PAL","Cruzeiro":"CRU","Fluminense":"FLU","Bahia":"BAH","Athletico-PR":"CAP","Santos":"SAN","Red Bull Bragantino":"RBB","Vasco":"VAS","Atlético-MG":"CAM","São Paulo":"SAO","Corinthians":"COR","Coritiba":"CFC","Vitória":"VIT","Mirassol":"MIR","Grêmio":"GRE","Juventude":"JUV","Fortaleza":"FOR","Novorizontino":"NOV","Vila Nova":"RMA"}
RD=[[tuple(N[x.strip()] for x in j.split(' x ')) for j in l.split(';')] for l in R.split('\n')]
assert len(RD)==19 and all(len({t for g in r for t in g})==20 for r in RD)
assert len({frozenset(g) for r in RD for g in r})==190
RD+= [[(b,a) for a,b in r] for r in RD]
C=json.load(open('clubes.json'));z=np.load('sim.npz');s=5887;gh=z['gh'][s];ga=z['ga'][s];I={c:i for i,c in enumerate(C)}
T={c:[0,0,0,0,0,0] for c in C} # P V GP GC J
TAB=[];JG=[]
for r in RD:
  jr=[]
  for a,b in r:
    x,y=int(gh[I[a],I[b]]),int(ga[I[a],I[b]]);jr.append([a,x,y,b])
    for c,g,k in((a,x,y),(b,y,x)): t=T[c];t[0]+=3*(g>k)+(g==k);t[1]+=g>k;t[2]+=g;t[3]+=k;t[4]+=1
  JG.append(jr);TAB.append([[c,t[0],t[1],t[2]-t[3],t[2]] for c,t in sorted(T.items(),key=lambda q:(-q[1][0],-q[1][1],-(q[1][2]-q[1][3]),-q[1][2]))])
json.dump({'tab':TAB,'jogos':JG},open('temp.json','w'))
if __name__=='__main__':
  for i,t in enumerate(TAB,1):
    p=[x[0] for x in t].index('RMA')+1; m=[j for j in JG[i-1] if 'RMA' in(j[0],j[3])][0]
    print(i,m,'RMA',p,'pts',t[p-1][1],'| top',[(x[0],x[1]) for x in t[:6]])
  print(TAB[-1]); print(int(z['P'][s][I['PAL']]))
  for q in (37,38): print(q,JG[q-1])
  for c in('PAL','FLA','SAN'): print(c,[('C' if j[0]==c else 'F',j[3] if j[0]==c else j[0],j[1] if j[0]==c else j[2],j[2] if j[0]==c else j[1]) for r in JG for j in r if c in(j[0],j[3])])
