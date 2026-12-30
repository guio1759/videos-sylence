"""python3 alinha.py <pasta_audio com narr.wav+words.json|segs> <scripts.py> <VAR> <saida.json> — transcreve CADA frase isolada (o whisper não pula a 1ª) e alinha com o roteiro."""
import sys,json,re,difflib,unicodedata,importlib.util,numpy as np,soundfile as sf,subprocess
A,src,var,out=sys.argv[1:5]; s=importlib.util.spec_from_file_location('s',src); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); L=getattr(m,var); NUM=getattr(m,'NUM',[])
segs=json.load(open(A+'/words.json'))['segs'] if len(sys.argv)<6 else json.load(open(sys.argv[5]))
from faster_whisper import WhisperModel
subprocess.run(f'ffmpeg -loglevel error -y -i {A}/narr.wav -ar 16000 -ac 1 {A}/n16.wav',shell=True,check=True); x,_=sf.read(A+'/n16.wav',dtype='float32'); M=WhisperModel('small',device='cpu',compute_type='int8')
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode())
W=[]
for i,(a,b) in enumerate(segs):
    sg,_=M.transcribe(np.r_[np.zeros(3200,np.float32),x[int(a*16000):int((b+.1)*16000)],np.zeros(4800,np.float32)],language='pt',word_timestamps=True,condition_on_previous_text=False)
    H=[(w.word.strip(),a+w.start-.2,a+w.end-.2) for q in sg for w in q.words]; tx=L[i][0]
    for p,q in NUM: tx=tx.replace(p,q)
    T=tx.split(); t=[None]*len(T)
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[n(z) for z in T],[n(h[0]) for h in H],autojunk=False).get_opcodes():
        if op=='equal' or (op=='replace' and i2-i1==j2-j1):
            for q in range(i2-i1): t[i1+q]=max(a,H[j1+q][1])
    miss=[T[k] for k in range(len(T)) if t[k] is None]; t[0]=a if t[0] is None else t[0]; ln=[len(z)+1 for z in T]; k=1
    while k<len(T):
        if t[k] is None:
            e=next((q for q in range(k,len(T)) if t[q] is not None),len(T)); te=t[e] if e<len(T) else b; tot=sum(ln[k-1:e]); c=ln[k-1]
            for q in range(k,e): t[q]=t[k-1]+(te-t[k-1])*c/tot; c+=ln[q]
            k=e
        else: k+=1
    if len(t)>1 and t[1]-t[0]>.6: t[0]=max(a,t[1]-.3)
    for q in range(1,len(t)): t[q]=max(t[q],t[q-1]+.03)
    W+=[{'w':T[q],'raw':T[q],'t0':round(t[q],3),'s':i} for q in range(len(T))]
    print(i,round(a,2),round(b,2),' '.join(h[0] for h in H),'| MISS',miss)
json.dump({'segs':[[round(a,3),round(b,3)] for a,b in segs],'words':W,'total':round(segs[-1][1]+.3,2)},open(out,'w'),ensure_ascii=False)
