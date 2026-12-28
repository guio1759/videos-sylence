# ttf -> json de fonte do three.js
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
class P(BasePen):
    def __init__(s, gs): super().__init__(gs); s.o = []
    def _moveTo(s, p): s.o += ["m", *p]
    def _lineTo(s, p): s.o += ["l", *p]
    def _qCurveToOne(s, c, p): s.o += ["q", *p, *c]
    def _curveToOne(s, a, b, p): s.o += ["b", *p, *a, *b]
def fonte(arq, chars="ABCDEFGHIJKLMNOPQRSTUVWXYZÃÉÇÓÊÁÍÕ0123456789?!:. "):
    f = TTFont(arq); gs = f.getGlyphSet(); cm = f.getBestCmap(); G = {}
    for c in chars:
        if ord(c) in cm: p = P(gs); g = gs[cm[ord(c)]]; g.draw(p); G[c] = {"ha": g.width, "o": " ".join(str(round(x) if not isinstance(x, str) else x) for x in p.o)}
    b = f["head"]; return {"glyphs": G, "resolution": b.unitsPerEm, "boundingBox": {"yMin": b.yMin, "yMax": b.yMax}, "underlineThickness": 50, "familyName": "x"}
