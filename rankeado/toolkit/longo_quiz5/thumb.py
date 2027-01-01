from base import *
import desenhos as DZ, sys
sf = skia.Surface(1280, 720); c = sf.getCanvas(); c.scale(1280 / W, 1280 / W)
c.save(); c.clipPath(path([(-10, -10), (1040, -10), (880, 1090), (-10, 1090)]), True); DZ.raios(c, .6, "#FFC21A", "#FFD657", 470, 620, 12); c.restore()
c.save(); c.clipPath(path([(1040, -10), (1930, -10), (1930, 1090), (880, 1090)]), True); DZ.raios(c, .6, "#E0261B", "#F04236", 1450, 620, 12); c.restore()
c.drawLine(1040, -10, 880, 1090, pt(INK, 255, True, 46)); c.drawLine(1040, -10, 880, 1090, pt("#FFFFFF", 255, True, 26))
with At(c, 450, 1150, 2.25, -3): ovo(c, 0, 0, 1, .35, "choque", .95, (1, .1), "cintura")
with At(c, 1470, 1150, 2.15, 3): galinha(c, 0, 0, 1, .6, "brava2", (-1, .1), "cintura", bico=1)
with At(c, 960, 165, 1, -2.5):
    text(c, "QUEM VEIO 1º?", 0, 0, "b", 268, "#FFFFFF", out=INK, ow=30)
sf.makeImageSnapshot().save("thumb.jpg", skia.kJPEG, 92)
