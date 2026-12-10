import sys, json; sys.path.insert(0, "/home/claude/em")
import engine as E, roteiro as RT
from PIL import Image
E.PH.update(RT.PHOTOS); E.END_Q = RT.END_Q
T = json.load(open("/home/claude/em/out/timeline.json")); tl = T["tl"]
ts = [float(x) for x in sys.argv[1:]]; ims = []
for tt in ts:
    sc = next((s for s in tl if s["t0"] <= tt < s["t1"]), tl[-1]); spec = tuple(sc["spec"])
    im = E.frame(spec, tt - sc["t0"], sc["t1"] - sc["t0"], tt, sc["chap"], sc["bg"], "")
    if tt < tl[0]["t1"] - 0.3: im = E.hook0(im, RT.HOOK0)
    ims.append(im.resize((480, 270)))
c = Image.new("RGB", (480 * 4, 270 * ((len(ims) + 3) // 4)))
for k, im in enumerate(ims): c.paste(im, ((k % 4) * 480, (k // 4) * 270))
c.save("/home/claude/em/out/sheet.jpg", quality=85); print("ok")
