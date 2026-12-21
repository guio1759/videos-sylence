import film as Fm; from eng import *; import cast2 as K, cairo
from PIL import Image, ImageDraw
v = V(1.0, 1280, 720); c = v.c; c.identity_matrix(); g = cairo.RadialGradient(900, 330, 40, 900, 330, 900)
for p, k in ((0, (.95, .16, .10)), (.35, (.55, .03, .08)), (1, (.06, 0, .05))): g.add_color_stop_rgb(p, *k)
c.set_source(g); c.paint()
# moldura do espelho
def arch(w, t, m=0): c.new_path(); c.move_to(905 - w, 760); c.line_to(905 - w, 250); c.curve_to(905 - w, t, 905 - w * .5, t, 905, t); c.curve_to(905 + w * .5, t, 905 + w, t, 905 + w, 250); c.line_to(905 + w, 760); c.close_path()
arch(362, -34); c.set_source_rgb(.10, .04, .02); c.fill(); arch(350, -24); g = cairo.LinearGradient(555, 0, 1255, 0); [g.add_color_stop_rgb(p, *k) for p, k in ((0, (.42, .22, .08)), (.5, (.85, .55, .22)), (1, (.36, .18, .07)))]; c.set_source(g); c.fill(); arch(308, 14); c.set_source_rgb(.10, .04, .02); c.fill()
arch(300, 20); c.save(); c.clip(); g = cairo.RadialGradient(905, 340, 30, 905, 340, 420); g.add_color_stop_rgb(0, .35, .75, .95); g.add_color_stop_rgb(.6, .06, .25, .42); g.add_color_stop_rgb(1, .01, .05, .12); c.set_source(g); c.paint()
K.face(c, "nair", "evil2", 905, 350, 2.25, 1.0, flip=True, evil=1, blink=False, pose="side"); c.restore()
s = 2.25; v.glow(905 + 33.5 * s, 350 - 13.5 * s, 210, (150, 225, 255), 1.0); v.glow(905 - 33.5 * s, 350 - 13.5 * s, 120, (255, 40, 10), .95)
sk = mix_ = K.mix(K.C.CFG["nair"]["skin"], (.75, .80, .86), .45)
K.palm(c, 655, 610, 1.75, sk, 1, -.12, old=True); K.palm(c, 1155, 610, 1.75, sk, -1, .12, old=True)
v.vig(.45, cx=.68, cy=.45)
_, w1, h1 = text_s("NÃO", "anton", 250, WHITE, 15); v.tx("NÃO", 285, 285, 195, WHITE, 16); v.tx("OLHE", 285, 285, 510, (255, 226, 0), 16)
Image.fromarray(v.out().copy()).save("/home/claude/esp/thumb.jpg", quality=93)
