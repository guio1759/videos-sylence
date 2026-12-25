# ilustrações próprias (sem foto de pessoa real; sem foto livre do placar/palavra)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
FD = "/home/claude/fonts/"
def F(n, s): return ImageFont.truetype(FD + n, s)
W, H = 1600, 1000
def paper(c=(236, 228, 210)):
    im = Image.new("RGB", (W, H), c); d = ImageDraw.Draw(im); r = random.Random(1)
    for _ in range(9000):
        x, y = r.randrange(W), r.randrange(H); v = r.randint(-14, 8)
        d.point((x, y), fill=tuple(max(0, min(255, a + v)) for a in c))
    return im
# 1) pessoa mais alta: régua + silhueta 2,72 m × pessoa média 1,73 m × porta 2,10 m
im = paper(); d = ImageDraw.Draw(im)
base = 900; px = 300 / 1.0  # 1 m = 300 px
for cm in range(0, 301, 10):
    y = base - cm * 3; L = 40 if cm % 50 == 0 else 20
    d.line((90, y, 90 + L, y), fill=(40, 40, 40), width=3)
    if cm % 50 == 0: d.text((140, y), f"{cm/100:.1f} m".replace(".", ","), font=F("BebasNeue-Regular.ttf", 40), fill=(40, 40, 40), anchor="lm")
d.line((90, base, 1520, base), fill=(40, 40, 40), width=6)
def pessoa(cx, h, col):
    s = h * 300 / 8.0  # unidade = 1/8 da altura
    top = base - h * 300
    d.ellipse((cx - s * 0.5, top, cx + s * 0.5, top + s), fill=col)
    d.rounded_rectangle((cx - s * 0.9, top + s * 1.05, cx + s * 0.9, top + s * 4.1), int(s * 0.4), fill=col)
    d.rounded_rectangle((cx - s * 0.8, top + s * 3.8, cx - s * 0.1, base), int(s * 0.3), fill=col)
    d.rounded_rectangle((cx + s * 0.1, top + s * 3.8, cx + s * 0.8, base), int(s * 0.3), fill=col)
    d.rounded_rectangle((cx - s * 1.25, top + s * 1.2, cx - s * 0.85, top + s * 3.9), int(s * 0.2), fill=col)
    d.rounded_rectangle((cx + s * 0.85, top + s * 1.2, cx + s * 1.25, top + s * 3.9), int(s * 0.2), fill=col)
d.rectangle((420, base - 210 * 3, 640, base), outline=(110, 80, 50), width=14); d.ellipse((600, base - 330, 620, base - 310), fill=(110, 80, 50))
d.text((530, base - 210 * 3 - 40), "PORTA 2,10 m", font=F("BebasNeue-Regular.ttf", 46), fill=(110, 80, 50), anchor="mm")
pessoa(860, 1.73, (120, 125, 140)); d.text((860, base - 1.73 * 300 - 40), "1,73 m", font=F("Anton-Regular.ttf", 50), fill=(90, 95, 110), anchor="mm")
pessoa(1220, 2.72, (200, 40, 50)); d.line((1060, base - 816, 1520, base - 816), fill=(200, 40, 50), width=4)
d.text((1330, base - 816 + 55), "2,72 m", font=F("Anton-Regular.ttf", 70), fill=(200, 40, 50), anchor="mm")
im.save("fotos/ilu_alto.jpg", quality=92)
# 2) 100 m: pista vista de cima + cronômetro 9.58
im = Image.new("RGB", (W, H), (190, 70, 55)); d = ImageDraw.Draw(im)
for j in range(9): d.line((0, 120 + j * 95, W, 120 + j * 95), fill=(245, 245, 245), width=8)
for j in range(8): d.text((60, 167 + j * 95), str(j + 1), font=F("Anton-Regular.ttf", 60), fill=(245, 245, 245), anchor="mm")
d.line((1450, 120, 1450, 880), fill=(245, 245, 245), width=14)
for j in range(16):
    for i in range(2): d.rectangle((1464 + i * 24, 120 + j * 48, 1488 + i * 24, 144 + j * 48), fill=(20, 20, 20) if (i + j) % 2 == 0 else (245, 245, 245))
