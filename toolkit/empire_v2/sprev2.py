import sys, json; sys.path.insert(0, "/home/claude/em")
import engine as E, roteiro as RT, shorts_rot as SR_
from PIL import Image
E.setsize(1080, 1920); E.PH.update(RT.PHOTOS)
for sid in sys.argv[1:]:
    rec = [s for s in SR_.SHORTS if s[0] == sid][0]; _, when, title, ph, sents = rec
    sj = json.load(open(f"/home/claude/em/shorts/{sid}/segs.json")); segs = sj["segs"]; tot = sj["total"] + 0.8
    ims = []
    for i, (spec, txt) in enumerate(sents):
        a = 0 if i == 0 else segs[i]["t0"] - 0.1; b = tot if i == len(sents) - 1 else segs[i + 1]["t0"] - 0.1
        if spec[0] == "end": spec = ("big", "FULL STORY", "full breakdown on the channel")
        t = (b - a) * 0.6 if i else 0.6
        if i == 0 and spec[0] == "count": t = 2.0
        bgp = ph if spec[0] in ("quote",) else None
        im = E.frame(tuple(spec), t, b - a, a + t, "", bgp)
        if i == 0: im = E.hook0(im, SR_.HOOKS[sid])
        ims.append(im.resize((270, 480)))
    c = Image.new("RGB", (270 * len(ims), 480))
    for k, im in enumerate(ims): c.paste(im, (k * 270, 0))
    c.save(f"/tmp/claude-0/prev_{sid}.jpg", quality=85); print(sid, "ok")
