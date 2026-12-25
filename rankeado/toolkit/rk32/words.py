# faster-whisper + alinhamento por âncoras (difflib): palavras iguais usam o tempo real; números ("52,1") são interpolados entre âncoras
import json, re, subprocess, difflib, unicodedata, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
nz = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
out = []
for i, L in enumerate(json.load(open("lines.json"))):
    au = np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f"v_{i:02d}.wav", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"]), np.float32)
    segs, _ = m.transcribe(au, language="pt", word_timestamps=True, condition_on_previous_text=False)
    ws = [w for s in segs for w in s.words]; toks = L.split(); n = len(toks)
    T = [None] * n
    for a, b, c in difflib.SequenceMatcher(None, [nz(t) for t in toks], [nz(w.word) for w in ws], autojunk=False).get_matching_blocks():
        for j in range(c): T[a + j] = (ws[b + j].start, ws[b + j].end)
    k = 0
    while k < n:
        if T[k]: k += 1; continue
        e = k
        while e < n and not T[e]: e += 1
        a = T[k - 1][1] if k else ws[0].start; b = T[e][0] if e < n else ws[-1].end
        tot = sum(len(t) for t in toks[k:e]); acc = 0
        for j in range(k, e):
            t0 = a + (b - a) * acc / tot; acc += len(toks[j]); T[j] = (t0, a + (b - a) * acc / tot)
        k = e
    print(i, " ".join(w.word.strip() for w in ws))
    out.append([{"w": t, "t0": float(x[0]) + 0.12, "t1": float(x[1]) + 0.12} for t, x in zip(toks, T)])
json.dump(out, open("words.json", "w"), ensure_ascii=False)
