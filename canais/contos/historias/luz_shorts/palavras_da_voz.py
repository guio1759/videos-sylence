import json,re,numpy as np,soundfile as sf,sys,librosa,difflib,unicodedata
sys.path.insert(0,'/home/claude/c2')
import importlib.util
sp=importlib.util.spec_from_file_location('SS','/home/claude/c2/sscript.py');S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
clean=lambda s:re.sub(r"\s+"," ",re.sub(r"\[[^\]]*\]","",s)).strip()
norm=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode())
O={}
for n in range(2,9):
    x,sr=sf.read(f'/tmp/v1/sep/htdemucs/s{n}/vocals.wav',dtype='float32');x=x.mean(1);y=librosa.resample(x,orig_sr=sr,target_sr=16000)
    T=[clean(t) if isinstance(t,str) else 'Eu pedi... e ali estava ela.' for t in S.SH[n]['b']]+[clean(S.END)]
    W=[(w.word.strip(),w.start,w.end) for s in m.transcribe(y,language='pt',word_timestamps=True,initial_prompt=' '.join(T)[:800])[0] for w in s.words]
    sw=[];ow=[]
    for i,t in enumerate(T):
        for w in t.split():sw.append(w);ow.append(i)
    A=[norm(w) for w in sw];B=[norm(w[0]) for w in W];tm=[None]*len(sw)
    for b in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for i in range(b.size):tm[b.a+i]=(W[b.b+i][1],W[b.b+i][2])
    mis=[sw[i] for i in range(len(sw)) if not tm[i]]
    for i in range(len(sw)):
        if not tm[i]:
            p=next((tm[j][1] for j in range(i-1,-1,-1) if tm[j]),0);q=next((tm[j][0] for j in range(i+1,len(sw)) if tm[j]),p+.4);tm[i]=(p,max(p+.1,q))
    O[n]=[dict(w=sw[i],t0=float(tm[i][0]),t1=float(tm[i][1]),b=ow[i]) for i in range(len(sw))]
    e=np.sqrt(np.convolve(x**2,np.ones(2205)/2205,'same'));act=np.zeros(len(x),bool)
    for a,b in tm:act[int(max(0,a-.12)*sr):int((b+.2)*sr)]=1
    d=lambda q:20*np.log10(np.sqrt((x[q]**2).mean())+1e-7)
    st=[next(w['t0'] for w in O[n] if w['b']==i) for i in range(len(T))]
    print(n,'dur',round(len(x)/sr,1),'voz',round(d(act),1),'dB; pausas',round(d(~act),1),'dB','sem alinhar',mis,'inicio',[round(q,1) for q in st],flush=True)
json.dump(O,open('/tmp/v1/words.json','w'))
