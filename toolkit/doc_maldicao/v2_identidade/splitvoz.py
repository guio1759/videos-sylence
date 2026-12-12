import sys, json, re
sys.argv = ['doc.py', 'c0', 'x']
sys.path.insert(0, '/home/claude/long13')
src = open('/home/claude/long13/doc.py').read().split('if __name__')[0]
exec(src)
import soundfile as sf
from roteiro import CAPS
idx = {}
for cid, mus, off, sents in CAPS:
    D = Doc(cid)
    a, sr = sf.read(f'/home/claude/long13/{cid}/narr.wav', dtype='float32')
    for i, nm in enumerate(D.names):
        s0, s1 = D.segs[i]
        seg = a[max(0, int((s0 - 0.03) * sr)):int((s1 + 0.08) * sr)]
        p = f'/home/claude/maldicao2/voz/{nm}.wav'; sf.write(p, seg, sr)
        ws = [{"w": c["w"], "t0": round(max(0, c["t0"] - s0 + 0.03), 3), "t1": round(c["t1"] - s0 + 0.03, 3)} for c in D.caps if c["i"] == i]
        idx[nm] = {"wav": p, "dur": round(len(seg) / sr, 3), "words": ws, "txt": D.sents[i], "cid": cid}
json.dump(idx, open('/home/claude/maldicao2/voz/index.json', 'w'), ensure_ascii=False)
print(len(idx), round(sum(v["dur"] for v in idx.values()), 1))
