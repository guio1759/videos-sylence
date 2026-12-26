from objetos import *
import cenas
sf = skia.Surface(1920, 1080); c = sf.getCanvas()
grad(c, "#070B28", "#2A1E86"); [c.drawCircle(rnd(i) * W, rnd(i, 1) * 760, 2 + 3.5 * rnd(i, 2), pt("#FFFFFF", 230)) for i in range(120)]
raios(c, 1500, 380, "#6F5BFF", 1.2, 46, 16)
terra(c, 1400, 1890, 1100, 3)
coluna(c, 1500, 520, 400, 90, bot=850); 
# pilha saindo da Terra
porco(c, 1490, 505, 1.94, .3, "medo", "capacete", olha=(-.7, .9))
text(c, "R$ 1", 80, 235, "b", 270, "#FFFFFF", "l", out=INK, ow=26)
text(c, "TRILHÃO", 70, 520, "b", 270, SUN, "l", out=INK, ow=30, mw=1080)
with At(c, 560, 830, 1, -4): rr(c, -480, -115, 960, 230, 40, RED, 12, shd=16); text(c, "COMPRA O QUÊ?", 0, 0, "b", 128, "#FFFFFF", mw=860)
sf.makeImageSnapshot().save("/tmp/th.png", skia.kPNG)
from PIL import Image
Image.open("/tmp/th.png").convert("RGB").resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=93)
