"""python3 prep.py <pasta_audio> <pasta_short> [tempo]  — acelera a narração sem mudar o tom e gera dados.json {segs, words, caps, total}.
Legenda = texto do ROTEIRO (não a transcrição), com números em algarismos, alinhado às palavras do whisper."""
import sys, json, re, subprocess, difflib, unicodedata, importlib.util
A, S = sys.argv[1:3]; K = float(sys.argv[3]) if len(sys.argv) > 3 else 1.1
sp = importlib.util.spec_from_file_location("s", S + "/scripts.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); L = getattr(m, "QUIZ", None) or m.NEWS
d = json.load(open(A + "/words.json")); subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", A + "/narr.wav", "-af", f"atempo={K}", A + "/narr_k.wav"], check=True)
n = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
NUM = [("Djon Árias", "Jhon Arias"), ("Árias", "Arias"), ("dois mil e vinte e seis", "2026"), ("setenta e seis", "76"), ("cinquenta e sete", "57"), ("setenta e quatro", "74"), ("setenta e um", "71"), ("sessenta e oito", "68"), ("O Mauricio, setenta.", "O Mauricio, 70."), ("com seis jogos", "com 6 jogos"), ("Fez treze", "Fez 13"), ("doze gols e oito", "12 gols e 8"), ("dia seis de", "dia 6 de"), ("dia vinte e quatro", "dia 24"), ("dezoito dias", "18 dias"), ("Dos dez jogadores", "Dos 10 jogadores"), ("mundo, cinco são", "mundo, 5 são"), ("cada cinco dias", "cada 5 dias"), ("dois mil e vinte e sete", "2027"), ("dois mil e vinte e cinco", "2025"), ("dois mil e vinte e um", "2021"), ("dois mil e quinze", "2015"), ("dois mil e dez", "2010"), ("dois mil e oito", "2008"), ("dois mil e um", "2001"), ("ano dois mil", "ano 2000"), ("noventa e seis", "1996"), ("oitenta e três", "1983"), ("noventa e três", "1993"), ("dezesseis anos", "16 anos"), ("quatro a zero", "4 a 0"), ("dois gols", "2 gols")]
NUM = list(getattr(m, "NUM", [])) + NUM  # números extras do roteiro (scripts.py: NUM=[(falado, escrito)])
W = []
for i, (tx, *_), in enumerate(L):
    a, b = d["segs"][i]
    for x, y in NUM: tx = tx.replace(x, y)
    T = tx.split(); H = [w for w in d["words"] if a - .35 <= (w["t0"] + w.get("t1", w["t0"])) / 2 < b + .05]; t = [None] * len(T)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [n(x) for x in T], [n(w["w"]) for w in H], autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for q in range(i2 - i1): t[i1 + q] = max(a, H[j1 + q]["t0"])
    t[0] = t[0] if t[0] is not None else a
    ln = [len(x) + 1 for x in T]; k = 0
    while k < len(T):
        if t[k] is None:
            e = next((q for q in range(k, len(T)) if t[q] is not None), len(T)); te = t[e] if e < len(T) else b; tot = sum(ln[k - 1:e]); c = ln[k - 1]
            for q in range(k, e): t[q] = t[k - 1] + (te - t[k - 1]) * c / tot; c += ln[q]
            k = e
        else: k += 1
    for q in range(1, len(t)): t[q] = max(t[q], t[q - 1] + .03)
    W += [[T[q], round(t[q] / K, 3), i] for q in range(len(T))]
C, c = [], []
for q, (w, t, i) in enumerate(W):
    c.append([w.upper().rstrip(".,:"), t]); nx = W[q + 1] if q + 1 < len(W) else None
    if nx is None or nx[2] != i or w[-1] in ".,!?:" or sum(len(x[0]) + 1 for x in c) + len(nx[0]) > 18 or len(c) == 4: C.append(c); c = []
json.dump({"segs": [[round(a / K, 3), round(b / K, 3)] for a, b in d["segs"]], "words": W, "caps": C, "total": round(d["segs"][-1][1] / K + .9, 2)}, open(S + "/dados.json", "w"), ensure_ascii=False)
print("total", d["segs"][-1][1] / K + .9); print(" | ".join(" ".join(x[0] for x in y) for y in C))
