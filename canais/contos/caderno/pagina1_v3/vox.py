import subprocess, json, numpy as np, soundfile as sf, sys
sys.path.insert(0, "/home/claude/cad2"); from txt import TXT
from faster_whisper import WhisperModel
SR = 44100
ORDER = ["N0","N1","N2","M3","N4","V5","N6","N7","M8","N9","M10","M11","N12","GAME","N13","JUMP","N14","M15","N16","M17","N18"]
GAP = {"N0":0.35,"N1":0.15,"N2":0.15,"M3":0.6,"N4":0.1,"V5":0.6,"N6":0.6,"N7":0.35,"M8":0.3,"N9":0.15,"M10":0.25,"M11":0.8,"N12":0.0,"N13":0.0,"N14":0.4,"M15":0.3,"N16":0.25,"M17":0.5,"N18":0.6}
SLOT = {"GAME":5.0, "JUMP":1.5}
FX = {"N":"aresample=44100,atempo=1.08","V":"aresample=44100,atempo=1.0","M":"aresample=44100,atempo=1.02",
 "M8":"aresample=44100,atempo=1.0,lowpass=f=2600,aecho=0.7:0.5:35:0.25,volume=1.4",
 "M10":"aresample=44100,atempo=1.0,highpass=f=200,lowpass=f=3200,aecho=0.8:0.6:90|170:0.3|0.2,volume=1.3",
 "M11":"aresample=44100,asetrate=44100*0.8,aresample=44100,atempo=1.15,acrusher=bits=7:mode=log:mix=0.35,aecho=0.8:0.5:40:0.3,volume=1.6",
 "M17":"aresample=44100,asetrate=44100*0.9,aresample=44100,atempo=1.0,aecho=0.8:0.7:70|150:0.4|0.3,volume=1.6"}
def squeeze(a, maxgap=0.38, keep=0.22, thr=0.006):
    win=int(0.02*SR); env=np.sqrt(np.convolve(a*a,np.ones(win)/win,"same")); q=env<thr
    nz=np.where(~q)[0]; s0=max(0,nz[0]-int(0.03*SR)); s1=nz[-1]+int(0.1*SR); a=a[s0:s1]; q=q[s0:s1]
    out=[];i=0;n=len(a)
    while i<n:
        j=i
        while j<n and q[j]==q[i]: j+=1
        if q[i] and j-i>maxgap*SR: out+=[a[i:i+int(keep*SR/2)],a[j-int(keep*SR/2):j]]
        else: out.append(a[i:j])
        i=j
    return np.concatenate(out)
m=WhisperModel('small',device='cpu',compute_type='int8')
parts=[];segs=[];words=[];t=0.0
for k in ORDER:
    if k in SLOT:
        d=SLOT[k]; parts.append(np.zeros(int(d*SR),np.float32)); segs.append((k,round(t,3),round(t+d,3))); t+=d; continue
    fx=FX.get(k,FX[k[0]])
    subprocess.run(f"ffmpeg -loglevel error -y -i vox/{k}.wav -ac 1 -af '{fx}' -ar {SR} /tmp/v.wav",shell=True,check=True)
    a,_=sf.read('/tmp/v.wav',dtype='float32'); a=a if k in ("M8","M10","M17","M11") else squeeze(a)
    sf.write('/tmp/s.wav',a,SR)
    x16=subprocess.run("ffmpeg -loglevel error -i /tmp/s.wav -f f32le -ac 1 -ar 16000 -",shell=True,capture_output=True).stdout
    sg,_=m.transcribe(np.frombuffer(x16,np.float32),language='pt',word_timestamps=True,initial_prompt=TXT[k])
    for s in sg:
        for w in s.words: words.append({"w":w.word.strip(),"t0":round(t+w.start,3),"t1":round(t+w.end,3),"spk":k})
    d=len(a)/SR; segs.append((k,round(t,3),round(t+d,3))); parts+=[a,np.zeros(int(GAP[k]*SR),np.float32)]; t+=d+GAP[k]
a=np.concatenate(parts); a=a/np.abs(a).max()*0.9; sf.write('narr.wav',a,SR)
json.dump({"segs":segs,"words":words,"total":round(t+0.3,2)},open('words.json','w'),ensure_ascii=False)
print("total",round(t,2)); print(segs)
