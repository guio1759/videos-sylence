import sys, json, numpy as np, subprocess
sys.path.insert(0, "/home/claude/videos-sylence/assets/sfx"); import sfxlib
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
from scipy.io import wavfile
SR = 44100
def build(d, music, mgain=0.06, events=None):
    du = json.load(open(f"{d}/durs.json")); starts = np.concatenate([[0], np.cumsum(du)[:-1]])
    N = int(sum(du) * SR); voz = np.zeros(N, np.float32)
    for i, s in enumerate(starts):
        _, v = wavfile.read(f"{d}/v_{i:02d}.wav"); v = v.astype(np.float32) / 32768
        a = int((s + 0.12) * SR); e = min(N, a + len(v)); voz[a:e] += v[:e - a]
    voz *= 0.9 / (np.abs(voz).max() + 1e-9)
    subprocess.run(f"ffmpeg -loglevel error -y -i {music} -ac 1 -ar {SR} /tmp/_m.wav", shell=True, check=True)
    _, m = wavfile.read("/tmp/_m.wav"); m = m.astype(np.float32) / 32768
    m = np.tile(m, int(N / len(m)) + 2)[:N]
    # 21/12/2026: volume/quantidade/repetição dos efeitos e nível da trilha são do diretor_som (mgain e ganhos antigos são ignorados)
    D = Diretor(voz, N / SR, longo=N / SR > 180)
    m = D.musica(m); fl = int(1.0 * SR); m[-fl:] *= np.linspace(1, 0, fl)
    def add(name, t, g=None, maxlen=None, clima=False): D.add(name, t, clima=clima)
    for k in range(1, len(du)):
        add("whoosh_2", starts[k] - 0.05)
    if events: events(add, starts)
    fx = D.render(); print(D.relatorio())
    mix = voz + m + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
    wavfile.write(f"{d}/mix.wav", SR, (mix * 32767).astype(np.int16))
    subprocess.run(f"ffmpeg -loglevel error -y -i {d}/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 {d}/mixn.wav", shell=True, check=True)
def final(d, prefix, n, out):
    open(f"{d}/list.txt", "w").write("".join(f"file '{prefix}_{k:02d}.mp4'\n" for k in range(n)))
    subprocess.run(f"cd {d} && ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy video.mp4 && ffmpeg -loglevel error -y -i video.mp4 -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest {out}", shell=True, check=True)
