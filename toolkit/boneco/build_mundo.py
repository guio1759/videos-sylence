"""voz/c*.wav -> /home/claude/nm/<video>/narr.wav + src/dados.json (segs, words, total). Cada bloco é transcrito isolado."""
import sys,os,json,re,subprocess,difflib,unicodedata,numpy as np,soundfile as sf
H=os.path.abspath(sys.argv[1]); sys.path[:0]=[H,'/home/claude/videos-sylence/toolkit/shorts_v3']; from voz import squeeze
sys.modules.pop('scripts',None); import scripts as Q; SR=44100; D='/home/claude/nm/'+os.path.basename(H); os.makedirs(D,exist_ok=True); TEMPO=getattr(Q,'TEMPO',[1.12,1.09,1.08,1.06]); GAP=getattr(Q,'GAP',[.45,.5,1.9,.3]); KEEP=[(.38,.32),(.6,.55),(.7,.65),(.4,.35)]
def sub(s):
    for p in Q.NUM: s=s.replace(*p)
    return s
CH=[[sub(s) for s in c] for c in Q.CH]
from faster_whisper import WhisperModel
MD=WhisperModel('small',device='cpu',compute_type='int8'); n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode())
parts=[];T=0;words=[];segs=[];b=0
for i,c in enumerate(CH):
    a,_=sf.read(f'{H}/voz/c{i}.wav',dtype='float32'); a=squeeze(a,maxgap=KEEP[i][0],keep=KEEP[i][1]); sf.write('/tmp/s.wav',a,24000)
    subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/s.wav -af 'atempo={TEMPO[i]},highpass=f=75,equalizer=f=3000:t=q:w=1.2:g=2,equalizer=f=160:t=q:w=1:g=1.5,acompressor=threshold=-18dB:ratio=3:attack=5:release=80' -ar {SR} /tmp/c.wav && ffmpeg -loglevel error -y -i /tmp/c.wav -ar 16000 -ac 1 /tmp/n.wav",shell=True,check=True)
    y,_=sf.read('/tmp/c.wav',dtype='float32'); x,_=sf.read('/tmp/n.wav',dtype='float32'); x=np.r_[np.zeros(4800,np.float32),x]
    W=[(w.word.strip(),w.start-.3,w.end-.3) for s in MD.transcribe(x,language='pt',word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]; print(i,round(len(y)/SR,1),' '.join(w[0] for w in W))
    raw=[(r,k) for k,s in enumerate(c) for r in s.split()]; t=[None]*len(raw); e=[None]*len(raw)
    for op,a1,b1,c1,f1 in difflib.SequenceMatcher(None,[n(r) for r,_ in raw],[n(w[0]) for w in W],autojunk=False).get_opcodes():
        if op=='equal' or (op=='replace' and b1-a1==f1-c1):
            for q in range(b1-a1): t[a1+q]=max(0,W[c1+q][1]); e[a1+q]=W[c1+q][2]
    print('  sem tempo:',[raw[k][0] for k in range(len(raw)) if t[k] is None]); t[0]=t[0] or 0.; k=0
    while k<len(t):
        if t[k] is None:
            q=k
            while q<len(t) and t[q] is None: q+=1
            A=t[k-1]; B=t[q] if q<len(t) else len(y)/SR-.3
            for z in range(k,q): t[z]=A+(B-A)*(z-k+1)/(q-k+1)
            k=q
        else: k+=1
    for j in range(1,len(c)):
        k0=next(k for k in range(len(raw)) if raw[k][1]==j)
        if k0+1<len(raw) and raw[k0+1][1]==j and t[k0+1]-t[k0]>.45: t[k0]=t[k0+1]-.15
    for j in range(len(c)):
        q=[k for k in range(len(raw)) if raw[k][1]==j]
        for k in q: words.append({'w':raw[k][0],'t0':round(t[k]+T,3),'s':b+j,'raw':raw[k][0]})
        segs.append([round(t[q[0]]+T,3),round((e[q[-1]] or t[q[-1]]+.4)+T,3)])
    parts+=[y,np.zeros(int(GAP[i]*SR),np.float32)]; T+=len(y)/SR+GAP[i]; b+=len(c)
segs[0][0]=0.; sf.write(D+'/narr.wav',np.concatenate(parts),SR,subtype='PCM_16'); json.dump({'segs':segs,'words':words,'total':round(T-GAP[-1],2)},open(H+'/src/dados.json','w'),ensure_ascii=False)
print(round(T,2)); M=sum(CH,[]); [print(i,segs[i],M[i][:80]) for i in range(len(segs))]
