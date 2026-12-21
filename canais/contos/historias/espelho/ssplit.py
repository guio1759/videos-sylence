"""Corta cada chamada do Speko (várias falas separadas por [long pause]) em svox/<k>.wav usando o whisper (palavras com tempo)."""
import json, re, difflib, unicodedata, subprocess, numpy as np, soundfile as sf, sys
from faster_whisper import WhisperModel
G = json.load(open("sgroups.json")); m = WhisperModel("small", device="cpu", compute_type="int8")
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", s)).strip()
def norm(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
only = set(sys.argv[1:])
for gi, (sp, items) in enumerate(G):
    if only and str(gi) not in only: continue
    a, sr = sf.read(f"sraw/g{gi}.wav", dtype="float32"); a = a if a.ndim == 1 else a.mean(1)
    x16 = subprocess.run(f"ffmpeg -loglevel error -i sraw/g{gi}.wav -f f32le -ac 1 -ar 16000 -", shell=True, capture_output=True).stdout
    segs, _ = m.transcribe(np.frombuffer(x16, np.float32), language="pt", word_timestamps=True, initial_prompt=" ".join(clean(t) for _, t in items)[:800])
    W = [(norm(w.word), w.start, w.end) for s in segs for w in s.words]; W = [w for w in W if w[0]]
    S = []; owner = []
    for li, (k, t) in enumerate(items):
        for w in clean(t).split():
            if norm(w): S.append(norm(w)); owner.append(li)
    sm = difflib.SequenceMatcher(None, S, [w[0] for w in W], autojunk=False); first = {}; last = {}
    for bl in sm.get_matching_blocks():
        for i in range(bl.size):
            li = owner[bl.a + i]; tw = W[bl.b + i]; first.setdefault(li, tw[1]); last[li] = tw[2]
    n = len(items); bounds = []
    for li in range(n):
        if li not in first: print("!! sem alinhamento", gi, items[li][0]); continue
    starts = [first.get(li) for li in range(n)]; ends = [last.get(li) for li in range(n)]
    for li in range(n):
        s0 = starts[li] if starts[li] is not None else (ends[li - 1] + .2 if li else 0)
        e0 = ends[li] if ends[li] is not None else (starts[li + 1] - .2 if li + 1 < n else len(a) / sr)
        lo = (ends[li - 1] + s0) / 2 if li and ends[li - 1] is not None else max(0, s0 - .3)
        hi = (e0 + starts[li + 1]) / 2 if li + 1 < n and starts[li + 1] is not None else min(len(a) / sr, e0 + .6)
        lo = max(lo, s0 - .45); hi = min(hi, e0 + .55)
        seg = a[int(lo * sr):int(hi * sr)]; sf.write(f"svox/{items[li][0]}.wav", seg, sr)
        got = sum(1 for bl in [0] for _ in [0]); print(gi, items[li][0], round(lo, 2), round(hi, 2), round(hi - lo, 2))
    print("whisper:", " ".join(w[0] for w in W)[:4000], file=open(f"sraw/g{gi}.txt", "w"))
