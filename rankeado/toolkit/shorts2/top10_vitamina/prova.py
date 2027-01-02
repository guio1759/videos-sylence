from frutas import *
import time
s = skia.Surface(1600, 1500); c = s.getCanvas(); c.clear(cor("#7fd6e8")); t0 = time.time()
c.drawPaint(ret("#2b8fd8", (800, 700), (800, 1500), 18))
L = [("laranja", dict(cr=True, fala=.6)), ("carambola", {}), ("morango", dict(oculos=True)), ("manga", {}), ("kiwi", dict(espuma=.0)), ("mamao", {}), ("goiaba", dict(verme=1.)), ("mexerica", {}), ("caju", {}), ("caju", dict(rot=180)), ("acerola", dict(forte=True)), ("camu", {})]
for i, (n, k) in enumerate(L): globals()[n](c, 210 + i % 4 * 390, 260 + i // 4 * 440, 1.25, 1.2, **k)
letra(c, "CARAMBOLA!", 500, 1450, 130, "#ffe23a", "#ff6a00"); estouro(c, 1250, 1400, 110, "#ffffff", "#22b8e6"); letra(c, "61 mg", 1250, 1430, 80, "#ff3b4e", "#a80a35", f="l")
print(time.time() - t0); s.makeImageSnapshot().save("p.png")
