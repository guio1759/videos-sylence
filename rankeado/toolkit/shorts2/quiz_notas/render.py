# render.py folha t1,t2 saida.jpg | render.py i n  (30 qps; SC = escala do 3D)
import sys, json, base64, subprocess, os, io, time, numpy as np
from playwright.sync_api import sync_playwright; from scipy.io import wavfile
T = json.load(open("tempo.json")); I, V, DT = T["ini"], T["vd"], T["dur"]; boca = np.zeros(int(DT * 30) + 2)
for k in I:
    _, v = wavfile.read(f"v/{k}.wav"); v = v.astype(float) / 32768; n = 1470; e = np.array([np.sqrt((v[i:i + n] ** 2).mean()) for i in range(0, max(1, len(v) - n), n)]); e /= np.percentile(e[e > .02], 88); a = int(I[k] * 30); e = np.where(e < .16, 0, np.clip(e, 0, 1)); boca[a:a + len(e)] = e[:len(boca) - a]
b64 = lambda f: base64.b64encode(open(f, "rb").read()).decode()
dados = dict(sc=float(os.environ.get("SC", 1)), ini=I, vd=V, dur=DT, words=json.load(open("words.json")), boca=[round(float(x), 2) for x in boca], credito=open("credito.txt").read().strip(), fontes={"Bungee": b64("Bungee.woff2"), "Mono": b64("SpaceMono-Bold.woff2")})
O = f"/home/claude/q28/n{os.getpid()}.js"; subprocess.run(f"NODE_PATH=/home/claude/q28/node_modules /home/claude/q28/node_modules/.bin/esbuild filme.js --bundle --format=iife --outfile={O} --log-level=error", shell=True, check=True); B = open(O).read(); os.remove(O)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = b.new_page(viewport={"width": 400, "height": 700}); pg.on("console", lambda m: print("JS", m.text[:400]) if m.type == "error" else None); pg.on("pageerror", lambda e: print("ERRO", str(e)[:900])); pg.set_default_timeout(0)
    pg.set_content("<body></body>"); pg.evaluate("d=>{window.DADOS=d}", dados); pg.add_script_tag(content=B); assert pg.evaluate("iniciar()") is True
    q = lambda i: base64.b64decode(pg.evaluate("i=>{draw(i);return pega(.95)}", i)); t0 = time.time()
    if sys.argv[1] == "folha":
        from PIL import Image; ts = [float(x) for x in sys.argv[2].split(",")]; w = int(os.environ.get("LW", 270)); cs = int(os.environ.get("COLS", 7)); h = w * 16 // 9; im = Image.new("RGB", (w * min(cs, len(ts)), h * -(-len(ts) // cs)))
        for j, t in enumerate(ts): im.paste(Image.open(io.BytesIO(q(round(t * 30)))).resize((w, h), Image.LANCZOS), (j % cs * w, j // cs * h))
        im.save(sys.argv[3], quality=92); print("s/quadro", round((time.time() - t0) / len(ts), 2))
    else:
        a, n = int(sys.argv[1]), int(sys.argv[2]); N = round(DT * 30); i0, i1 = N * a // n, N * (a + 1) // n
        f = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"p{a}.mp4"], stdin=subprocess.PIPE)
        for i in range(i0, i1):
            f.stdin.write(q(i))
            if (i - i0) % 100 == 0: print(i - i0, "/", i1 - i0, round(time.time() - t0), "s", flush=True)
        f.stdin.close(); f.wait(); print("fim")
    b.close()
