"""Objective ear: ASR (faster-whisper small.en), character forced alignment (wav2vec2 CTC, 20 ms), phoneme timing (CMUdict/g2p) and visemes."""
import numpy as np, soundfile as sf, json, re, functools
from scipy.signal import resample_poly
MD='/home/claude/work/models/'
def load16(f):
    x,sr=sf.read(f) if isinstance(f,str) else f; x=x if x.ndim==1 else x.mean(1)
    from math import gcd; g=gcd(sr,16000); return resample_poly(x,16000//g,sr//g).astype(np.float32)
@functools.lru_cache(None)
def wm():
    from faster_whisper import WhisperModel; return WhisperModel(MD+'fws',device='cpu',compute_type='int8',cpu_threads=2)
HOM={'than':'then','aport':'a port','apport':'a port','astarboard':'a starboard','ok':'okay','ohh':'oh','pajamas':'pyjamas','harbor':'harbour','recognizes':'recognises','sundowner':'sundowner','gray':'grey','navy\'s':'navy','dad\'s':'dad','titanics':"titanic's",'knee':'knee'}
U='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); X='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n):
    n=int(n)
    if n<20: return U[n]
    if n<100: return X[n//10]+(' '+U[n%10] if n%10 else '')
    if n<1000: return ('a' if n<200 else U[n//100])+' hundred'+(' and '+num(n%100) if n%100 else '')
    if n==1000: return 'a thousand'
    if n<10000: return num(n//100)+(' '+num(n%100) if n%100 else ' hundred')
    return str(n)
def norm(s):
    s=s.lower().replace('’',"'"); s=re.sub(r'(?<=\d),(?=\d{3})','',s); s=re.sub(r'£(\d+)',r'\1 pounds',s); s=re.sub(r'\b1st\b','first',s); s=re.sub(r'\d+',lambda m:' '+num(m[0])+' ',s)
    s=re.sub(r'\bone hundred\b','a hundred',s); s=re.sub(r"\bl(?:igh?t|yt|ite)[ -]?h?(?:o|a)l+(?:er|ar|or|a)('s)?\b",r'lightoller\1',s); s=re.sub(r'\bhard ?a ?port','hard a port',s.replace('hard-a-','hard a ')); s=re.sub(r'\bsun downer','sundowner',s); s=re.sub(r"[^a-z0-9' ]",' ',s); return ' '.join(HOM.get(w,w) for w in s.split()).split()
def asr(f):
    s,_=wm().transcribe(load16(f),beam_size=2,language='en',condition_on_previous_text=False); s=list(s); return ' '.join(x.text.strip() for x in s), (np.mean([x.avg_logprob for x in s]) if s else -9)
def wer(a,b):
    a,b=norm(a),norm(b); d=np.zeros((len(a)+1,len(b)+1)); d[:,0]=range(len(a)+1); d[0]=range(len(b)+1)
    for i in range(1,len(a)+1):
        for j in range(1,len(b)+1): d[i,j]=min(d[i-1,j]+1,d[i,j-1]+1,d[i-1,j-1]+(a[i-1]!=b[j-1]))
    return d[-1,-1]/max(1,len(a))
@functools.lru_cache(None)
def ctc():
    import onnxruntime as ort; o=ort.SessionOptions(); o.intra_op_num_threads=2
    return ort.InferenceSession(MD+'w2v/onnx/model_quantized.onnx',o), json.load(open(MD+'w2v/vocab.json'))
def words_of(t):
    t=re.sub(r'\[[^\]]*\]',' ',t); return [w for w in re.findall(r"[A-Za-zñÑ'’\-]+",t) if re.search('[A-Za-z]',w)]
def align(f,text):
    """returns [(word,t0,t1,[(char,t0,t1)..],score)]"""
    x=load16(f); x=np.concatenate([np.zeros(3200,np.float32),x,np.zeros(3200,np.float32)]); x=(x-x.mean())/(x.std()+1e-7); s,V=ctc()
    e=s.run(None,{s.get_inputs()[0].name:x[None]})[0][0]; e=e-np.logaddexp.reduce(e,1,keepdims=True); W=words_of(text)
    tk=[];own=[]
    for i,w in enumerate(W):
        if i: tk.append(V['|']);own.append(-1)
        for c in w.upper().replace('Ñ','N').replace('’',"'").replace('-',''): tk.append(V[c]);own.append(i)
    T,N=len(e),len(tk); B=V['<pad>']; D=np.full((T+1,2*N+1),-1e9); bk=np.zeros((T+1,2*N+1),np.int32); D[0,0]=0
    lab=[B if k%2==0 else tk[k//2] for k in range(2*N+1)]
    for t in range(T):
        for k in range(max(0,2*N+1-2*(T-t)-2),min(2*N+1,2*t+2)):
            o=[(D[t,k],k)]
            if k: o.append((D[t,k-1],k-1))
            if k>1 and k%2 and lab[k]!=lab[k-2]: o.append((D[t,k-2],k-2))
            b=max(o); D[t+1,k]=b[0]+e[t,lab[k]]; bk[t+1,k]=b[1]
    k=2*N if D[T,2*N]>=D[T,2*N-1] else 2*N-1; path=[]
    for t in range(T,0,-1): path.append(k); k=bk[t,k]
    path=path[::-1]; out=[]
    for i,w in enumerate(W):
        ch=[];sc=[]
        for j in range(N):
            if own[j]!=i: continue
            fr=[t for t,k in enumerate(path) if k==2*j+1]; ch.append((fr[0]*.02-.2,fr[-1]*.02+.02-.2)); sc+=[e[t,tk[j]] for t in fr]
        out.append((w,ch[0][0],ch[-1][1],ch,float(np.mean(sc))))
    return out
@functools.lru_cache(None)
def cmu():
    import cmudict; return cmudict.dict()
EXTRA={'aport':'AH0 P AO1 R T','astarboard':'AH0 S T AA1 R B ER0 D','a-port':'AH0 P AO1 R T','a-starboard':'AH0 S T AA1 R B ER0 D',"titanic's":'T AY0 T AE1 N IH0 K S','upturned':'AH2 P T ER1 N D','lightoller':'L AY1 T AA2 L ER0','sundowner':'S AH1 N D AW2 N ER0','ramsgate':'R AE1 M Z G EY2 T','dunkirk':'D AH0 N K ER1 K','pyjamas':'P AH0 JH AA1 M AH0 Z','harbour':'HH AA1 R B ER0','recognises':'R EH1 K AH0 G N AY2 Z IH0 Z','inupiat':'IH0 N Y UW1 P IY0 AE0 T','wrangel':'R AE1 NG G AH0 L','galle':'G AE1 L IY0','maurer':'M AW1 R ER0','noice':'N OY1 S','blackjack':'B L AE1 K JH AE2 K',"crawford":'K R AO1 F ER0 D','beaded':'B IY1 D IH0 D','rang':'R AE1 NG','maur':'M AW1 R','seagull':'S IY1 G AH2 L'}
def phones(w):
    k=w.lower().replace('ñ','n').replace('’',"'")
    if k in EXTRA: return EXTRA[k].split()
    p=cmu().get(k) or cmu().get(k.replace("'",''))
    if p: return p[0]
    try:
        from g2p_en import G2p; return [q for q in G2p()(k) if q.strip()]
    except Exception: return ['AH1']
# ARPA -> runtime viseme (AA EE OO MM FV L + aliases understood by char.js) and strength
VIS={'AA':('AA',1),'AE':('AA',.85),'AH':('A',.6),'AO':('O',.9),'AW':('AA',.95),'AY':('AA',.9),'EH':('E',.75),'ER':('R',.55),'EY':('EE',.8),'IH':('I',.55),'IY':('EE',.9),'OW':('OO',.8),'OY':('OO',.85),'UH':('U',.6),'UW':('OO',.95),
 'M':('MM',1),'B':('MM',1),'P':('MM',1),'F':('FV',.9),'V':('FV',.85),'L':('L',.8),'TH':('TH',.7),'DH':('TH',.55),'R':('R',.5),'W':('OO',.8),'Y':('EE',.5),'S':('S',.45),'Z':('S',.45),'SH':('OO',.45),'ZH':('OO',.45),'CH':('OO',.45),'JH':('OO',.45),'T':('T',.35),'D':('T',.35),'N':('T',.35),'K':('K',.3),'G':('K',.3),'NG':('K',.3),'HH':('A',.3)}
DUR={'v':1.5,'c':.8}
def visemes(al,energy=1.0,end=None):
    """phoneme keys from the CTC letters; vowels win over weak consonants when keys crowd (<75 ms). lips closed at pauses."""
    K=[]
    for n,(w,a,b,ch,_) in enumerate(al):
        ph=[p.rstrip('012') for p in phones(w)]; st=['1' in p or '2' in p for p in phones(w)]
        nx=al[n+1][1] if n+1<len(al) else (end if end else b+.12); bb=min(max(b,a+.05*len(ph)),nx+.0) if nx-a>.05 else b
        bb=min(nx,max(b,b+.04)); d=np.array([1.6 if p[0] in 'AEIOU' else .8 for p in ph]); 
        # map cumulative phoneme time through the letter timing so that long vowels stay long
        cu=np.concatenate([[0],np.cumsum(d)])/d.sum(); L=len(ch); xs=np.concatenate([[0],(np.arange(L)+.5)/L,[1]]); ys=np.concatenate([[a],[ (c[0]+c[1])/2 for c in ch],[bb]]); ys=np.maximum.accumulate(ys)
        for i,p in enumerate(ph):
            t0=float(np.interp(cu[i],xs,ys)); v,g=VIS.get(p,('A',.4)); K.append([t0,v,g*(1.0 if st[i] or p[0] not in 'AEIOU' else .75)*energy,3 if p in('M','B','P','F','V') else 2 if p[0] in 'AEIOU' else 1])
        if nx-b>.16: K.append([b+.05,'X',0,4])
    if al: K.append([al[-1][2]+.06,'X',0,4])
    K.sort(key=lambda z:z[0]); out=[]
    for k in K:
        if out and k[0]-out[-1][0]<.075:
            if k[3]>out[-1][3]: out[-1]=[out[-1][0] if k[3]<4 else k[0],k[1],k[2],k[3]]
            continue
        out.append(k)
    return [dict(t=round(max(0,k[0]),3),viseme=k[1],weight=round(min(1,k[2]),2)) for k in out]
