# SHORTS — cada um uma história completa, filmada em pé pelo mesmo filme 3D. uso: shorts.py plano | som | legenda
import json,re,sys,subprocess,unicodedata,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/saco'); from roteiro import R; J=json.load(open('/home/claude/saco/tempo.json')); AL=json.load(open('/home/claude/saco/alinf.json')); G=J['segs']; TX={a:c for a,b,c in R}; FPS=24; SR=44100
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
    eco=k.startswith('ECO_'); b=k[4:] if eco else k; tk=[x for x in re.sub(r'\[.*?\]','',TX[b]).split() if nz(x)]; ws=AL[b]['ws']; assert len(tk)==len(ws),k
    it=iter(J['words'][k]); L=[]
    for t,x in zip(tk,ws): y=next(it) if x[1] is not None else None; L.append([t,y[1] if y else None,y[2] if y else None])
    for i,x in enumerate(L):
        if x[1] is None: a=L[i-1][2] if i else G[k][0]; z=next((y[1] for y in L[i+1:] if y[1] is not None),G[k][1]); x[1]=a; x[2]=max(a+.12,z)
    PAL+=L
O=json.load(open('/home/claude/saco/voz/n.json')); NW=[x for o in O for x in o]; _x,_sr=sf.read('/home/claude/saco/voz/n48.wav',dtype='float32')
def lim(j):
    a=O[j][0][1]-.12; b=O[j][-1][2]+.35; pr=O[j-1][-1][2] if j else 0; nx=O[j+1][0][1] if j+1<len(O) else b; a=max(a,pr+.02); b=min(b,nx-.05); q=_x[int(a*_sr):int(b*_sr)]; e_=np.sqrt((q[:len(q)//480*480].reshape(-1,480)**2).mean(1)); on=np.where(e_>.006)[0]; return (a+max(0,on[0]-8)/100,min(b,a+(on[-1]+20)/100))
NS={f'N{j+1}':lim(j) for j in range(len(O))}
NS['N10b']=(83.42,88.80); NS['N12a']=(96.34,98.35); NS['N3a']=(22.44,28.15); NS['N11b']=(93.0,95.55)
# clipe: ('F',a,b) filme com som | ('V',a,b,c,d) som do filme a..b com imagem de c..d | ('N',nome,[(c,d,dur)...]) narração nova
S={
1:dict(t='Ela Deu o Irmão pro HOMEM DO SACO… E Ele Ouviu',mus=('Darkness_Speaks',20),c=[('F',s('GRADE')+.90,s('GRADE')+1.90),('N','N1',[(w('o3','ele',2)-.1,w('o3','ele',2)+2.6,2.8),(s('ARRASTA'),s('ARRASTA')+1.7,1.9),(w('o2','obedece')+.3,e('o2'),None)]),('F',w('b4','abriu')-.05,e('b5')+.25),('F',s('b6')-.0,e('b7')+.2),('F',s('TOC')+.2,e('h2')+.1),('N','N2',[(w('t1','quem')-.6,s('b8')-.2,2.6),(s('SOMBRA')+.35,s('SOMBRA')+1.95,2.6),(w('o3','ele',2)+.5,s('o4')-.25,None)])]),
2:dict(t='Se o Cobertor Estiver RESPIRANDO… NÃO PUXE',mus=('Oppressive_Gloom',10),c=[('F',s('PUXA')+1.0,s('PUXA')+1.9),('N','N3',[(w('b5','pode')-.05,w('b5','eu')-.15,1.9),(w('b5','eu')-.1,e('b5')+.1,1.6),(s('GRITO')+.0,s('GRITO')+1.0,1.6),(s('c3')+.1,s('c3')+3.4,None)]),('F',s('TOC')+.15,e('h1')+.15),('F',s('c4')-.1,w('c6','e')-.25),('F',w('c6','a')-.18,e('c6')+.1),('N','N4',[(s('EXTRA')+.05,s('EXTRA')+2.2,2.7),(s('EXTRA')+2.30,s('EXTRA')+5.30,2.7),(s('b10')-.1,s('b10')+2.2,2.4),(s('MONTINHO')+.1,s('MONTINHO')+1.7,2.3),(s('PUXA')+.25,s('PUXA')+2.2,None)])]),
3:dict(t='Ele Só Apitava Pra Irmã ACHAR ELE',mus=('Lost_Frontier',10),c=[('V',s('APITO3')+.1,s('APITO3')+1.1,w('d4','dez')+.22,w('d4','dez')+.76),('F',s('t0')-.1,e('b1b')+.15),('N','N5',[(s('APITO2')-.1,s('APITO2')+1.5,2.0),(s('b3')-.1,e('b3'),1.6),(w('b5','pode')-.05,w('b5','eu')-.15,1.9),(w('b5','eu')-.1,e('b5')+.1,1.4),(w('c6','a')-.1,w('c6','a',2)-.2,None)]),('F',w('c7','o')-.05,e('c7')+.25),('N','N6',[(s('d2')-.05,w('d2','onde')-.25,None)]),('F',s('d4')-.1,e('b11')+.2),('N','N11b',[(s('ENGOLE')+.2,s('ENGOLE')+3.9,None)]),('F',s('f2')-.1,e('f2')+.08),('F',s('b15')-.1,e('b15')+.1),('N','N7',[(s('ABRACO')-.05,s('ABRACO')+2.4,3.4),(w('g1','achou')-.1,s('m3')-.15,None)])]),
4:dict(t='O Segredo do HOMEM DO SACO: Ele DEU o Próprio Irmão',mus=('Echoes_of_Time',30),c=[('F',s('SOMBRA')+.45,s('SOMBRA')+1.45),('N','N8',[(s('CORDA')+1.2,s('CORDA')+2.9,1.9),(s('d3')+.1,w('d3','e')-.2,None)]),('F',s('b12')-.1,e('h5')+.2),('F',s('d6b')-.1,e('d6b')+.1),('N','N10b',[(s('ENGOLE')+.2,s('ENGOLE')+2.9,2.4),(s('f1')-.1,s('f1')+2.9,None)]),('F',s('f3')-.1,e('f4')+.3)]),
5:dict(t='Se uma Corda For ATRÁS DO SEU PULSO… NÃO CORRA',mus=('Clenched_Teeth',45),c=[('F',s('LEVANTA')+3.3,s('LEVANTA')+4.10),('N','N9',[(s('d7')+.2,w('d7','ele')-.2,3.0),(w('d7','ele'),e('d7')+.1,None)]),('F',s('h6')-.1,w('e2','porque')-.25),('F',s('LEVANTA')+.6,s('LEVANTA')+5.8),('F',w('e3','e')-.1,e('e4')+.2),('F',s('b13')-.1,s('PAROU')+.7),('N','N10',[(w('e5','e')+.6,e('e5')+.1,2.2),(s('ENGOLE')+.2,s('ENGOLE')+3.7,1.9),(s('ENGOLE')+3.95,s('ENGOLE')+5.7,1.6),(s('f1')-.1,s('f1')+2,None)])]),
6:dict(t='Ela Se Livrou do Homem do Saco… E ACORDOU COM A CORDA',mus=('Some_Amount_of_Evil',40),c=[('F',s('FINAL')+2.62,s('FINAL')+3.45),('N','N3a',[(w('b5','pode')-.05,w('b5','eu')-.15,2.0),(w('b5','eu')-.1,e('b5')+.1,1.6),(w('b7','tinha')-.6,e('b7'),None)]),('N','N11',[(s('b14')+.3,s('b14')+3.0,2.6),(s('ENGOLE')+.3,s('ENGOLE')+5.0,None)]),('F',s('g1')-.05,e('g1')+.1),('F',w('g2','mas')-.2,s('FINAL')+3.45),('N','N12',[(w('g5','com')-.05,w('g5','com')+1.2,1.9),(s('ECO2')-.05,s('ECO2')+.85,2.0),(w('g5','no')-.1,w('g5','com')-.2,2.1),(s('FINAL')+1.7,s('FINAL')+3.4,None)])]),
7:dict(t='Se o Apito Parar de Repente… NÃO OLHE PRA TRÁS',mus=('Nerves',15),c=[('F',s('GRADE')+.95,s('GRADE')+1.85),('N','N13',[(w('c6','a',2)-.1,s('c7')-.2,2.6),(s('c7')-.1,w('c7','abafado')-.3,None)]),('F',s('c9')-.1,s('ECO_t0')-.15),('N','N14',[(s('d2'),w('d2','onde')-.25,2.4),(s('h6')-.1,s('h6')+1.3,2.0),(s('d7')+.3,w('d7','ele')-.25,None)]),('N','N9',[(s('d6b')-.05,w('d6b','era')-.3,3.3),(w('b5','eu')-.1,e('b5')+.1,1.5),(s('b11')-.1,e('b11'),None)]),('F',s('e1')-.1,s('COBRA')+1.3),('N','N12a',[(s('d7')+.3,s('d7')+2.2,None)])]),
8:dict(t='O HOMEM DO SACO Existe nos Livros… COM OUTRO NOME',mus=('Moorland',20),c=[('F',s('GRADE')+.90,s('GRADE')+1.90),('F',w('m2','senao')-.1,e('m2')+.15),('N','N15',[(s('d3')+.2,w('d3','e')-.3,1.9),(w('o3','ele',2)+.6,s('o4')-.25,None)]),('N','N16',[(s('d6b')-.05,w('d6b','era')-.3,3.4),(s('o3')+.1,w('o3','ele',2)-.3,3.2),(s('VIRA1'),s('VIRA1')+1.4,None)]),('N','N17',[(s('m1')+.1,w('m1','e')-.2,3.0),(w('m1','e'),s('m2')-.2,2.0),(s('m2'),w('m2','senao')-.2,None)]),('N','N18',[(w('b4','e')-.05,s('b5')-.15,2.2),(w('b5','eu')-.05,e('b5'),1.8),(w('b7','tinha')-.6,e('b7'),2.4),(w('m2','senao')-.1,w('m2','senao')+2.6,3.0),(s('RISO')-.05,s('RISO')+.45,1.4),(s('OLHA')-.05,s('OLHA')+.85,1.3),(s('b13')+.3,s('b13')+2,None)])]),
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
    for i in S: q,P,A,t,T=linha(i); json.dump(dict(q=[round(x,4) for x in q]),open(f'/home/claude/saco/short{i}.json','w')); print(i,round(T,1),'s',[round(c[2]-c[1],1) if c[0]!='N' else c[1] for c in S[i]['c']],len(q),'quadros |',S[i]['t'],len(S[i]['t']))
