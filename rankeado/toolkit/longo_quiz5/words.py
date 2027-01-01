import json, re, subprocess, difflib, unicodedata, numpy as np
from faster_whisper import WhisperModel
from roteiro import S
m = WhisperModel("small", device="cpu", compute_type="int8")
nz = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
out = []
for i, s in enumerate(S):
    au = np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"v/v_{i:02d}.wav", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"]), np.float32)
    segs, _ = m.transcribe(au, language="pt", word_timestamps=True, condition_on_previous_text=False)
    ws = [w for g in segs for w in g.words]; toks = s[2].split(); n = len(toks); T = [None] * n; dur = len(au) / 16000
    if ws:
        for a, b, c in difflib.SequenceMatcher(None, [nz(t) for t in toks], [nz(w.word) for w in ws], autojunk=False).get_matching_blocks():
            for j in range(c): T[a + j] = (ws[b + j].start, ws[b + j].end)
    k = 0
    while k < n:
        if T[k]: k += 1; continue
        e = k
        while e < n and not T[e]: e += 1
        a = T[k - 1][1] if k else 0.0; b = T[e][0] if e < n else dur
        tot = sum(len(t) for t in toks[k:e]); acc = 0
        for j in range(k, e):
            t0 = a + (b - a) * acc / tot; acc += len(toks[j]); T[j] = (t0, a + (b - a) * acc / tot)
        k = e
    out.append([[t, round(float(x[0]), 3), round(float(x[1]), 3)] for t, x in zip(toks, T)])
    print(i, "|", " ".join(w.word.strip() for w in ws), flush=True)
json.dump(out, open("words.json", "w"), ensure_ascii=False)
