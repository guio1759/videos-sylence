import hashlib, sys, json, subprocess, os
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import gvoz
from roteiro import S
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
      "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
os.makedirs("v", exist_ok=True); vd = []
for i, (tp, p, t, r, _) in enumerate(S):
    raw = f"v/raw_{i:02d}.wav"; out = f"v/v_{i:02d}.wav"
    h = hashlib.md5(f"{t}{r}".encode()).hexdigest(); hf = f"v/h_{i:02d}"
    if not os.path.exists(out) or not os.path.exists(hf) or open(hf).read() != h:
        open(raw, "wb").write(gvoz.synth_chunk(t, "Sadaltager", r))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",raw,"-af",AF,"-ar","44100","-ac","1",out], check=True); open(hf, "w").write(h)
    d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out]))
    vd.append(d)
json.dump(vd, open("vdur.json","w")); print(len(vd), round(sum(vd),1))
