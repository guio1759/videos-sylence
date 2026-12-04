import cairo, sys; sys.path.insert(0, "/home/claude/rose2"); import rose as R
from PIL import Image, ImageDraw, ImageFont; import numpy as np
CW, CH = 480, 600; names = list(R.EXP); cols = 4; rows = 3
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW * cols, CH * rows); c = cairo.Context(s); c.set_source_rgb(.13, .12, .13); c.paint()
for i, n in enumerate(names):
    x, y = (i % cols) * CW, (i // cols) * CH
    c.save(); c.rectangle(x + 4, y + 4, CW - 8, CH - 8); c.clip(); c.set_source_rgb(.2, .19, .2) if R.EXP[n]["monster"] == 0 else c.set_source_rgb(.22, .08, .08); c.paint()
    R.draw(c, R.EXP[n], x + CW / 2, y + 250, 1.55, 0.4); c.restore()
a = np.ndarray((CH * rows, CW * cols, 4), np.uint8, s.get_data()).copy(); im = Image.fromarray(a[:, :, [2, 1, 0]]); d = ImageDraw.Draw(im)
f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 30)
for i, n in enumerate(names): d.text(((i % cols) * CW + CW / 2, (i // cols) * CH + CH - 34), n.upper(), font=f, fill=(255, 220, 60), anchor="mm")
im.save("/home/claude/rose2/Dona_Rose_ficha.png")
