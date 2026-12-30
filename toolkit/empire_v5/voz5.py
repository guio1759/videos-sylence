"""voz + tempos por palavra (whisper) do longo. python3 voz5.py [caps]"""
import sys,os,json,subprocess,re,hashlib
sys.path.insert(0,'/home/claude/videos-sylence/toolkit/empire_v2')
import numpy as np,soundfile as sf, voz as VZ
def tts(s,voice,rate,cache='/home/claude/em5/cache'):
    os.makedirs(cache,exist_ok=True); p=f"{cache}/{hashlib.md5((s+voice+str(rate)).encode()).hexdigest()}.wav"
    if not os.path.exists(p):
        a=VZ.squeeze(VZ.trim(VZ.synth(s,voice,rate))); sf.write(p,a,VZ.SR)
    return sf.read(p,dtype='float32')[0]
_m=None
def align(a,text,t0,t1):
    """tempos reais das palavras: whisper no trecho, casado por ordem; sobra = interpolado"""
    global _m
    ws=VZ.words_est(text,t0,t1,a)
    try:
        if _m is None:
            from faster_whisper import WhisperModel; _m=WhisperModel('base.en',device='cpu',compute_type='int8')
        import difflib
        b=np.interp(np.arange(0,len(a),VZ.SR/16000),np.arange(len(a)),a).astype(np.float32)
        hw=[(re.sub(r'\W','',w.word).lower(),w.start,w.end) for s in _m.transcribe(b,word_timestamps=True)[0] for w in s.words]
        me=[re.sub(r'\W','',w['w']).lower() for w in ws]
        ok={}
        for bl in difflib.SequenceMatcher(None,me,[h[0] for h in hw],autojunk=False).get_matching_blocks():
            for k in range(bl.size): ok[bl.a+k]=hw[bl.b+k]
        xs=[-1]+sorted(ok)+[len(ws)]; 
        for i in ok: ws[i]['t0']=round(t0+ok[i][1],3); ws[i]['t1']=round(t0+ok[i][2],3)
        for p,q in zip(xs,xs[1:]):
            n=q-p-1
            if n<=0: continue
            A=ws[p]['t1'] if p>=0 else t0; B=ws[q]['t0'] if q<len(ws) else t1
            for k in range(n): ws[p+1+k]['t0']=round(A+(B-A)*k/n,3); ws[p+1+k]['t1']=round(A+(B-A)*(k+1)/n,3)
    except Exception as e: print('align',e)
    return ws
def build(d,sents,rate,gap,rv2=.97):
    os.makedirs(d,exist_ok=True); parts,segs,t=[],[],0.0
    for sc,txt in sents:
        v,r,s='Orus',rate,txt
        if txt.startswith('[V2] '): v,r,s='Kore',rv2,txt[5:]
        a=tts(s,v,r); a=a/ (np.sqrt((a[np.abs(a)>.01]**2).mean())+1e-6)*.13
        seg={'sc':sc,'t0':round(t,3),'t1':round(t+len(a)/VZ.SR,3),'text':s,'voice':v}; seg['words']=align(a,s,seg['t0'],seg['t1']); segs.append(seg)
        g=gap+(.3 if s.endswith('?') else 0); parts+=[a,np.zeros(int(g*VZ.SR),np.float32)]; t+=len(a)/VZ.SR+g
    a=np.concatenate(parts); sf.write(f'{d}/raw.wav',a/np.abs(a).max()*.9,VZ.SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {d}/raw.wav -af 'highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=80' -ar 44100 {d}/narr.wav",shell=True,check=True)
    json.dump({'segs':segs,'total':round(t+.35,2)},open(f'{d}/segs.json','w'),indent=0); return t
if __name__=='__main__':
    if sys.argv[1]=='longo':
        import roteiro; T=0
        for c in roteiro.CAPS:
            if len(sys.argv)>2 and c[0] not in sys.argv[2:]: continue
            t=build(f'out/{c[0]}',c[4],.95,.34); T+=t; print(c[0],round(t,1))
        print('total',round(T,1))
