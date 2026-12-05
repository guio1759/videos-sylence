import sys, json, subprocess, os
sys.path.insert(0, "/home/claude/vs2/toolkit/common"); import gvoz
from roteiro import S
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
      "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
RATE = {"abre": 1.0, "escolha": 1.05, "campeao": 0.95, "fim": 1.02, "titulo": 1.05, "placar20": 1.08}
os.makedirs("voz", exist_ok=True); vd = []
for i, (tp, p, t) in enumerate(S):
    raw = f"voz/raw_{i:02d}.wav"; out = f"voz/v_{i:02d}.wav"
    if not os.path.exists(out):
        open(raw, "wb").write(gvoz.synth_chunk(t, "Sadaltager", RATE.get(tp, 1.1)))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af",AF,"-ar","44100","-ac","1",out], check=True)
    d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out]))
    vd.append(d)
json.dump(vd, open("vdur.json","w")); print(len(vd), round(sum(vd),1))
