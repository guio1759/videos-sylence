"""Thumb v2 Empire Math #6 — fundo gerado no Canva a partir da foto real da loja (Ajay Suresh, CC BY 2.0): última noite da loja
(faixas STORE CLOSING, fita, CLOSED). Texto curto e gigante à esquerda, no padrão dos outliers do nicho (2–3 palavras + pergunta)."""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np
FD = "/home/claude/vs/assets/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, int(s))
W, H = 1280, 720
bg = Image.open("/home/claude/em/out/bgA.png").convert("RGB").resize((W, H))
# escurece só a faixa da esquerda para o texto
g = np.clip(1 - np.linspace(0, 1, W) / 0.42, 0, 1) ** 1.5
mask = Image.fromarray((g[None, :].repeat(H, 0) * 170).astype(np.uint8), "L")
bg.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), mask)
img = bg.convert("RGBA"); d = ImageDraw.Draw(img)
variant = sys.argv[1] if len(sys.argv) > 1 else "A"
def glow_text(xy, s, f, fill, stroke=14):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.text(xy, s, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 10, stroke_fill=(0, 0, 0, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(img).text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
if variant == "A":
    glow_text((34, 150), "$93M", F("Anton-Regular.ttf", 250), (255, 214, 0))
    f2 = F("Anton-Regular.ttf", 112); s2 = "ON ITSELF?"; tw = f2.getlength(s2)
    d = ImageDraw.Draw(img); d.rectangle((34, 452, 34 + tw + 44, 452 + 140), fill=(214, 18, 32))
    d.text((56, 452 + 70), s2, font=f2, fill=(255, 255, 255), anchor="lm")
    # seta vermelha à mão do texto até a placa CLOSED
    import math
    pts = [(34 + tw + 60, 500), (640, 470), (760, 372)]
    n = 30; cur = []
    for k in range(n + 1):
        t = k / n; x = (1-t)**2*pts[0][0] + 2*(1-t)*t*pts[1][0] + t*t*pts[2][0]; y = (1-t)**2*pts[0][1] + 2*(1-t)*t*pts[1][1] + t*t*pts[2][1]; cur.append((x, y))
    d.line(cur, fill=(0, 0, 0), width=20, joint="curve"); d.line(cur, fill=(255, 40, 50), width=12, joint="curve")
    a = math.atan2(cur[-1][1] - cur[-3][1], cur[-1][0] - cur[-3][0]); L = 40; x1, y1 = cur[-1]
    for da in (2.5, -2.5): d.line((x1, y1, x1 + L*math.cos(a+da), y1 + L*math.sin(a+da)), fill=(255, 40, 50), width=12)
else:
    glow_text((34, 120), "$2B", F("Anton-Regular.ttf", 250), (255, 255, 255))
    f2 = F("Anton-Regular.ttf", 150); glow_text((34, 410), "GONE.", f2, (255, 40, 50))
out = sys.argv[2] if len(sys.argv) > 2 else f"/home/claude/em/out/thumb2_{variant}.jpg"
img.convert("RGB").save(out, quality=92); print(out)
