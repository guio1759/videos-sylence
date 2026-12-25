import skia, math
import render as R
from render import *
sf = skia.Surface(1920, 1080); c = sf.getCanvas()
def corte(): q = skia.Path(); q.moveTo(900, 0); q.lineTo(1920, 0); q.lineTo(1920, 1080); q.lineTo(1130, 1080); q.close(); return q
rays(c, 3, ("#FF7A1F", "#FFA04D"), 620, 640, 18); dots(c, 0, INK, 34)
im = img("muralha"); c.save(); c.clipPath(corte(), True); s = 1.02 * max(1100 / im.width(), 1080 / im.height())
cm = skia.ColorFilters.Matrix([1.25, 0, 0, 0, .0, 0, 1.2, 0, 0, .0, 0, 0, 1.05, 0, 0, 0, 0, 0, 1, 0]); c.drawImageRect(im, skia.Rect.MakeXYWH(1920 - im.width() * s * 1.0 + 60, 1080 - im.height() * s, im.width() * s, im.height() * s), SMP, skia.Paint(ColorFilter=cm)); c.restore()
q = skia.Path(); q.moveTo(900, 0); q.lineTo(1130, 1080); c.drawPath(q, pt(CREAM, 255, True, 26)); c.drawPath(q, pt(INK, 60, True, 4))
# a Lua (Terra vista da Lua) como selo redondo
t = img("terra"); c.save(); q = skia.Path(); q.addCircle(1640, 270, 205); c.clipPath(q, True); s = 1180 / t.width(); c.drawImageRect(t, skia.Rect.MakeXYWH(1640 - t.width() * s * .575, 270 - t.height() * s * .49, t.width() * s, t.height() * s), SMP); c.restore(); c.drawCircle(1640, 270, 205, pt(INK, 255, True, 30)); c.drawCircle(1640, 270, 205, pt(CREAM, 255, True, 14))
robot(c, 420, 1475, 2.75, 1.13, "culpado", 0, 415, (.9, -.2), "idle", NO, 0.02)
with At(c, 955, 918, 1, -4): text(c, "É LOROTA?", 0, 0, "b", 276, SUN, out=INK, ow=30); 
sf.makeImageSnapshot().save("/tmp/claude-0/th.png", skia.kPNG)
from PIL import Image
Image.open("/tmp/claude-0/th.png").convert("RGB").resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=92)
