# mapa real (Natural Earth) + bandeiras (flag-icons) -> mapa.json
import json, base64, cairosvg, os
A = json.load(open("/tmp/ne.json")); B = json.load(open("/tmp/ne10.json")); out = []
def area(r): return abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2
def simp(r, d):
    o = [r[0]]
    for p in r[1:]:
        if abs(p[0] - o[-1][0]) + abs(p[1] - o[-1][1]) > d: o.append(p)
    return o
def pega(F, nomes, d, amin, box=(-128, -34, -56, 52)):
    for f in F["features"]:
        n = f["properties"]["ADMIN"]
        if (nomes and n not in nomes) or (not nomes and n in ("Cuba", "United States of America", "The Bahamas")): continue
        g = f["geometry"]; ps = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for p in ps:
            r = p[0]; cx = sum(q[0] for q in r) / len(r); cy = sum(q[1] for q in r) / len(r)
            if not (box[0] < cx < box[1] and box[2] < cy < box[3]) or area(r) < amin: continue
            s = simp(r, d)
            if len(s) > 4: out.append([n, [[round(a, 3), round(b, 3)] for a, b in s]])
pega(B, ("Cuba", "The Bahamas"), .035, .004); pega(A, ("United States of America",), .12, .03, (-128, -60, 20, 52)); pega(A, None, .16, .04)
fl = {f[:-4]: "data:image/png;base64," + base64.b64encode(cairosvg.svg2png(url=f"flags/{f}", output_width=480)).decode() for f in os.listdir("flags") if f.endswith(".svg")}
json.dump({"terra": out, "flags": fl}, open("mapa.json", "w")); print(len(out), os.path.getsize("mapa.json"))
