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
    # trechos sem par (números em algarismo): reparte só pelo tempo realmente falado
    iv = [(x.start, x.end) for x in ws]; k = 0
    while k < n:
        if T[k]: k += 1; continue
        e = k
        while e < n and not T[e]: e += 1
        a = T[k - 1][1] if k else 0.0; b = T[e][0] if e < n else dur; seg = [(max(a, p), min(b, q)) for p, q in iv if min(b, q) - max(a, p) > .02] or [(a, b)]; fal = sum(q - p for p, q in seg); tot = sum(len(t) for t in toks[k:e])
        def em(z):
            for p, q in seg:
                if z <= q - p: return p + z
                z -= q - p
            return seg[-1][1]
        acc = 0
        for j in range(k, e): t0 = em(fal * acc / tot + .001); acc += len(toks[j]); T[j] = (t0, em(fal * acc / tot))
        k = e
    # depois de pontuação, a palavra começa onde o silêncio acaba
    en = np.sqrt(np.convolve(au ** 2, np.ones(480) / 480, "same")); q = en < .012; d = np.diff(np.r_[0, q.astype(int), 0]); S0 = np.where(d == 1)[0]; S1 = np.where(d == -1)[0]; fs = [(y / 16000, (y - x) / 16000) for x, y in zip(S0, S1) if y - x > 2400]
    for j in range(1, n):
        if toks[j - 1][-1] in ".,:;!?":
            c = [(abs(z - T[j][0]), z) for z, ln in fs if abs(z - T[j][0]) < .9]
            if c: z = min(c)[1]; T[j] = (max(z, T[j - 1][0] + .05), max(T[j][1], z + .1)); T[j - 1] = (min(T[j - 1][0], z - .15), min(T[j - 1][1], z - .05))
    for j in range(1, n): T[j] = (max(T[j][0], T[j - 1][0] + .02), max(T[j][1], T[j][0] + .03))
    out.append([[t, round(float(x[0]), 3), round(float(x[1]), 3)] for t, x in zip(toks, T)])
    print(i, "|", " ".join(w.word.strip() for w in ws), flush=True)
json.dump(out, open("words.json", "w"), ensure_ascii=False)
