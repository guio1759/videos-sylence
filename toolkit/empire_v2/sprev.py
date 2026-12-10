import sys, json; sys.path.insert(0, "/home/claude/em")
import engine as E, roteiro as RT, shorts_rot as SR_
from PIL import Image
E.setsize(1080, 1920); E.PH.update(RT.PHOTOS)
rec = SR_.SHORTS[0]; _, when, title, ph, sents = rec
sj = json.load(open("/home/claude/em/shorts/s1/segs.json")); segs = sj["segs"]; tot = sj["total"] + 0.8
ims = []
for i, (spec, txt) in enumerate(sents):
    a = 0 if i == 0 else segs[i]["t0"] - 0.1; b = tot if i == len(sents) - 1 else segs[i + 1]["t0"] - 0.1
    if spec[0] == "end": spec = ("big", "FULL STORY", "full breakdown on the channel")
    t = min(2.2, (b - a) * 0.8); bgp = ph if spec[0] in ("quote",) else None
    ims.append(E.frame(tuple(spec), t, b - a, a + t, "", bgp).resize((270, 480)))
c = Image.new("RGB", (270 * len(ims), 480))
for k, im in enumerate(ims): c.paste(im, (k * 270, 0))
c.save("/tmp/claude-0/sprev.jpg")
