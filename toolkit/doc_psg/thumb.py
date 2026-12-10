import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); sys.path.insert(0, "/home/claude/videos-sylence/toolkit/doc_psg")
from sylence_brand import *
import cenas as CN
from PIL import Image, ImageDraw, ImageFilter
W, H = 1280, 720
im = bg(W, H, 2.0, (0.72, 0.45), VERMELHO, 0.35)
psg = CN.L("PSG", 470); g = Image.new("RGBA", (psg.width + 120, psg.height + 120), (0, 0, 0, 0)); g.paste((255, 60, 60, 200), (60, 60), psg.split()[3]); g = g.filter(ImageFilter.GaussianBlur(28)); im.alpha_composite(g, (930 - g.width // 2, 330 - g.height // 2)); im.alpha_composite(psg, (930 - psg.width // 2, 330 - psg.height // 2))
d = ImageDraw.Draw(im)  # rachadura
pts = [(860, 120), (905, 230), (880, 300), (950, 390), (915, 470), (985, 560)]
d.line(pts, fill=(10, 10, 10), width=16); d.line(pts, fill=CREME, width=5)
cut = CN.abel_cut().copy(); cut.thumbnail((430, 430)); im.alpha_composite(cut, (60, H - cut.height))
pal = CN.L("PAL", 170); im.alpha_composite(pal, (500, H - 200))
t1 = title("DÁ PRA", 120, CREME); t2 = title("DERRUBAR?", 150, AMARELO)
im.alpha_composite(t1, (40, 10)); im.alpha_composite(t2, (30, 120))
d.ellipse((790, 175, 1075, 485), outline=VERMELHO, width=10)
im.convert("RGB").save(sys.argv[1], quality=92); print("ok")
