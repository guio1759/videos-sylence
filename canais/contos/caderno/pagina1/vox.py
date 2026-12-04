import subprocess, json, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
SR=44100
TXT={"N0":"Se você acordar às três da manhã... e o chinelo da sua mãe estiver virado... não deixa ela entrar.",
"N1":"Tava escrito no caderno da sua vó. Página um.","V2":"Chinelo virado... a mãe some. Desvira antes de dormir.",
"N3":"Você achava que era só desculpa pra sua mãe te dar chinelada.","M4":"Desvira esse chinelo, menino!",
"N5":"Até essa noite. Três da manhã. Bateram na porta do seu quarto.","M6":"Filho... abre. É a mãe.",
"N7":"O Caramelo começou a rosnar pra porta. E aí veio uma voz... da cozinha.","M8":"Filho? Quem tá aí no corredor?",
"N9":"Duas mães. Só uma é a sua. Você tem cinco segundos.","N10":"Olha a pinta. A da porta tem a pinta do lado errado. E o chinelo... virado no pé.",
"N11":"Você correu e desvirou o chinelo. A voz parou. Mas de manhã... a sua mãe tava cantando nana neném... pro seu irmão de quinze anos.",
"M12":"Nana neném... que a Cuca vem pegar...","N13":"Comenta se você acertou. A página completa tá no canal."}
ORDER=["N0","N1","V2","N3","M4","N5","M6","N7","M8","N9","GAME","N10","N11","M12","N13"]
GAP={"N0":0.35,"N1":0.15,"V2":0.3,"N3":0.1,"M4":0.35,"N5":0.25,"M6":0.4,"N7":0.2,"M8":0.3,"N9":0.1,"N10":0.3,"N11":0.15,"M12":0.4,"N13":0.6}
FX={"N":"atempo=1.1","V":"atempo=1.12","M":"atempo=1.02",
    "M6":"aresample=44100,asetrate=44100*0.96,aresample=44100,atempo=1.04,lowpass=f=3400,aecho=0.8:0.5:40|90:0.25|0.12,volume=1.6",
    "M12":"aresample=44100,asetrate=44100*0.96,aresample=44100,atempo=1.04,lowpass=f=3400,aecho=0.8:0.5:60|140:0.25|0.15"}
def squeeze(a, maxgap=0.38, keep=0.2, thr=0.01):
    win=int(0.02*SR); env=np.sqrt(np.convolve(a*a,np.ones(win)/win,"same")); q=env<thr
    nz=np.where(~q)[0]; a=a[max(0,nz[0]-int(0.03*SR)):nz[-1]+int(0.08*SR)]; q=q[max(0,nz[0]-int(0.03*SR)):nz[-1]+int(0.08*SR)]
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
    if k=="GAME":
        dur=5.3; parts.append(np.zeros(int(dur*SR),np.float32)); segs.append((k,round(t,3),round(t+dur,3))); t+=dur; continue
    fx=FX.get(k,FX[k[0]])
    subprocess.run(f"ffmpeg -loglevel error -y -i vox/{k}.wav -ac 1 -ar {SR} -af '{fx}' /tmp/v.wav",shell=True,check=True)
    a,_=sf.read('/tmp/v.wav',dtype='float32'); a=a if k in ('M6','M12') else squeeze(a, thr=0.004 if k=='N0' else 0.01)
    x16=subprocess.run(f"ffmpeg -loglevel error -i /tmp/v.wav -f f32le -ac 1 -ar 16000 -",shell=True,capture_output=True).stdout
    sg,_=m.transcribe(np.frombuffer(x16,np.float32),language='pt',word_timestamps=True)
    sg=list(sg); txt=" ".join(s.text for s in sg)
    # re-time words on squeezed audio approx: transcribe squeezed instead
    sf.write('/tmp/s.wav',a,SR)
    x16=subprocess.run(f"ffmpeg -loglevel error -i /tmp/s.wav -f f32le -ac 1 -ar 16000 -",shell=True,capture_output=True).stdout
    sg2,_=m.transcribe(np.frombuffer(x16,np.float32),language='pt',word_timestamps=True,initial_prompt=TXT[k])
    for s in sg2:
        for w in s.words: words.append({"w":w.word.strip(),"t0":round(t+w.start,3),"t1":round(t+w.end,3),"spk":k})
    d=len(a)/SR; segs.append((k,round(t,3),round(t+d,3))); parts+=[a,np.zeros(int(GAP[k]*SR),np.float32)]; t+=d+GAP[k]
    print(k,round(d,2),txt.strip())
a=np.concatenate(parts); a=a/np.abs(a).max()*0.9; sf.write('narr.wav',a,SR)
json.dump({"segs":segs,"words":words,"total":round(t+0.3,2)},open('words.json','w'),ensure_ascii=False)
print("total",round(t,2))
