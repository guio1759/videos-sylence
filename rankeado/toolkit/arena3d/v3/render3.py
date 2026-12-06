# renderiza cada cena num segmento (2 processos em paralelo, PORT único por processo). uso: python3 render3.py [i1,i2,...]
import json, subprocess, sys, os, threading, queue
P = json.load(open(os.path.join(os.path.dirname(__file__), "plan3.json"))); C = P["cenas"]
OUT = "/tmp/claude-0/v3/seg"; os.makedirs(OUT, exist_ok=True)
sel = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [c["i"] for c in C]
q = queue.Queue()
for i in sorted(sel, key=lambda i: -C[i]["dur"] * (3 if C[i]["tipo"] in ("luta", "fuga", "pancadaria", "quedas", "teaser") else 1)): q.put(i)
def work(port):
    while True:
        try: i = q.get_nowait()
        except queue.Empty: return
        c = C[i]; env = dict(os.environ, START=str(c["t0"]), PORT=str(port))
        r = subprocess.run(["node", "captura.js", "v3/v3.html", str(c["dur"]), f"{OUT}/s_{i:02d}.mp4", "30"], cwd=os.path.dirname(os.path.abspath(__file__)) + "/..", env=env, capture_output=True, text=True)
        print(i, c["tipo"], "ok" if r.returncode == 0 else "ERRO " + r.stderr[-300:], [l for l in r.stdout.splitlines() if l.startswith("ERR")][:3], flush=True)
ts = [threading.Thread(target=work, args=(p,)) for p in (8821, 8822)]
[t.start() for t in ts]; [t.join() for t in ts]; print("FIM")
