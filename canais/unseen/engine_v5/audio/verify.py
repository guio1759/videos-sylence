"""Independent check: transcribe every beat from the FINAL MIX and compare with the script; list any lost word."""
import json,soundfile as sf,sys,numpy as np; sys.path.insert(0,'/home/claude/filme/audio'); import listen as E
A='/home/claude/filme/audio/'; T=json.load(open(A+'timeline.json')); src=sys.argv[1] if len(sys.argv)>1 else 'mix.wav'; bad=0;n=0
for b in T['beats']:
    s=b['speech']
    if not s: continue
    i=int(max(0,s['t0']-.25)*48000); j=int((s['t1']+.3)*48000); x,sr=sf.read(A+src,start=i,stop=j); t,lp=E.asr((x,sr)); w=E.wer(s['text'],t); n+=len(E.norm(s['text'])); bad+=w*len(E.norm(s['text']))
    if w>0 or lp<-.6: print(b['id'],round(w,2),round(float(lp),2),'|',s['text'],'|',t)
print(f'{src}: word error {bad/n*100:.1f}% of {n} words')
