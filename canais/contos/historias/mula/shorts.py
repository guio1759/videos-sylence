# SHORTS — cada um uma história completa, filmada em pé pelo mesmo filme 3D. uso: shorts.py plano | som | legenda
import json,re,sys,subprocess,unicodedata,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/mula'); from roteiro import R; J=json.load(open('/home/claude/mula/tempo.json')); AL=json.load(open('/home/claude/mula/alin.json')); G=J['segs']; TX={a:c for a,b,c in R}; FPS=24; SR=44100
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()); s=lambda k:G[k][0]; e=lambda k:G[k][1]
def w(k,p,n=1):
    for x in J['words'][k]:
        if x[0]==p:
            n-=1
            if n==0: return x[1]
    raise SystemExit(p+' '+k)
# palavras com acento e tempo de filme
PAL=[]
for k in J['words']:
    eco=k.startswith('ECO_'); b=k[4:] if eco else 'i3' if k in('i3a','i3b') else k; tk=[x for x in re.sub(r'\[.*?\]','',TX[b]).split() if nz(x)]; ws=AL[b]['ws']; assert len(tk)==len(ws),k
    if k in('i3a','i3b'): c=[x[0] for x in ws].index('ele'); tk,ws=(tk[:c],ws[:c]) if k=='i3a' else (tk[c:],ws[c:])
    it=iter(J['words'][k]); L=[]
    for t,x in zip(tk,ws): y=next(it) if x[1] is not None else None; L.append([t,y[1] if y else None,y[2] if y else None])
    for i,x in enumerate(L):
        if x[1] is None: a=L[i-1][2] if i else G[k][0]; z=next((y[1] for y in L[i+1:] if y[1] is not None),G[k][1]); x[1]=a; x[2]=max(a+.12,z)
    PAL+=L
NW=json.load(open('/home/claude/mula/voz/n.json')); NS={'N1':(0,12.45),'N2':(13.25,19.9),'N3':(20.15,25.68),'N4':(26.5,31.3),'N5':(31.7,38.1),'N6':(39.4,44.1)}
# clipe: ('F',a,b) filme com som | ('V',a,b,c,d) som do filme a..b com imagem de c..d | ('N',nome,[(c,d,dur)...]) narração nova
S={
1:dict(t='Se Ouvir Cascos de Madrugada… FECHE A BOCA',mus=('Unseen_Horrors',20),c=[('F',0,e('o3')+.2),('F',s('h1')-.05,e('h1')+.1),('F',s('h2')-.05,e('h2')+.1),('F',s('CASCOS')+1.0,s('CASCOS')+4.4),('F',s('h3')-.1,e('h3')+.1),('N','N1',[(308,312.6,5.2),(s('VAI')+.1,s('VAI')+2.5,3.2),(s('z1')+.6,s('z1')+4.4,None)])]),
2:dict(t='Toda Quinta a Mãe Dele Escondia TUDO QUE BRILHA',mus=('Penumbra',0),c=[('V',s('b1')-.05,s('b1')+3.2,s('START')+.3,s('START')+2.4),('F',s('b1')+3.2,e('m2')+.15),('F',s('b3')-.1,e('b3')+.35),('N','N2',[(s('m6')+.1,s('m6')+3.4,3.6),(w('m6','sozinha'),e('m6')+.2,None)])]),
3:dict(t='A Mula Sem Cabeça Parou na Janela… E CHOROU',mus=('Unseen_Horrors',45),c=[('V',s('c1')-.05,w('c1','o')-.25,s('CHORO')+.4,s('CHORO')+1.7),('F',w('c1','o')-.2,e('c5')+.2),('F',s('VAI')+.1,s('VAI')+2.4),('N','N3',[(s('r1')+.1,s('r1')+4.2,None)]),('F',s('d6')-.05,s('ROSA')+.5)]),
4:dict(t='E Se a MULA SEM CABEÇA Fosse a Sua MÃE?',mus=('Apprehension',0),c=[('F',s('CABECA')+.02,s('CABECA')+.95),('F',s('e1')-.1,e('CABECA')-.05),('F',s('g4')-.1,s('MONTA')+4.9),('F',s('m5')-.1,e('h5')+.1),('F',s('h6')-.1,e('h6')+.1),('F',s('h8')-.1,e('h8')+.15),('N','N4',[(s('FITA')+.35,s('FITA')+1.65,1.9),(w('a3','a',3)+.6,w('a3','a',3)+3.0,None)])]),
5:dict(t='Só Tem UM JEITO de Parar a Mula Sem Cabeça',mus=('Night_of_Chaos',40),c=[('N','N5',[(s('EMPINA')+.7,s('EMPINA')+3.2,3.0),(s('m6')+.2,s('m6')+3.0,None)]),('F',s('i2')-.05,e('m6')+.15),('F',s('i4')-.1,e('r1')+.1),('F',s('ABRACO')+.2,s('ABRACO')+3.4)]),
6:dict(t='O Padre Mentiu Pra Vila Inteira… E A MALDIÇÃO OUVIU',mus=('Gathering_Darkness',10),c=[('F',s('JUMP2')+.22,s('JUMP2')+1.1),('F',s('p1')-.1,e('p1')+.15),('F',s('j2')-.1,e('j3')+.1),('N','N6',[(s('SINO')+.1,s('SINO')+2.6,None)]),('F',s('FREIO')+.1,s('FREIO')+2.3),('F',s('k2')-.1,e('p4')+.1),('F',s('PORTA'),s('PORTA')+3.3),('F',w('k4','alguem')-.1,s('JUMP2')+1.8)]),
}
FIM=2.0
def linha(i):
    """-> quadros (tempo de filme por quadro), palavras [(txt,t0,t1)], trechos de som"""
    q=[];P=[];A=[];t=0.
    for c in S[i]['c']:
        if c[0] in 'FV':
            a,b=c[1],c[2]; n=round((b-a)*FPS); va,vb=(a,b) if c[0]=='F' else c[3:5]; q+=[va+(k+.5)/n*(vb-va) for k in range(n)]; A.append(('F',a,t,n/FPS)); P+=[(x,t+max(0,p-a),t+min(b,z)-a) for x,p,z in PAL if p>=a-.05 and p<b-.05]; t+=n/FPS
        else:
            a,b=NS[c[1]]; d=b-a; n=round(d*FPS); us=0; fx=[x for x in c[2]]; res=d-sum(x[2] or 0 for x in fx)
            for ca,cb,dd in fx: m=round((dd or res)*FPS); m=min(m,n-us) if (ca,cb,dd)!=fx[-1] else n-us; q+=[ca+(k+.5)/m*(cb-ca) for k in range(m)]; us+=m
            A.append(('N',a,t,n/FPS,fx)); P+=[(x,t+p-a,t+z-a) for x,p,z in NW if a-.1<=p<b]; t+=n/FPS
    nf=round(FIM*FPS); q+=[q[-1]]*nf; return q,P,A,t,t+nf/FPS
if __name__=='__main__':
    for i in S: q,P,A,t,T=linha(i); json.dump(dict(q=[round(x,4) for x in q]),open(f'/home/claude/mula/short{i}.json','w')); print(i,round(T,1),'s',len(q),'quadros |',S[i]['t'],len(S[i]['t']))
