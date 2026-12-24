# corrige os tempos do 1º segmento (o whisper pulou a 1ª frase): transcreve só o trecho e reatribui
import json, subprocess, soundfile as sf, difflib, re, unicodedata
from faster_whisper import WhisperModel
d = json.load(open('dados.json')); a, b = d['segs'][0]
subprocess.run(f"ffmpeg -loglevel error -y -i /home/claude/s25a/narr_k.wav -t {b+.1} -ar 16000 -ac 1 /tmp/s0.wav", shell=True, check=True)
x, _ = sf.read('/tmp/s0.wav', dtype='float32'); m = WhisperModel('small', device='cpu', compute_type='int8')
H = [(w.word.strip(), w.start) for s in m.transcribe(x, language='pt', word_timestamps=True)[0] for w in s.words]; print(H)
n = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
W0 = [w for w in d['words'] if w[2] == 0]; T = [n(w[0]).replace('13', 'treze') for w in W0]
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, T, [n(h[0]) for h in H], autojunk=False).get_opcodes():
    if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
        for q in range(i2 - i1): W0[i1 + q][1] = round(H[j1 + q][1], 3)
for q in range(1, len(W0)): W0[q][1] = max(W0[q][1], W0[q-1][1] + .03)
print(W0)
tm = {id(w): w[1] for w in W0}
for c in d['caps']:
    for cw in c:
        pass
# recalcula as legendas do seg 0 pelos tempos novos
k = 0
for c in d['caps']:
    for cw in c:
        if k < len(W0) and cw[0] == W0[k][0].upper().rstrip('.,:'): cw[1] = W0[k][1]; k += 1
json.dump(d, open('dados.json', 'w'), ensure_ascii=False); print('ok', k)
