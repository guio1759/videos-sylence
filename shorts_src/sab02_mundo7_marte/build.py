"""voz/c*.wav + clipe/*.mp4 -> /home/claude/m7/{narr.wav,clip.wav} + src/dados.json (segs, words, clips{A,B,C:[t0,dur]}, total)"""
import sys,os,json,re,subprocess,difflib,unicodedata,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,'/home/claude/videos-sylence/toolkit/shorts_v3']; from voz import squeeze
sys.modules.pop('scripts',None); from scripts import CH; SR=44100; D='/home/claude/m7'; os.makedirs(D,exist_ok=True); TEMPO=1.12
from faster_whisper import WhisperModel
MD=WhisperModel('small',device='cpu',compute_type='int8'); n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode())
def chunk(i):
    a,_=sf.read(f'{H}/voz/c{i}.wav',dtype='float32'); a=squeeze(a,maxgap=.42,keep=.38); sf.write('/tmp/s.wav',a,24000)
    subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/s.wav -af 'atempo={TEMPO},highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80' -ar {SR} /tmp/c.wav && ffmpeg -loglevel error -y -i /tmp/c.wav -ar 16000 -ac 1 /tmp/n.wav",shell=True,check=True)
    y,_=sf.read('/tmp/c.wav',dtype='float32'); x,_=sf.read('/tmp/n.wav',dtype='float32'); x=np.r_[np.zeros(4800,np.float32),x]
    W=[(w.word.strip(),w.start-.3,w.end-.3) for s in MD.transcribe(x,language='pt',word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]; print(i,round(len(y)/SR,1),' '.join(w[0] for w in W))
    raw=[(r,k) for k,s in enumerate(CH[i]) for r in s.split()]; t=[None]*len(raw); e=[None]*len(raw)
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
    for j in range(1,len(CH[i])):
        k0=next(k for k in range(len(raw)) if raw[k][1]==j)
        if (i,j)!=(1,1) and k0+1<len(raw) and raw[k0+1][1]==j and t[k0+1]-t[k0]>.45: t[k0]=t[k0+1]-.15
    return y,raw,t,e
C=[chunk(i) for i in range(3)]
def clipe(nm):
    subprocess.run(f"ffmpeg -loglevel error -y -i {H}/clipe/{nm}.mp4 -af 'highpass=f=90,acompressor=threshold=-20dB:ratio=3' -ac 1 -ar {SR} /tmp/k.wav",shell=True,check=True); return sf.read('/tmp/k.wav',dtype='float32')[0]
niv,sob=clipe('nivelamento'),clipe('sobe_altitude'); rv=np.sqrt((C[0][0][np.abs(C[0][0])>.03]**2).mean()); nz=lambda a,g=1:a/np.sqrt((a[np.abs(a)>.02]**2).mean())*rv*g
# corte do c1 logo depois da frase 0 (bolha no meio) no ponto mais silencioso
y1,r1,t1,e1=C[1]; ks=[k for k in range(len(r1)) if r1[k][1]==1][0]; a0,b0=int((t1[ks]-.45)*SR),int((t1[ks]+.02)*SR); env=np.convolve(y1[a0:b0]**2,np.ones(800)/800,'same'); cut=a0+int(np.argmin(env))
narr=[];cl=[];T=0;clips={};off=[]
def add(v,c=None):
    global T
    L=len(v) if v is not None else len(c); narr.append(v if v is not None else np.zeros(L,np.float32)); cl.append(c if c is not None else np.zeros(L,np.float32)); T+=L/SR
sil=lambda s:add(np.zeros(int(s*SR),np.float32))
o0=T; add(C[0][0]); sil(.25); clips['A']=[T,len(niv)/SR]; add(None,nz(niv)); sil(.15)
o1=T; add(y1[:cut]); sil(.12); clips['B']=[T,len(sob)/SR]; add(None,nz(sob)); sil(.3); o1b=T-cut/SR; add(y1[cut:]); sil(.35)
clips['C']=[T,len(sob)/SR]; add(None,nz(sob,.62)); sil(.55); o2=T; add(C[2][0]); sil(.3)
words=[];segs=[];b=0
for i,(y,raw,t,e) in enumerate(C):
    for j in range(len(CH[i])):
        o=o0 if i==0 else o2 if i==2 else (o1 if j<1 else o1b); q=[k for k in range(len(raw)) if raw[k][1]==j]
        for k in q: words.append({'w':raw[k][0],'t0':round(t[k]+o,3),'s':b+j,'raw':raw[k][0]})
        segs.append([round(t[q[0]]+o,3),round((e[q[-1]] or t[q[-1]]+.4)+o,3)])
    b+=len(CH[i])
segs[0][0]=0.; N=np.concatenate(narr); K=np.concatenate(cl); sf.write(D+'/narr.wav',N,SR,subtype='PCM_16'); sf.write(D+'/clip.wav',K,SR,subtype='PCM_16')
json.dump({'segs':segs,'words':words,'clips':{k:[round(x,3) for x in v] for k,v in clips.items()},'total':round(T-.3,2)},open(H+'/src/dados.json','w'),ensure_ascii=False)
print(round(T,2),clips); M=sum(CH,[]); [print(i,segs[i],M[i][:70]) for i in range(len(segs))]
