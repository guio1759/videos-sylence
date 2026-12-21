"""voz por capítulo (Chirp 3 HD Sadaltager) -> /home/claude/f43/<cid>/narr.wav + words.json; depois split -> /home/claude/f43/voz/<id>.wav + index.json"""
import sys, os, json
sys.path.insert(0, '/home/claude/videos-sylence/toolkit/doc_maldicao'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from roteiro import CAPS
B = '/home/claude/f43'
def gerar(ids):
    import voz
    for cid, mus, sents in CAPS:
        if ids and cid not in ids: continue
        d = f'{B}/{cid}'; os.makedirs(d, exist_ok=True)
        voz.build(d, [(s[1], s[2], 0.3) for s in sents], tempo=1.0)
def split():
    import soundfile as sf
    os.makedirs(f'{B}/voz', exist_ok=True); idx = {}
    for cid, mus, sents in CAPS:
        j = json.load(open(f'{B}/{cid}/words.json')); a, sr = sf.read(f'{B}/{cid}/narr.wav', dtype='float32')
        for i, s in enumerate(sents):
            s0, s1 = j['segs'][i]; seg = a[max(0, int((s0 - 0.03) * sr)):int((s1 + 0.08) * sr)]
            p = f'{B}/voz/{s[0]}.wav'; sf.write(p, seg, sr)
            # palavras: texto do roteiro, tempos do whisper dentro do trecho (alinhamento por proporção quando faltar)
            import re, difflib, unicodedata
            norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode())
            sw = re.findall(r"\S+", s[1]); wh = [w for w in j['words'] if s0 - 0.15 <= w['t0'] < s1 + 0.05]
            tm = [None] * len(sw); A_ = [norm(x) for x in sw]; B_ = [norm(x['w']) for x in wh]
            for bl in difflib.SequenceMatcher(None, A_, B_, autojunk=False).get_matching_blocks():
                for k in range(bl.size): tm[bl.a + k] = (wh[bl.b + k]['t0'], wh[bl.b + k]['t1'])
            Ls = [max(1, len(norm(x))) for x in sw]; tot = sum(Ls); acc = 0
            for k in range(len(sw)):
                if tm[k] is None: st = s0 + (s1 - s0) * acc / tot; tm[k] = (st, st + (s1 - s0) * Ls[k] / tot)
                acc += Ls[k]
            # garante ordem crescente
            for k in range(1, len(tm)):
                if tm[k][0] < tm[k - 1][0]: tm[k] = (tm[k - 1][0] + 0.05, max(tm[k][1], tm[k - 1][0] + 0.1))
            ws = [{"w": sw[k], "t0": round(max(0, tm[k][0] - s0 + 0.03), 3), "t1": round(tm[k][1] - s0 + 0.03, 3)} for k in range(len(sw))]
            idx[s[0]] = {"wav": p, "dur": round(len(seg) / sr, 3), "words": ws, "txt": s[1], "cid": cid}
    json.dump(idx, open(f'{B}/voz/index.json', 'w'), ensure_ascii=False)
    print(len(idx), round(sum(v['dur'] for v in idx.values()), 1))
if __name__ == '__main__':
    if sys.argv[1] == 'gerar': gerar(sys.argv[2:])
    else: split()
