import json,re,sys,unicodedata,numpy as np,soundfile as sf,difflib
sys.path.insert(0,'/home/claude/mula'); from roteiro import R; G=json.load(open('/home/claude/mula/grupos.json')); TX={a:c for a,b,c in R}
from faster_whisper import WhisperModel; m=WhisperModel('small',compute_type='int8',cpu_threads=2)
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
out={}
for gi,ids in enumerate(G):
    import librosa; a=librosa.load(f'/home/claude/mula/voz/h{gi}.wav',sr=16000)[0]; W=[]
    for s in m.transcribe(a,language='pt',word_timestamps=True,vad_filter=False,condition_on_previous_text=False,initial_prompt='Davi, dona Lourdes, Rosa, padre Anselmo, mula sem cabeça, freio de ferro.')[0]: W+=[(nz(w.word),w.start,w.end,w.word) for w in s.words if nz(w.word)]
    alvo=[(nz(w),i) for i in ids for w in re.sub(r'\[.*?\]','',TX[i]).split() if nz(w)]; sm=difflib.SequenceMatcher(None,[x[0] for x in alvo],[w[0] for w in W],autojunk=False); mp={}
    for b in sm.get_matching_blocks():
        for k in range(b.size): mp[b.a+k]=b.b+k
    # palavras parecidas entre casadas
    for i in ids:
        ks=[k for k,x in enumerate(alvo) if x[1]==i]; hit=[mp[k] for k in ks if k in mp]; ws=[[alvo[k][0],round(W[mp[k]][1],2),round(W[mp[k]][2],2)] if k in mp else [alvo[k][0],None,None] for k in ks]
        out[i]=dict(g=gi,t0=W[min(hit)][1] if hit else None,t1=W[max(hit)][2] if hit else None,ws=ws); print(i,len(hit),'/',len(ks),out[i]['t0'],out[i]['t1'],[x[0] for x in ws if x[1] is None])
json.dump(out,open('/home/claude/mula/alin.json','w'))
