# gera a narração (Chirp 3 HD Sadaltager) por fala: voz/v_<cena>_<fala>.wav + vdur3.json
import sys, json, subprocess, os, hashlib
sys.path.insert(0, "/home/claude/vs2/toolkit/common"); import gvoz
from roteiro3 import S
AF = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
      "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
      "highpass=f=80,equalizer=f=3000:t=q:w=1:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=ratio=3:threshold=-20dB:attack=5:release=80")
RATE = {"gancho": 1.08, "teaser": 1.08, "escolha": 1.05, "campeao": 1.0, "cta": 1.03, "fim": 1.05}
os.makedirs("voz", exist_ok=True); vd = []
for i, (tp, p, falas) in enumerate(S):
    ds = []
    for j, t in enumerate(falas):
        r = RATE.get(tp, 1.12)
        h = hashlib.md5(f"{t}|{r}".encode()).hexdigest()[:8]
        out = f"voz/v_{h}.wav"
        if not os.path.exists(out):
            raw = f"voz/raw_{h}.wav"; open(raw, "wb").write(gvoz.synth_chunk(t, "Sadaltager", r))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", AF, "-ar", "44100", "-ac", "1", out], check=True); os.remove(raw)
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
        ds.append([out, round(d, 3)])
    vd.append(ds); print(i, tp, [x[1] for x in ds], flush=True)
json.dump(vd, open("vdur3.json", "w")); print("total", round(sum(x[1] for c in vd for x in c), 1))
