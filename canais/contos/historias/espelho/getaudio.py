import json, sys, base64, re
p, out = sys.argv[1], sys.argv[2]
arr = json.load(open(p)); txt = "".join(x.get("text", "") for x in arr)
try:
    d = json.loads(txt)
except Exception:
    d = None
def find(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("audio", "audioBase64", "base64", "data") and isinstance(v, str) and len(v) > 1000: return v
            r = find(v)
            if r: return r
    if isinstance(o, list):
        for v in o:
            r = find(v)
            if r: return r
b64 = find(d) if d else None
if not b64:
    m = max(re.findall(r'[A-Za-z0-9+/=]{5000,}', txt), key=len); b64 = m
raw = base64.b64decode(b64); open(out, "wb").write(raw)
meta = {k: v for k, v in (d.get("data", d) if isinstance(d, dict) else {}).items() if not (isinstance(v, str) and len(v) > 300)} if d else {}
print(out, len(raw), str(meta)[:300])
