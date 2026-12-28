# render.py folha t1,t2 saida.png | render.py i n
import sys, json, base64, subprocess, os, io, time
from playwright.sync_api import sync_playwright
T = json.load(open("tempo.json")); M = json.load(open("mapa.json")); dados = dict(ini=T["ini"], vd=T["vd"], dur=T["dur"], words=json.load(open("words.json")), terra=M["terra"], flags=M["flags"], sc=float(os.environ.get("SC", 1)))
B = subprocess.check_output("NODE_PATH=/home/claude/q28/node_modules /home/claude/q28/node_modules/.bin/esbuild mundo.js --bundle --format=iife --log-level=error", shell=True, text=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = b.new_page(viewport={"width": 400, "height": 700}); pg.on("console", lambda m: print("JS", m.text[:300]) if m.type == "error" else None); pg.on("pageerror", lambda e: print("ERRO", str(e)[:900]))
    pg.set_content("<body></body>"); pg.evaluate("d=>{window.DADOS=d}", dados); pg.add_script_tag(content=B); assert pg.evaluate("window.pronto") is True
    q = lambda i: base64.b64decode(pg.evaluate("i=>{draw(i);return pega(.94)}", i)); t0 = time.time()
    if sys.argv[1] == "folha":
        from PIL import Image; from texto import quadro
        ts = [float(x) for x in sys.argv[2].split(",")]; w = int(os.environ.get("LW", 270)); cs = int(os.environ.get("COLS", 8)); h = w * 16 // 9; im = Image.new("RGB", (w * min(cs, len(ts)), h * -(-len(ts) // cs)))
        for j, t in enumerate(ts): im.paste(quadro(Image.open(io.BytesIO(q(round(t * 30)))).convert("RGB").resize((1080, 1920)), t).resize((w, h), Image.LANCZOS), (j % cs * w, j // cs * h))
        im.save(sys.argv[3]); print("s/quadro", (time.time() - t0) / len(ts))
    else:
        a, n = int(sys.argv[1]), int(sys.argv[2]); N = round(T["dur"] * 30); i0, i1 = N * a // n, N * (a + 1) // n
        f = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-r", "30", "-i", "-", "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"p{a}.mp4"], stdin=subprocess.PIPE)
        for i in range(i0, i1):
            f.stdin.write(q(i))
            if (i - i0) % 90 == 0: print(i - i0, "/", i1 - i0, round(time.time() - t0), "s", flush=True)
        f.stdin.close(); f.wait(); print("fim")
    b.close()