cx, cy, R = 760, 500, 330
d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(25, 27, 40), outline=(230, 230, 235), width=24)
d.rectangle((cx - 40, cy - R - 70, cx + 40, cy - R + 5), fill=(230, 230, 235))
for a in range(60):
    ang = a / 60 * 2 * math.pi; r0 = R - 40 if a % 5 else R - 70
    d.line((cx + r0 * math.sin(ang), cy - r0 * math.cos(ang), cx + (R - 22) * math.sin(ang), cy - (R - 22) * math.cos(ang)), fill=(230, 230, 235), width=4 if a % 5 else 8)
d.text((cx, cy + 10), "9,58", font=F("Anton-Regular.ttf", 230), fill=(255, 214, 90), anchor="mm")
d.text((cx, cy + 170), "SEGUNDOS", font=F("BebasNeue-Regular.ttf", 70), fill=(230, 230, 235), anchor="mm")
im.save("fotos/ilu_bolt.jpg", quality=92)
# 3) placar 149 x 0
im = Image.new("RGB", (W, H), (18, 24, 20)); d = ImageDraw.Draw(im)
for j in range(0, H, 60): d.line((0, j, W, j), fill=(26, 34, 28), width=2)
d.rounded_rectangle((120, 180, 1480, 820), 40, fill=(12, 12, 14), outline=(90, 90, 100), width=14)
for x in range(160, 1460, 26):
    for y in (210, 790): d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 200, 60))
d.text((450, 300), "ADEMA", font=F("Anton-Regular.ttf", 80), fill=(240, 240, 240), anchor="mm")
d.text((1150, 300), "EMYRNE", font=F("Anton-Regular.ttf", 80), fill=(240, 240, 240), anchor="mm")
d.text((450, 560), "149", font=F("Anton-Regular.ttf", 300), fill=(255, 70, 50), anchor="mm")
d.text((800, 560), "×", font=F("Anton-Regular.ttf", 160), fill=(200, 200, 200), anchor="mm")
d.text((1150, 560), "0", font=F("Anton-Regular.ttf", 300), fill=(255, 70, 50), anchor="mm")
d.text((800, 740), "FIM DE JOGO · 2002", font=F("BebasNeue-Regular.ttf", 60), fill=(255, 200, 60), anchor="mm")
im.save("fotos/ilu_placar.jpg", quality=92)
# 4) a palavra: peças de tabuleiro
im = paper((40, 90, 70)); d = ImageDraw.Draw(im)
def tiles(word, y, sz, col):
    n = len(word); gap = 4; x0 = (W - n * (sz + gap)) / 2
    for i, ch in enumerate(word):
        x = x0 + i * (sz + gap)
        d.rounded_rectangle((x + 3, y + 5, x + sz + 3, y + sz + 5), 6, fill=(20, 30, 25))
        d.rounded_rectangle((x, y, x + sz, y + sz), 6, fill=col)
        d.text((x + sz / 2, y + sz / 2 + 2), ch, font=F("Anton-Regular.ttf", int(sz * 0.7)), fill=(40, 30, 20), anchor="mm")
tiles("ANTICONSTITUCIONALISSIMAMENTE", 240, 48, (240, 225, 190))
d.text((W / 2, 340), "29 LETRAS", font=F("Anton-Regular.ttf", 70), fill=(255, 214, 90), anchor="mm")
w = "PNEUMOULTRAMICROSCOPICOSSILICOVULCANOCONIÓTICO"
tiles(w[:23], 520, 60, (240, 225, 190)); tiles(w[23:], 590, 60, (240, 225, 190))
d.text((W / 2, 730), "46 LETRAS", font=F("Anton-Regular.ttf", 90), fill=(255, 214, 90), anchor="mm")
im.save("fotos/ilu_palavra.jpg", quality=92)
print("ok", len("ANTICONSTITUCIONALISSIMAMENTE"), len(w))
