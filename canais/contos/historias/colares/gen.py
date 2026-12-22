"""Arte com FLUX.2 klein 4B (Cloudflare): texto + até 4 imagens de referência (mantém personagem/cenário). ~104 neurons por 1024x1024 (cota grátis 10.000/dia, zera 21:00 BRT)."""
import base64, json, os, sys, subprocess, concurrent.futures as cf
S = os.path.expanduser("~/.secrets/"); acc = open(S + "cf_account").read().strip(); tok = open(S + "cf_token").read().strip()
D = "/home/claude/col/"
def gen(prompt, out, w=1344, h=768, refs=(), model="flux-2-klein-4b", steps=None, force=False):
    p = D + out
    if os.path.exists(p) and not force: return out
    cmd = ["curl", "-s", "-m", "180", f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/{model}", "-H", "@-", "--form-string", f"prompt={prompt}", "--form-string", f"width={w}", "--form-string", f"height={h}"]
    if steps: cmd += ["--form-string", f"steps={steps}"]
    for i, r in enumerate(refs):
        q = f"/tmp/claude-0/ref_{os.path.basename(out)}_{i}.jpg"; subprocess.run(["convert", D + r, "-resize", "512x512", "-quality", "92", q]) if not r.startswith("/") else None
        cmd += ["-F", f"input_image_{i}=@{q}"]
    r = subprocess.run(cmd, input=f"Authorization: Bearer {tok}\n", capture_output=True, text=True).stdout
    try: b = base64.b64decode(json.loads(r)["result"]["image"]); open(p, "wb").write(b); return out
    except Exception: return "ERR " + out + " " + r[:300]
def many(jobs, n=4):
    with cf.ThreadPoolExecutor(n) as ex:
        for f in [ex.submit(gen, *a, **k) for a, k in jobs]: print(f.result(), flush=True)
