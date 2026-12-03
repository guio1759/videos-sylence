import sys; sys.path.insert(0, "/home/claude/cs"); import render as R
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
W, H = 1280, 720
bg = Image.open("img/thumb_bg1.jpg").convert("RGB").resize((800, 800))
c = Image.new("RGB", (W, H), (5, 8, 14)); c.paste(bg, (W - 800 + 60, -50))
c = ImageEnhance.Contrast(c).enhance(1.15)
a = np.array(c).astype(np.float32); x = np.linspace(0, 1, W)[None, :, None]
g = np.clip((x - 0.25) / 0.35, 0, 1); a = a * (0.18 + 0.82 * g); c = Image.fromarray(a.astype(np.uint8))
d = ImageDraw.Draw(c)
FA = R.F_ANTON
def T(xy, t, s, col, sw=8): d.text(xy, t, font=R.font(FA, s), fill=col, stroke_width=sw, stroke_fill=(0, 0, 0), anchor="lm")
T((40, 250), "NÃO RESPONDA", 128, (250, 250, 250))
T((40, 400), "ESSE ÁUDIO", 150, (232, 28, 36))
n = R.notif_img("Vó Cida", "Mensagem de voz · 0:17", 640).rotate(3, expand=True, resample=Image.BICUBIC)
c.paste(n, (40, 520), n)
c.save("out/thumb.jpg", quality=92); print("ok")
