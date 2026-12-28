# render.py folha 0,1.5,3 saida.png | render.py 0 2 (parte i de n) -> p{i}.mp4 a 15 qps de animação (stop-motion), 30 qps no arquivo; legenda entra depois em legenda.py
import sys, json, base64, subprocess, os, io, time, numpy as np
from playwright.sync_api import sync_playwright
from scipy.io import wavfile
T = json.load(open("tempo.json")); WD = json.load(open("words.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; AF = 15; NS = int(os.environ.get("NS", 6))
boca = np.zeros(int(DT * 30) + 2)
for k in I:
    _, v = wavfile.read(f"v/{k}.wav"); v = v.astype(float) / 32768; n = 1470; e = np.array([np.sqrt((v[i:i + n] ** 2).mean()) for i in range(0, max(1, len(v) - n), n)]); e /= np.percentile(e[e > .02], 88); a = int(I[k] * 30); e = np.where(e < .16, 0, np.clip(e, 0, 1)); boca[a:a + len(e)] = e[:len(boca) - a]
dados = dict(sc=float(os.environ.get("SC", 1)), ini=I, vd=V, dur=DT, words=WD, boca=[round(float(x), 2) for x in boca], fonte=__import__("fonte").fonte("TitanOne-Regular.ttf"))
subprocess.run("NODE_PATH=/home/claude/q28/node_modules /home/claude/q28/node_modules/.bin/esbuild filme.js --bundle --format=iife --outfile=/home/claude/q28/b%d.js --log-level=error" % os.getpid(), shell=True, check=True)
B = open(f"/home/claude/q28/b{os.getpid()}.js").read(); os.remove(f"/home/claude/q28/b{os.getpid()}.js")
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = b.new_page(viewport={"width": 400, "height": 700}); pg.on("console", lambda m: print("JS", m.text[:400]) if m.type in ("error",) else None); pg.on("pageerror", lambda e: print("ERRO", str(e)[:900]))
    pg.set_content("<body></body>"); pg.evaluate("d=>{window.DADOS=d}", dados); pg.add_script_tag(content=B); assert pg.evaluate("window.pronto===true")
    def q(i, ns=NS, ql=.95): return base64.b64decode(pg.evaluate("([i,n,q])=>{draw(i,n);return pega(q)}", [i, ns, ql]))
    if sys.argv[1] == "perf":
        for i in (140, 300, 420, 700): t0 = time.time(); q(i, 1); q(i, 1); a = time.time(); q(i, 5); print(i, round((a - t0) / 2, 2), round(time.time() - a, 2), pg.evaluate("0"))
    elif sys.argv[1] == "folha":
        from PIL import Image; ts = [float(x) for x in sys.argv[2].split(",")]; w = int(os.environ.get("LW", 270)); cs = int(os.environ.get("COLS", 8)); h = w * 16 // 9; im = Image.new("RGB", (w * min(cs, len(ts)), h * -(-len(ts) // cs))); t0 = time.time()
        for j, t in enumerate(ts): im.paste(Image.open(io.BytesIO(q(round(t * AF)))).resize((w, h), Image.LANCZOS), (j % cs * w, j // cs * h))
        im.save(sys.argv[3]); print("s/quadro", (time.time() - t0) / len(ts))
    else:
        a, n = int(sys.argv[1]), int(sys.argv[2]); N = round(DT * AF); i0, i1 = N * a // n, N * (a + 1) // n; t0 = time.time()
        f = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", str(AF), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(AF), f"p{a}.mp4"], stdin=subprocess.PIPE)
        for i in range(i0, i1):
            f.stdin.write(q(i))
            if i % 40 == 0: print(i - i0, "/", i1 - i0, round(time.time() - t0), "s", flush=True)
        f.stdin.close(); f.wait()
    b.close()
