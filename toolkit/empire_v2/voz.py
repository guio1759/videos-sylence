"""Voz en-US Chirp 3 HD por frase -> <cap>/narr.wav + <cap>/segs.json (tempo de cada frase e palavras estimadas)"""
import sys, os, json, base64, subprocess, urllib.request, re
import numpy as np, soundfile as sf
KEY = open(os.path.expanduser('~/.secrets/gtts_key')).read().strip()
SR = 24000
def synth(text, voice, rate):
    body = {"input": {"text": text}, "voice": {"languageCode": "en-US", "name": "en-US-Chirp3-HD-" + voice},
            "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": SR, "speakingRate": rate}}
    req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: d = json.load(r); break
        except Exception as e:
            if k == 3: raise
            import time; time.sleep(5)
    open('/tmp/_v.wav', 'wb').write(base64.b64decode(d["audioContent"]))
    a, _ = sf.read('/tmp/_v.wav', dtype='float32'); return a
def trim(a, thr=0.01):
    win = int(0.02 * SR); env = np.sqrt(np.convolve(a * a, np.ones(win) / win, "same")); nz = np.where(env > thr)[0]
    return a[max(0, nz[0] - int(0.03 * SR)): nz[-1] + int(0.08 * SR)]
def squeeze(a, maxgap=0.30, keep=0.22, thr=0.01):
    win = int(0.02 * SR); env = np.sqrt(np.convolve(a * a, np.ones(win) / win, "same")); q = env < thr
    out = []; i = 0; n = len(a)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        if q[i] and j - i > maxgap * SR: out += [a[i:i + int(keep * SR / 2)], a[j - int(keep * SR / 2):j]]
        else: out.append(a[i:j])
        i = j
    return np.concatenate(out)
def words_est(text, t0, t1, a):
    """palavras distribuídas pela energia: proporcional ao nº de letras, pausas de pontuação"""
    ws = text.split(); L = [len(re.sub(r'\W', '', w)) + 1.5 + (3 if re.search(r'[.,?!;:]$', w) else 0) for w in ws]
    tot = sum(L); out = []; t = t0
    for w, l in zip(ws, L):
        d = (t1 - t0) * l / tot; out.append({"w": w, "t0": round(t, 3), "t1": round(t + d * 0.92, 3)}); t += d
    return out
def build(d, sents, voice="Orus", rate=0.92, gap=0.36, cap_gap=0.0):
    os.makedirs(d, exist_ok=True); parts, segs, t = [], [], 0.0
    for i, txt in enumerate(sents):
        a = squeeze(trim(synth(txt, voice, rate)))
        seg = {"t0": round(t, 3), "t1": round(t + len(a) / SR, 3), "text": txt}
        seg["words"] = words_est(txt, seg["t0"], seg["t1"], a); segs.append(seg)
        g = gap + (0.35 if txt.endswith('?') else 0)
        parts += [a, np.zeros(int(g * SR), np.float32)]; t += len(a) / SR + g
    a = np.concatenate(parts); sf.write(f'{d}/raw.wav', a / np.abs(a).max() * 0.9, SR)
    subprocess.run(f"ffmpeg -loglevel error -y -i {d}/raw.wav -af 'highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=80' -ar 44100 {d}/narr.wav", shell=True, check=True)
    json.dump({"segs": segs, "total": round(t + 0.4, 2)}, open(f'{d}/segs.json', 'w'), indent=0)
    return t
if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from roteiro import CAPS
    for cid, mus, off, sents in CAPS:
        if len(sys.argv) > 1 and cid not in sys.argv[1:]: continue
        t = build(f'/home/claude/em/out/{cid}', [s for _, s in sents])
        print(cid, round(t, 1))
