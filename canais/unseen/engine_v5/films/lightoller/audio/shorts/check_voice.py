"""Transcribes each item of the assembled short voices and compares with the script (before the mix exists)."""
import sys,json,soundfile as sf; sys.path[:0]=['/home/claude/filme/audio']; import listen as E
O='/home/claude/filme/audio/shorts/'
for k in range(1,9):
    d=json.load(open(O+f's{k}_words.json')); x,sr=sf.read(O+f's{k}_voice.wav'); bad=n=0
    for it in d['items']:
        t,lp=E.asr((x[int(max(0,it['t0']-.2)*sr):int((it['t1']+.25)*sr)],sr)); w=E.wer(it['text'],t); m=len(E.norm(it['text'])); n+=m; bad+=w*m
        if w: print('  ',k,round(w,2),it['text'],'|',t)
    print(f"s{k}: first word {d['items'][0]['words'][0][1]:.2f} s, end {d['end']:.1f} s, word error {100*bad/n:.1f}%",flush=True)
