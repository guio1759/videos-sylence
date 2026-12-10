"""Monta narr.wav + timeline.json a partir de vo/NNN.wav e script.py (tempos de palavra estimados por sílabas dentro da fala)."""
import sys, os, json, re
import numpy as np
from scipy.io import wavfile
BASE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BASE)
import importlib; S = importlib.import_module(os.environ.get('SCR','script')).S
SR = 44100


def syl(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower())
    if not w: return 1
    if w.isdigit(): return 2 * len(w)
    return max(1, len(re.findall(r"[aeiouy]+", w)) - (1 if w.endswith("e") and len(w) > 3 else 0))


def trim(x):
    e = np.abs(x) > 0.012; idx = np.where(e)[0]
    if not len(idx): return x
    a = max(0, idx[0] - int(0.03 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR)); return x[a:b]


def main(sel=None, lead=0.15, out="timeline.json", narr="narr.wav", tail=None):
    idxs = sel or list(range(len(S)))
    audio = [np.zeros(int(lead * SR), np.float32)]; T = lead; segs = []; words = []; chap = {}; cid = 0
    for n, i in enumerate(idxs):
        kind_args, text = S[i]
        kind, _, rest = kind_args.partition(":"); args = [x for x in rest.split("|")] if rest else []
        _, x = wavfile.read(f"{BASE}/{os.environ.get('VO','vo')}/{i:03d}.wav"); x = x.astype(np.float32) / 32768
        if x.ndim > 1: x = x.mean(1)
        x = trim(x); d = len(x) / SR
        pre = 0.0
        if kind == "chapter": pre = 0.5
        if kind == "hook": pre = 0.2
        start = T; T += pre; audio.append(np.zeros(int(pre * SR), np.float32))
        v0 = T; audio.append(x); T += d
        post = {"cta": 0.4, "chapter": 0.9, "hook": 0.7, "neg": 0.35, "meter": 0.5, "end": 9.0 if tail is None else tail}.get(kind, 0.32)
        if n == len(idxs) - 1 and tail is not None: post = tail
        audio.append(np.zeros(int(post * SR), np.float32)); T += post
        segs.append({"kind": kind, "args": args, "start": round(start, 3), "end": round(T, 3), "v0": round(v0, 3), "v1": round(v0 + d, 3), "src": i})
        if kind == "chapter": chap[str(start)] = f"CHAPTER 0{args[0]}  ·  {args[1]}"
        ws = text.split(); sy = [syl(w) + (0.6 if re.search(r"[.,!?]$", w) else 0) for w in ws]; tot = sum(sy); acc = 0
        cur = []
        for k, w in enumerate(ws):
            t0 = v0 + d * acc / tot; acc += sy[k]; t1 = v0 + d * acc / tot
            cur.append(len(words)); words.append({"w": w, "t0": round(t0, 3), "t1": round(t1, 3), "c": cid})
            if len(cur) >= 3 or re.search(r"[.,!?;:]$", w): cid += 1; cur = []
        if cur: cid += 1
    a = np.concatenate(audio); wavfile.write(f"{BASE}/{narr}", SR, (a * 32767).astype(np.int16))
    json.dump({"segs": segs, "words": words, "total": round(T, 3), "chap": chap}, open(f"{BASE}/{out}", "w"), indent=0)
    print("total", round(T, 1), "s")


if __name__ == "__main__":
    tl = os.environ.get("TLOUT", "timeline.json"); nr = os.environ.get("NARR", "narr.wav")
    main(out=tl, narr=nr, tail=float(os.environ["TAIL"]) if os.environ.get("TAIL") else None)
