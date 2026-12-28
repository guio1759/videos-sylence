# contorno real de cada país -> bonequinho inflado (marching cubes) com UV da bandeira. -> formas.json
import json, base64, math, numpy as np
from scipy import ndimage as nd
from skimage import measure, draw
A = json.load(open("/tmp/ne.json")); PA = {"us": ("United States of America", .74, 1.0, 1), "cu": ("Cuba", .74, 1.35, 1), "br": ("Brazil", 1.0, 1.0, 1), "ru": ("Russia", .62, 1.15, 1), "cn": ("China", .95, 1.05, 1), "ir": ("Iran", 1.0, 1.0, 1)}
area = lambda r: abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2; out = {}
for k, (n, sx, sy, np_) in PA.items():
    f = next(f for f in A["features"] if f["properties"]["ADMIN"] == n); g = f["geometry"]; ps = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    r = np.array(max((p[0] for p in ps), key=area), float); la = math.radians(r[:, 1].mean()); r[:, 0] *= math.cos(la) * sx; r[:, 1] *= sy
    if k == 'cu': a = math.radians(24); r = r @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])   # endireita a ilha
    r -= (r.max(0) + r.min(0)) / 2; s = 150 / max(np.ptp(r[:, 0]), np.ptp(r[:, 1]) * 1.15); r *= s; w, h = np.ptp(r[:, 0]), np.ptp(r[:, 1]); M = 42; NX, NY = int(w) + 2 * M, int(h) + 2 * M
    U = 3; m = draw.polygon2mask((NX * U, NY * U), (r + [NX / 2, NY / 2]) * U).astype(float); m = nd.gaussian_filter(m, U * 1.5); m = nd.zoom(m, 1 / U, order=1); 
    if k == 'cu':   # corpo mais gordinho, mantendo a curva da ilha
        q = nd.distance_transform_edt(m < .5); m = nd.gaussian_filter((q < 19).astype(float), 3.2)
    b = m > .5; d = nd.distance_transform_edt(b); R = min(d.max(), 30) * .95; T = 21 if k != "cu" else 24
    hh = np.sqrt(np.clip(1 - (1 - np.clip(d / R, 0, 1)) ** 2, 0, 1)) * T; hh = nd.gaussian_filter(hh, 1.8) * np.clip(m * 2, 0, 1); NZ = 2 * T + 8; z = np.arange(NZ) - NZ / 2 + .5; vol = nd.gaussian_filter(hh[:, :, None] - np.abs(z)[None, None, :], .9)
    v, fa, _, _ = measure.marching_cubes(vol, 0.6, step_size=2 if k != "cu" else 1); v -= [v[:, 0].mean() * 0 + (v[:, 0].max() + v[:, 0].min()) / 2, v[:, 1].min(), NZ / 2 - .5]; e = 2.4 / np.ptp(v[:, 1]) if k != "cu" else 3.6 / np.ptp(v[:, 0]); v *= e
    if k in ("us", "ru") : v *= {"us": 1.05, "ru": 1.0}[k]
    uv = np.c_[(v[:, 0] - v[:, 0].min()) / np.ptp(v[:, 0]), v[:, 1] / v[:, 1].max()]; fa = fa[:, ::-1] if k else fa
    out[k] = {"v": base64.b64encode(v.astype("<f4").tobytes()).decode(), "f": base64.b64encode(fa.astype("<u4").tobytes()).decode(), "uv": base64.b64encode(uv.astype("<f4").tobytes()).decode(), "w": float(np.ptp(v[:, 0])), "h": float(v[:, 1].max())}; print(k, len(v), len(fa), round(out[k]["w"], 2), round(out[k]["h"], 2))
import cairosvg, os
out["flags"] = {f[:-4]: "data:image/png;base64," + base64.b64encode(cairosvg.svg2png(url=f"flags/{f}", output_width=800)).decode() for f in os.listdir("flags") if f.endswith(".svg")}
json.dump(out, open("formas.json", "w"))
