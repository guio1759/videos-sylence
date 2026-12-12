"""Cenas do longo MALDIÇÃO DO MUNDIAL (registradas em SCN). Assinatura: f(img, t, dur, T).
Sistema declarativo: SP(fundo, *elementos). Elemento = E(gatilho, imagem, x, y, rot, modo)."""
from __main__ import *  # noqa
import __main__ as M
import glob
from gfx import panel
cx, cy = W / 2, H / 2
GR = (30, 160, 80); DK = (12, 14, 20); PGREEN = (90, 230, 130)
def clamp(u, a=0.0, b=1.0): return max(a, min(b, u))

# ---------- fotos ----------
PH = {}
for _d in ("/home/claude/long13/fotos2", "/home/claude/long13/fotos"):
    for _f in sorted(glob.glob(_d + "/*.jpg")):
        _k = os.path.basename(_f)[:-4]
        if not _k.startswith("logo_"): PH[_k] = _f; M.P[_k] = _f
def has(k): return k in PH
def alt(*ks):
    for k in ks:
        if has(k): return k
    return None

TINTBG = {"c0": "jassim", "c1": "rio_time", "c2": None, "c3": "educ", "c4": "pal2022", "c5": "linc", "c6": "jassim", "c7": "rio_taca"}
@functools.lru_cache(16)
def _tb(key, tint):
    if key and has(key): im = cover(photo(key), 1.08).filter(ImageFilter.GaussianBlur(26)).convert("RGBA")
    else: im = M._grad(*PAL_["navy"]).copy()
    return Image.blend(im, Image.new("RGBA", (W, H), TINT[tint] + (255,)), 0.74)
def tbg(img, tint, T, key=None):
    bp = _tb(key or TINTBG.get(M.S.cid), tint); off = int(18 * math.sin(T * 0.15))
    img.paste(bp, (off - 18, 0)); img.alpha_composite(vig(110))

# ---------- elementos ----------
class E:
    def __init__(self, trig, im, x, y, rot=0, mode="pop", sh=0, dur=0.3):
        self.trig, self.im, self.x, self.y, self.rot, self.mode, self.sh, self.dur = trig, im, x, y, rot, mode, sh, dur
    def t0(self):
        tr = self.trig
        if isinstance(tr, (int, float)): return tr
        if isinstance(tr, tuple): return M.S.wt(M.S.i, tr[0], tr[1], 0.5) - 0.15
        return M.S.wt(M.S.i, tr, 0, 0.5) - 0.15
    def draw(self, img, t):
        t0 = self.t0(); im = self.im() if callable(self.im) else self.im
        if t < t0: return
        x = self.x + (shake(t, t0 + 0.1, self.sh) if self.sh else 0)
        if self.mode == "slide": slide(img, im, x, self.y, t, t0, -500, 0.4)
        elif self.mode == "slideR": slide(img, im, x, self.y, t, t0, 500, 0.4)
        elif self.mode == "fade": paste(img, im, x, self.y, ease((t - t0) / 0.5), 1.0, self.rot)
        else: pop(img, im, x, self.y, t, t0, self.dur, self.rot)

def SP(bg, *els, post=None):
    def f(img, t, d, T):
        kind = bg[0]
        if kind == "photo":
            key = alt(*bg[1]) if isinstance(bg[1], tuple) else (bg[1] if has(bg[1]) else None)
            if key: kb(img, key, t, d, bg[2] if len(bg) > 2 else "color", dim=bg[3] if len(bg) > 3 else 120, blur=bg[4] if len(bg) > 4 else 0)
            else: tbg(img, bg[5] if len(bg) > 5 else "navy", T)
        elif kind == "tint": tbg(img, bg[1], T, bg[2] if len(bg) > 2 else None)
        for e in els: e.draw(img, t)
        if post: post(img, t, d, T)
    return f

def reg(name, fn): SCN[name] = fn
def Tx(s, size=90, col=WHITE, f="anton", st=6): return tx(s, size, col, f, st)
def Ch(s, size=50, fg=INK, bg=AMB): return chip(s, size, fg, bg)
def St(s, size=120, col=RED): return stamp(s, size, col)
def Lg(k, h=220): return crest(k, h)
def Nm(n, sub, w=720, col=GR): return namecard(n, sub, w, col)
def Sc(a, b, ga, gb, sz=130, sub=None): return scorebox(a, b, ga, gb, sz, sub)
def Dt(s, sz=46): return datestamp(s, sz)

@functools.lru_cache(32)
def cutout(key, h, outline=True):
    from rembg import remove, new_session
    src = PH[key]; cp = src + ".cut.png"
    if not os.path.exists(cp):
        r = remove(Image.open(src).convert("RGB"), session=new_session("u2net")); r.save(cp)
    im = Image.open(cp).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox())
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    if not outline: return im
    a = im.getchannel("A").filter(ImageFilter.MaxFilter(11)); o = Image.new("RGBA", (im.width + 20, im.height + 20), (0, 0, 0, 0))
    st = Image.new("RGBA", im.size, (255, 255, 255, 255)); st.putalpha(a); o.alpha_composite(st, (10, 10)); o.alpha_composite(im, (10, 10)); return o

@functools.lru_cache(32)
def _pol(key, w): return polaroid(key, w)
def Pol(key, w=560, rot=0):
    return _pol(key, w) if has(key) else Ch(key.upper(), 50)

def credit_for(key):
    try: M.S.cred = fotos_cc.credito(PH[key])
    except Exception: pass

