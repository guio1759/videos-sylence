"""Voz Sadaltager por frase -> /home/claude/psg/voz/sNN.wav (24 kHz mono, squeeze + atempo 1.1 + EQ), reaproveita as que já existem."""
import sys, os, subprocess, json, hashlib, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, os.path.dirname(__file__))
import gvoz, importlib.util
_s = importlib.util.spec_from_file_location("v3voz", "/home/claude/videos-sylence/toolkit/shorts_v3/voz.py"); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
from roteiro import R
D = "/home/claude/psg/voz"; SR = 24000
out = {}
for it in R:
    if it[0] in ("CAP", None, "MAMELODI", "__PAUSA__"): continue
    txt, rate = it[0], it[1]; h = hashlib.md5(f"{txt}|{rate}|t1.03".encode()).hexdigest()[:10]; p = f"{D}/{h}.wav"
    if not os.path.exists(p):
        open('/tmp/g.wav', 'wb').write(gvoz.synth_chunk(txt, "Sadaltager", rate))
        subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/g.wav -ac 1 -ar {SR} /tmp/g24.wav", shell=True, check=True)
        a, _ = sf.read('/tmp/g24.wav', dtype='float32'); a = V.squeeze(a); sf.write('/tmp/s.wav', a, SR)
        subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/s.wav -af 'atempo=1.03,highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80' -ar 44100 {p}", shell=True, check=True)
    out[txt] = [p, round(sf.info(p).duration, 3)]
json.dump(out, open(f"{D}/index.json", "w"), ensure_ascii=False, indent=0)
print(len(out), "frases", round(sum(v[1] for v in out.values()), 1), "s")
