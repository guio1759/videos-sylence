import json, re
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
lines = json.load(open("lines.json")); out = []
for i, L in enumerate(lines):
    import subprocess, numpy as np
    au = np.frombuffer(subprocess.check_output(["ffmpeg","-loglevel","error","-i",f"v_{i:02d}.wav","-f","f32le","-ac","1","-ar","16000","-"]), np.float32)
    segs, _ = m.transcribe(au, language="pt", word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    toks = L.split()
    if len(ws) == len(toks):
        W = [{"w": t, "t0": w.start + 0.12, "t1": w.end + 0.12} for t, w in zip(toks, ws)]
    else:
        a = ws[0].start if ws else 0.0; b = ws[-1].end if ws else 3.0
        tot = sum(len(t) for t in toks); acc = 0; W = []
        for t in toks:
            t0 = a + (b - a) * acc / tot; acc += len(t); t1 = a + (b - a) * acc / tot
            W.append({"w": t, "t0": t0 + 0.12, "t1": t1 + 0.12})
    print(i, len(ws), len(toks))
    out.append(W)
json.dump(out, open("words.json", "w"), ensure_ascii=False)
