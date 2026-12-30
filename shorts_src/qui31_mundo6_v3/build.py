"""voz/c*.wav -> narr.wav + src/dados.json (segs, words[{w,t0,s,raw}], total)"""
import sys,os,json,re,subprocess,difflib,unicodedata,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,'/home/claude/videos-sylence/toolkit/shorts_v3']; from voz import squeeze,SR
sys.modules.pop('scripts',None); import scripts as Q; MUNDO=[__import__('functools').reduce(lambda a,p:a.replace(*p),Q.NUM,m) for m in Q.MUNDO]
d='/home/claude/a_m3'; os.makedirs(d,exist_ok=True); parts=[]
for i in range(3):
    a,_=sf.read(f'{H}/voz/c{i}.wav',dtype='float32'); a=squeeze(a,maxgap=.6,keep=.5); parts+=[a,np.zeros(int(.4*SR),np.float32)]
sf.write('/tmp/s.wav',np.concatenate(parts),SR)
subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/s.wav -af 'atempo=1.09,highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80' -ar 44100 {d}/narr.wav && ffmpeg -loglevel error -y -i {d}/narr.wav -ar 16000 -ac 1 /tmp/n16.wav",shell=True,check=True)
from faster_whisper import WhisperModel
x,_=sf.read('/tmp/n16.wav',dtype='float32'); sg,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(x,language='pt',word_timestamps=True,condition_on_previous_text=False)
W=[(w.word.strip(),float(w.start),float(w.end)) for s in sg for w in s.words]; n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode())
raw=[(r,i) for i,s in enumerate(MUNDO) for r in s.split()]; t=[None]*len(raw); e=[None]*len(raw)
for op,a,b,c,f in difflib.SequenceMatcher(None,[n(r) for r,_ in raw],[n(w[0]) for w in W],autojunk=False).get_opcodes():
    if op=='equal' or (op=='replace' and b-a==f-c):
        for q in range(b-a): t[a+q]=W[c+q][1]; e[a+q]=W[c+q][2]
miss=[raw[k][0] for k in range(len(raw)) if t[k] is None]; print('sem tempo:',miss)
t[0]=t[0] or 0.; k=0
while k<len(t):
    if t[k] is None:
        q=k
        while q<len(t) and t[q] is None: q+=1
        A=t[k-1]; B=t[q] if q<len(t) else len(x)/16000-.5
        for z in range(k,q): t[z]=A+(B-A)*(z-k+1)/(q-k+1)
        k=q
    else: k+=1
for i in range(1,len(MUNDO)):  # whisper estica a 1ª palavra da frase por cima da pausa
    k0=next(k for k in range(len(raw)) if raw[k][1]==i)
    if t[k0+1]-t[k0]>.45: t[k0]=t[k0+1]-.15
segs=[]
for i in range(len(MUNDO)):
    ks=[k for k in range(len(raw)) if raw[k][1]==i]; l=ks[-1]; segs.append([round(t[ks[0]],3),round(e[l] or t[l]+.4,3)])
segs[0][0]=0.; json.dump({'segs':segs,'words':[{'w':r,'t0':round(t[k],3),'s':i,'raw':r} for k,(r,i) in enumerate(raw)],'total':round(len(x)/16000-.35,2)},open(H+'/src/dados.json','w'),ensure_ascii=False)
print(round(len(x)/16000,2)); [print(i,segs[i],MUNDO[i][:60]) for i in range(len(segs))]; print(' '.join(w[0] for w in W))
