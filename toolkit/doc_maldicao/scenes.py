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


# =====================================================================
# helpers deste vídeo

def quote_card(lines, size=64):
    f = F("anton", size); wmax = max(f.getlength(l) for l in lines) + 140; h = int(len(lines) * size * 1.3 + 120)
    im = Image.new("RGBA", (int(wmax), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, wmax, h), 30, fill=(245, 240, 230, 240)); d.rectangle((0, 0, 18, h), fill=GR)
    for k, l in enumerate(lines): d.text((80, 60 + k * size * 1.3), l, font=f, fill=INK)
    return im
NIC = None
@functools.lru_cache(32)
def _fitcard(key, mw, mh):
    im = photo(key).copy(); r = min(mw / im.width, mh / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    b = 10; c = Image.new("RGBA", (im.width + 2 * b, im.height + 2 * b), (245, 245, 240, 255)); c.paste(im, (b, b))
    s = Image.new("RGBA", (c.width + 80, c.height + 80), (0, 0, 0, 0)); ImageDraw.Draw(s).rectangle((40, 50, c.width + 40, c.height + 50), fill=(0, 0, 0, 160))
    s = s.filter(ImageFilter.GaussianBlur(16)); s.alpha_composite(c, (40, 40)); return s
@functools.lru_cache(16)
def _blurbg(key):
    im = cover(photo(key), 1.1).filter(ImageFilter.GaussianBlur(30)).convert("RGBA")
    return Image.blend(im, Image.new("RGBA", (W, H), (8, 10, 16, 255)), 0.55)
def pfbg(img, key, t, d, x=cx, y=480, mw=1100, mh=700, label=None, rot=0):
    """foto INTEIRA num cartão sobre fundo desfocado da própria foto (nunca corta rosto)"""
    if not has(key): tbg(img, "navy", t); return
    img.paste(_blurbg(key), (0, 0)); img.alpha_composite(vig(90))
    sc = 1.0 + 0.04 * min(1, t / max(d, 1))
    paste(img, _fitcard(key, mw, mh), x, y, ease(t / 0.35), sc, rot)
    if label: pop(img, Ch(label, 40, WHITE, DK), x, y + mh / 2 * sc + 20 if False else min(y + _fitcard(key, mw, mh).height / 2 * sc - 10, 880), t, 0.25)
    credit_for(key)
def PS(key, *els, x=cx, y=480, mw=1100, mh=700, label=None):
    def f(img, t, d, T):
        pfbg(img, key, t, d, x, y, mw, mh, label)
        for e in els: e.draw(img, t)
    return f
def KB(key, *els, mode="color", dim=130):
    return SP(("photo", key, mode, dim, 0, "navy"), *els)

YEARS = [("1951", "c1"), ("1999", "c2"), ("2021", "c3"), ("2022", "c4"), ("2025", "c5"), ("2026", "c6")]
def hud(img, name, t):
    cid = M.S.cid
    if name.startswith("cap") or cid in ("c0", "c7"): return
    idx = [c for _, c in YEARS].index(cid)
    p = panel(6 * 112 + 20, 70, (12, 14, 20, 215), 20); d = ImageDraw.Draw(p)
    for k, (y, c) in enumerate(YEARS):
        x0 = 10 + k * 112; col = AMB if k == idx else ((150, 150, 150) if k > idx else WHITE)
        d.text((x0 + 56, 35), y, font=F("anton", 40), fill=col, anchor="mm")
        if k < idx and k > 0: d.line((x0 + 14, 18, x0 + 98, 52), fill=RED, width=6)
        if k == idx: d.rectangle((x0 + 12, 58, x0 + 100, 64), fill=AMB)
    paste(img, p, W - 380, 62, 0.95)

def bigx(img, t, t0, x, y, s=260):
    if t < t0: return
    u = ease((t - t0) / 0.25); dr = ImageDraw.Draw(img); r = s / 2 * u
    dr.line((x - r, y - r, x + r, y + r), fill=RED, width=26); dr.line((x + r, y - r, x - r, y + r), fill=RED, width=26)

def penrow(seq, n, sz=74):
    """seq: lista de (nome, ok) ; desenha bolinhas verdes/vermelhas"""
    w = len(seq) * (sz + 18) + 20; im = Image.new("RGBA", (w, sz + 20), (0, 0, 0, 0))
    for k, (nm, ok) in enumerate(seq[:n]): im.alpha_composite(xmark(sz, ok), (10 + k * (sz + 18), 10))
    return im

# =====================================================================
# COLD OPEN
def _o1(img, t, d, T):
    tbg(img, "navy", T, "jassim")
    tm = M.S.wt(M.S.i, "cento", 0, 0.0)
    paste(img, odometer(120, 3, 260, t - tm + 0.35, 0.8, start=87), cx, 280, 1.0)
    paste(img, Tx("MINUTOS SEM GOL", 100, WHITE), cx, 450, 1.0)
    tp = M.S.wt(M.S.i, "pênaltis", 0, 1.5) - 0.15
    pop(img, St("PÊNALTIS", 130, AMB), cx, 620, t, tp, 0.3, -4)
    tu = M.S.wt(M.S.i, "última", 0, 3) - 0.15
    if t > tu:
        pop(img, Lg("PAL", 150), 640, 800, t, tu); bigx(img, t, M.S.wt(M.S.i, "mãos", 0, 4) - 0.1, 640, 800, 200)
        pop(img, Ch("ÚLTIMA COBRANÇA: DEFENDIDA", 46, WHITE, RED), 1220, 800, t, tu + 0.2)
reg("o1", _o1)
reg("o2", SP(("photo", "jassim", "color", 150, 0, "navy"),
             E(0.0, Dt("HOJE • DOHA, CATAR", 54), cx, 150), E("mamelodi", Sc("PAL", "MAM", 0, 0, 140, "COPA INTERCONTINENTAL • SEMIFINAL"), cx, 430, sh=12),
             E("cinco", Ch("PÊNALTIS: MAMELODI 5 x 4", 60, WHITE, RED), cx, 640, sh=10), E("eliminou", St("ELIMINADO", 110, RED), cx, 810, -4)))
reg("o2b", SP(("tint", "navy", "jassim"),
              E("goleiro", Nm("RONWEN WILLIAMS", "GOLEIRO DO MAMELODI", 760, (240, 200, 40)), cx, 220),
              E("duas", Tx("2 DEFESAS", 150, GOLD), cx, 420, sh=10),
              E("gustavo", Ch("GUSTAVO GÓMEZ", 56, WHITE, RED), 620, 640), E(("felipe", 0), Ch("FELIPE ANDERSON", 56, WHITE, RED), 1300, 640),
              E(("felipe", 0), St("A DECISIVA", 90, AMB), 1300, 800, -4)))
def _o3(img, t, d, T):
    tbg(img, "gray", T, "jassim")
    pop(img, Ch("A FINAL QUE TODO MUNDO IMAGINAVA", 50, INK, WHITE), cx, 170, t, 0.0)
    pop(img, Lg("PAL", 240), 640, 470, t, 0.1); pop(img, Tx("x", 110, AMB), cx, 470, t, 0.2); pop(img, Lg("PSG", 240), 1280, 470, t, 0.3)
    bigx(img, t, M.S.wt(M.S.i, "não", 0, 3) - 0.1, cx, 470, 520)
    pop(img, St("NÃO VAI ACONTECER", 110, RED), cx, 780, t, M.S.wt(M.S.i, "acontecer", 0, 3.5) - 0.2, 0.3, -3)
reg("o3", _o3)
def _o4(img, t, d, T):
    tbg(img, "red", T, "jassim")
    pop(img, Tx("NÃO É NOVIDADE", 110, WHITE), cx, 150, t, 0.0)
    pts = [("TÓQUIO", "1999", "tóquio"), ("CATAR", "2021", "catar"), ("ABU DHABI", "2022", "abu"), ("FILADÉLFIA", "2025", "filadélfia"), ("DOHA", "2026", "doha")]
    for k, (c, y, kw) in enumerate(pts):
        t0 = M.S.wt(M.S.i, kw, 0, 1 + k) - 0.15; x = 260 + k * 350
        pop(img, St(y, 90, RED if k < 4 else AMB), x, 420, t, t0, 0.3, (-4, 3, -2, 4, -3)[k])
        pop(img, Tx(c, 58, WHITE), x, 560, t, t0 + 0.05)
        bigx(img, t, t0 + 0.4, x, 420, 150)
reg("o4", _o4)
reg("o5", SP(("tint", "gray", "rio_taca"),
             E("mundo", Tx("O MUNDO EM JOGO", 140, WHITE), cx, 380, -2, sh=10), E("alguma", St("ALGUMA COISA ACONTECE", 100, RED), cx, 620, 3)))
def _o6(img, t, d, T):
    pfbg(img, "rio_taca", t, d, 1450, 480, 520, 700)
    pop(img, Tx("A MALDIÇÃO", 150, WHITE), 620, 300, t, 0.1)
    pop(img, Tx("DO MUNDIAL", 120, GOLD), 620, 450, t, 0.3)
    pop(img, Ch("1951: O TÍTULO QUE A FIFA NÃO CONTA", 44, INK, AMB), 620, 620, t, M.S.wt(M.S.i, "mil", 0, 3) - 0.2)
    pop(img, Ch("2026: O GOLEIRO DE HOJE", 44, WHITE, RED), 620, 730, t, M.S.wt(M.S.i, "goleiro", 0, 6) - 0.2)
reg("o6", _o6)
def _o7(img, t, d, T):
    tbg(img, "navy", T, "jassim")
    box = Image.new("RGBA", (420, 300), (0, 0, 0, 0)); bd = ImageDraw.Draw(box); bd.rounded_rectangle((0, 0, 420, 300), 30, outline=AMB, width=8)
    bd.text((210, 150), "?", font=F("anton", 220), fill=AMB, anchor="mm")
    pop(img, box, cx, 400, t, 0.1)
    pop(img, Ch("O NÚMERO QUE EXPLICA TUDO", 56, INK, AMB), cx, 650, t, M.S.wt(M.S.i, "número", 0, 1) - 0.2)
    pop(img, St("REVELAÇÃO NO FIM DO VÍDEO", 80, RED), cx, 800, t, M.S.wt(M.S.i, "fica", 0, 2.5) - 0.2, 0.3, -3)
reg("o7", _o7)

# =====================================================================
# CAP 1 — 1951
reg("cap1", lambda img, t, d, T: chapter_card(img, t, T, 1, "A TAÇA QUE NÃO CONTA", "rio_taca", "sepia"))
reg("r1", PS("rio_time", E(0.0, Tx("75 ANOS ATRÁS", 110, WHITE), cx, 140), E("rio", Dt("RIO DE JANEIRO • JULHO DE 1951", 56), cx, 860), x=cx, y=510, mw=900, mh=500))
reg("r2", SP(("tint", "sepia", "rio_time"),
             E("maracanaço", Ch("UM ANO DEPOIS DO MARACANAÇO", 50, WHITE, DK), cx, 160), E("copa", Tx("COPA RIO", 190, GOLD), cx, 340),
             E("oito", Tx("8 CLUBES", 110, WHITE), 640, 560), E("sete", Tx("7 PAÍSES", 110, WHITE), 1280, 560),
             E("europa", Ch("EUROPA x AMÉRICA DO SUL", 56, INK, AMB), cx, 740)))
reg("r3", SP(("tint", "sepia", "rio_time"),
             E(0.0, Ch("FASE DE GRUPOS • PACAEMBU", 50, WHITE, DK), cx, 160),
             E("três", Ch("PALMEIRAS 3 x 0 NICE", 66, INK, WHITE), cx, 380, mode="slide"),
             E("dois", Ch("PALMEIRAS 2 x 1 ESTRELA VERMELHA", 66, INK, WHITE), cx, 540, mode="slide")))
reg("r3b", SP(("tint", "red", "rio_time"),
              E("juventus", Sc("PAL", "JUV", 0, 4, 140), cx, 400, sh=16), E("surra", St("A SURRA", 140, RED), cx, 720, -5)))
reg("r3c", SP(("tint", "sepia", "rio_time"),
              E(0.0, Ch("SEMIFINAL", 56, WHITE, DK), cx, 160), E("vasco", Sc("VAS", "PAL", 1, 2, 115), 560, 450), E("zero", Sc("VAS", "PAL", 0, 0, 115), 1360, 450),
              E("elimina", St("CLASSIFICADO", 110, GR), cx, 720, -3)))
reg("r4", SP(("tint", "sepia", "rio_time"),
             E(0.0, Ch("A FINAL", 60, INK, AMB), cx, 140), E("juventus", Lg("JUV", 220), cx, 360),
             E("goleado", Ch("A MESMA DO 4 x 0, 10 DIAS ANTES", 52, WHITE, RED), cx, 560),
             E("primeiro", Sc("PAL", "JUV", 1, 0, 115, "JOGO 1"), cx, 760)))
def _r5(img, t, d, T):
    pfbg(img, "rio_liminha", t, d, 1480, 470, 360, 620, "LIMINHA")
    pop(img, Ch("JOGO 2 • MARACANÃ", 52, INK, AMB), 680, 180, t, 0.0)
    pop(img, odometer(100093, 6, 120, t - 0.3, 1.0), 680, 360, t, 0.3)
    pop(img, Tx("TORCEDORES", 70, WHITE), 680, 480, t, 0.5)
    pop(img, Sc("JUV", "PAL", 2, 2, 105), 680, 680, t, M.S.wt(M.S.i, "dois", 0, 3) - 0.15)
    pop(img, St("GOL DECISIVO", 80, GR), 1480, 820, t, M.S.wt(M.S.i, "liminha", 0, 5) - 0.2, 0.3, -4)
reg("r5", _r5)
def _r6(img, t, d, T):
    pfbg(img, "rio_time", t, d, cx, 430, 1200, 640)
    pop(img, Dt("22/07/1951", 56), cx, 120, t, 0.0)
    pop(img, St("CAMPEÃO", 150, GOLD), cx, 800, t, M.S.wt(M.S.i, "campeão", 0, 2) - 0.2, 0.3, -4)
reg("r6", _r6)
reg("r7", PS("rio_taca", E("taça", St("A MAIOR DISCUSSÃO", 100, RED), cx, 800, -3), x=cx, y=440, mw=900, mh=700))
def _r8(img, t, d, T):
    pfbg(img, "rio_ata", t, d, 1400, 480, 560, 760)
    pop(img, Dt("2014", 70), 600, 220, t, 0.0)
    pop(img, Ch("ATA DO COMITÊ EXECUTIVO DA FIFA", 42, WHITE, DK), 600, 360, t, M.S.wt(M.S.i, "ata", 0, 1) - 0.2)
    pop(img, quote_card(["“PRIMEIRA COMPETIÇÃO", "MUNDIAL DE CLUBES”"], 58), 600, 560, t, M.S.wt(M.S.i, "primeira", 0, 3) - 0.2, 0.3, -2)
    pop(img, St("PALMEIRAS COMEMORA", 70, GR), 600, 780, t, M.S.wt(M.S.i, "comemorou", 0, 5) - 0.2, 0.3, -3)
reg("r8", _r8)
reg("r9", SP(("tint", "navy"),
             E(0.0, Dt("OUTUBRO DE 2017 • CONSELHO DA FIFA", 50), cx, 140), E("campeão", Tx("CAMPEÃO MUNDIAL É:", 100, WHITE), cx, 300),
             E("intercontinental", Ch("COPA INTERCONTINENTAL 1960–2004", 60, INK, AMB), cx, 480, mode="slide"),
             E(("mundial", 1), Ch("MUNDIAL DE CLUBES DA FIFA", 60, INK, WHITE), cx, 640, mode="slideR")))
reg("r9b", SP(("tint", "gray"),
              E(0.0, Ch("LISTA OFICIAL DE CAMPEÕES MUNDIAIS DA FIFA", 48, WHITE, DK), cx, 200), E("palmeiras", Lg("PAL", 260), cx, 480),
              E("nome", St("FORA DA LISTA", 120, RED), cx, 760, -4, sh=12)))
def _r10(img, t, d, T):
    tbg(img, "gray", T, "rio_taca")
    pop(img, Ch("COPA RIO 1951", 60, INK, AMB), cx, 160, t, 0.0); bigx(img, t, 0.4, cx, 160, 160)
    pop(img, Tx("“O PALMEIRAS", 140, WHITE), cx, 440, t, M.S.wt(M.S.i, "provocação", 0, 2) - 0.1, 0.3, -2)
    pop(img, Tx("NÃO TEM MUNDIAL”", 140, RED), cx, 610, t, M.S.wt(M.S.i, "não", 0, 3) - 0.2, 0.3, 2)
reg("r10", _r10)
reg("r11", SP(("tint", "navy"),
              E("ganhar", Ch("MISSÃO: GANHAR UM TORNEIO QUE A FIFA CONTA", 48, INK, AMB), cx, 260),
              E("quarenta", Tx("48 ANOS DEPOIS…", 160, WHITE), cx, 520, -2, sh=10)))

# =====================================================================
# CAP 2 — 1999
reg("cap2", lambda img, t, d, T: chapter_card(img, t, T, 2, "TÓQUIO", None))
reg("t1", SP(("tint", "navy"),
             E(0.0, Dt("30/11/1999", 70), cx, 300), E("estádio", Tx("ESTÁDIO NACIONAL", 140, WHITE), cx, 500), E("tóquio", Ch("TÓQUIO • JAPÃO", 60, INK, AMB), cx, 680)))
reg("t2", SP(("tint", "green"),
             E("palmeiras", Lg("PAL", 280), cx, 400), E("libertadores", Ch("CAMPEÃO DA LIBERTADORES", 56, INK, AMB), cx, 680),
             E("cali", Sc("PAL", "CAL", "", "", 80, "FINAL NOS PÊNALTIS"), cx, 840)))
reg("t2a", SP(("tint", "green"),
              E(0.0, Tx("1ª LIBERTADORES", 150, GOLD), cx, 400), E("história", Ch("DA HISTÓRIA DO CLUBE", 60, INK, WHITE), cx, 600)))
def _t2b(img, t, d, T):
    tbg(img, "red", T, "keane")
    pop(img, Lg("MUN", 260), cx, 330, t, 0.0)
    for k, (s, kw) in enumerate((("CAMPEONATO INGLÊS", "campeonato"), ("COPA DA INGLATERRA", "copa"), ("CHAMPIONS LEAGUE", "champions"))):
        pop(img, Ch(s, 46, INK, WHITE), 380 + k * 580, 600, t, M.S.wt(M.S.i, kw, 0, 1 + k) - 0.2)
    pop(img, St("TRÍPLICE COROA", 120, GOLD), cx, 790, t, M.S.wt(M.S.i, "tríplice", 0, 4) - 0.2, 0.3, -3)
reg("t2b", _t2b)
reg("t2c", SP(("tint", "navy"),
              E(0.0, Lg("PAL", 230), 560, 360), E(0.1, Tx("x", 100, AMB), cx, 360), E(0.2, Lg("MUN", 230), 1360, 360),
              E("cinquenta", Tx("53.372 PESSOAS", 100, WHITE), cx, 620), E("jogo", Ch("JOGO ÚNICO • TÍTULO MUNDIAL", 54, INK, AMB), cx, 780)))
reg("t3", lambda img, t, d, T: (tbg(img, "navy", T),
    pop(img, odometer(35, 2, 200, t, 0.6), 380, 380, t, 0.0), pop(img, Tx("MIN", 70, AMB), 380, 520, t, 0.2),
    pop(img, pitch(1000, 580, t, [(0.45, 0.92), (0.7, 0.9), (0.86, 0.78), (0.9, 0.45)], M.S.wt(M.S.i, "cruza", 0, 2) - 0.6, 1.0), 1220, 440, t, 0.1),
    pop(img, Nm("GIGGS", "PASSA PELO JÚNIOR BAIANO", 760, (200, 30, 40)), 1220, 820, t, M.S.wt(M.S.i, "giggs", 0, 1) - 0.2)))
def _t4(img, t, d, T):
    tk = M.S.wt(M.S.i, "roy", 0, 3) - 0.2
    if t < tk:
        if has("marcos"): pfbg(img, "marcos", t, d, cx, 430, 700, 620, "MARCOS • GOLEIRO DO PALMEIRAS")
        else: tbg(img, "navy", T); pop(img, Nm("MARCOS", "GOLEIRO DO PALMEIRAS", 700), cx, 420, t, 0.0)
        pop(img, St("NÃO SEGURA", 120, RED), cx, 800, t, M.S.wt(M.S.i, "segura", 0, 1.5) - 0.2, 0.3, -4)
    else:
        pfbg(img, "keane", t - tk, d, 1350, 470, 520, 700, "ROY KEANE (FOTO DE 2014)")
        pop(img, St("GOL", 200, RED), 600, 420, t, M.S.wt(M.S.i, "empurra", 0, 4) - 0.1, 0.3, -6)
        pop(img, Ch("SOZINHO", 60, INK, AMB), 600, 650, t, M.S.wt(M.S.i, "sozinho", 0, 3.5) - 0.2)
reg("t4", _t4)
reg("t5", SP(("tint", "red", "keane"), E(0.0, Sc("PAL", "MUN", 0, 1, 150, "TÓQUIO • 1999"), cx, 420, sh=14), E("fica", St("FIM", 140, RED), cx, 760, -4)))
reg("t6", SP(("tint", "navy"), E("giggs", Nm("RYAN GIGGS", "MELHOR EM CAMPO", 700, (200, 30, 40)), cx, 360),
             E("carro", St("GANHOU UM CARRO", 110, AMB), cx, 620, -3)))
def _t7(img, t, d, T):
    if has("marcos"): pfbg(img, "marcos", t, d, 1400, 470, 560, 700, "MARCOS (FOTO DE 2010)")
    else: tbg(img, "green", T)
    pop(img, Tx("SÃO MARCOS", 120, GOLD), 620, 320, t, 0.1)
    pop(img, Ch("HERÓI DA LIBERTADORES 1999", 46, INK, WHITE), 620, 480, t, M.S.wt(M.S.i, "herói", 0, 1) - 0.2)
    pop(img, St("O LANCE DO JOGO", 90, RED), 620, 660, t, M.S.wt(M.S.i, "lance", 0, 3) - 0.2, 0.3, -3)
reg("t7", _t7)
reg("t8", SP(("tint", "navy"), E("esperar", Tx("+ DE 20 ANOS", 180, WHITE), cx, 400, -2), E("chance", Ch("ATÉ A PRÓXIMA CHANCE", 60, INK, AMB), cx, 620)))

# =====================================================================
# CAP 3 — 2021
reg("cap3", lambda img, t, d, T: chapter_card(img, t, T, 3, "O PRIMEIRO CATAR", "educ", "gray"))
def _q1(img, t, d, T):
    pfbg(img, "abel1", t, d, 1440, 480, 520, 720, "ABEL FERREIRA")
    pop(img, Dt("FEVEREIRO DE 2021", 56), 640, 200, t, 0.0)
    pop(img, Ch("PANDEMIA", 56, WHITE, RED), 640, 330, t, M.S.wt(M.S.i, "pandemia", 0, 1) - 0.2)
    pop(img, Tx("MUNDIAL", 140, WHITE), 640, 520, t, M.S.wt(M.S.i, "mundial", 0, 3) - 0.2)
    pop(img, Ch("COMO CAMPEÃO DA LIBERTADORES", 44, INK, AMB), 640, 700, t, M.S.wt(M.S.i, "campeão", 0, 5) - 0.2)
reg("q1", _q1)
reg("q1b", SP(("tint", "green"),
              E(0.0, Sc("PAL", "SAN", 1, 0, 130, "MARACANÃ • 30/01/2021"), cx, 340), E("breno", Nm("BRENO LOPES", "GOL NOS ACRÉSCIMOS", 720), cx, 620),
              E("oito", St("8 DIAS ANTES DA ESTREIA", 90, AMB), cx, 820, -3)))
reg("q2", SP(("photo", "educ", "color", 150, 0, "navy"),
             E(0.0, Ch("SEMIFINAL • EDUCATION CITY, DOHA", 50, WHITE, DK), cx, 150), E("tigres", Lg("TIG", 260), cx, 430),
             E("méxico", Ch("TIGRES • MÉXICO", 56, INK, WHITE), cx, 640), E("fácil", St("O MAIS FÁCIL?", 110, AMB), cx, 800, -4)))
def _q3(img, t, d, T):
    tp = M.S.wt(M.S.i, "gignac", 0, 2) - 0.2
    if has("gignac") and t > tp: pfbg(img, "gignac", t - tp, d, 1420, 470, 520, 700, "GIGNAC (FOTO DE 2008)")
    else: tbg(img, "red", T, "educ")
    pop(img, Ch("2º TEMPO", 56, WHITE, DK), 620, 200, t, 0.0)
    pop(img, St("PÊNALTI", 140, RED), 620, 400, t, M.S.wt(M.S.i, "pênalti", 0, 1) - 0.2, 0.3, -4)
    pop(img, Sc("PAL", "TIG", 0, 1, 100), 620, 680, t, M.S.wt(M.S.i, "um", 0, 3) - 0.15)
reg("q3", _q3)
reg("q4", SP(("tint", "red", "educ"),
             E(0.0, Sc("PAL", "TIG", 0, 1, 140, "FIM DE JOGO"), cx, 330), E("concacaf", Ch("1º CLUBE DA CONCACAF NUMA FINAL DE MUNDIAL", 46, INK, WHITE), cx, 600),
             E("reage", St("ELIMINADO NA ESTREIA", 100, RED), cx, 780, -3)))
reg("q5", SP(("tint", "navy", "educ"),
             E(0.0, Ch("DISPUTA DO 3º LUGAR", 56, WHITE, DK), cx, 150), E("al", Sc("PAL", "AHL", 0, 0, 130), cx, 400),
             E("pênaltis", Ch("PÊNALTIS: AL AHLY 3 x 2", 66, WHITE, RED), cx, 680, sh=10)))
reg("q5b", SP(("tint", "gray"),
              E("técnico", Ch("TÉCNICO DO AL AHLY", 52, WHITE, DK), cx, 160), E("pitso", Tx("PITSO MOSIMANE", 140, WHITE), cx, 340),
              E("ex", Lg("MAM", 190), cx, 540), E("ex", Ch("EX-TÉCNICO DO MAMELODI SUNDOWNS", 50, INK, AMB), cx, 720), E("guarda", St("GUARDA ESSE NOME", 76, RED), cx, 840, -3)))
reg("q6", SP(("tint", "red"), E(0.0, St("4º LUGAR", 200, AMB), cx, 400, -4, sh=14), E("zoeira", Ch("E A ZOEIRA DOBRA", 64, INK, WHITE), cx, 660)))
reg("q7", SP(("tint", "green"), E("ano", Tx("UM ANO DEPOIS…", 140, WHITE), cx, 380), E("final", St("FINAL", 160, GOLD), cx, 620, -4)))

# =====================================================================
# CAP 4 — 2022
reg("cap4", lambda img, t, d, T: chapter_card(img, t, T, 4, "ABU DHABI", "pal2022", "gray"))
reg("a0", SP(("tint", "green"),
             E(0.0, Dt("FEVEREIRO DE 2022 • EMIRADOS ÁRABES", 50), cx, 150), E("bicampeão", Tx("BICAMPEÃO DA AMÉRICA", 120, GOLD), cx, 340),
             E("flamengo", Sc("PAL", "FLA", 2, 1, 105, "MONTEVIDÉU • 2021"), cx, 620)))
def _a0b(img, t, d, T):
    if has("veiga"): pfbg(img, "veiga", t, d, 1450, 470, 420, 560, "RAPHAEL VEIGA • MUNDIAL 2022")
    else: tbg(img, "green", T)
    pop(img, Ch("SEMIFINAL", 56, WHITE, DK), 640, 180, t, 0.0)
    pop(img, Sc("PAL", "AHL", 2, 0, 110), 640, 420, t, M.S.wt(M.S.i, "dois", 0, 1.5) - 0.2)
    pop(img, Ch("VEIGA • DUDU", 60, INK, AMB), 640, 660, t, M.S.wt(M.S.i, "raphael", 0, 3) - 0.2)
reg("a0b", _a0b)
reg("a1", SP(("tint", "navy", "pal2022"),
             E(0.0, Dt("12/02/2022", 66), cx, 300), E("estádio", Tx("ESTÁDIO MOHAMMED BIN ZAYED", 100, WHITE), cx, 480), E("abu", Ch("ABU DHABI", 60, INK, AMB), cx, 650)))
def _a2(img, t, d, T):
    pfbg(img, "pal2022", t, d, cx, 400, 1000, 580)
    pop(img, Sc("PAL", "CHE", 0, 0, 68, "FINAL • 12/02/2022"), 560, 860, t, M.S.wt(M.S.i, "chelsea", 0, 2) - 0.2)
    pop(img, Ch("TÉCNICO: THOMAS TUCHEL", 44, INK, WHITE), 1380, 860, t, M.S.wt(M.S.i, "tuchel", 0, 4) - 0.3)
reg("a2", _a2)
reg("a3", SP(("tint", "red", "pal2022"), E(0.0, Ch("2º TEMPO", 56, WHITE, DK), cx, 180), E("lukaku", Sc("PAL", "CHE", 0, 1, 140), cx, 420, sh=14),
             E("lukaku", Nm("LUKAKU", "CHELSEA", 560, (30, 60, 160)), cx, 720)))
def _a4(img, t, d, T):
    if has("veiga"): pfbg(img, "veiga", t, d, 1450, 470, 420, 560, "RAPHAEL VEIGA")
    else: tbg(img, "green", T)
    pop(img, St("PÊNALTI", 120, GR), 640, 240, t, M.S.wt(M.S.i, "pênalti", 0, 1) - 0.2, 0.3, -4)
    tv = M.S.wt(M.S.i, "empata", 0, 3) - 0.15
    pop(img, Sc("PAL", "CHE", 1 if t > tv else 0, 1, 100), 640 + shake(t, tv, 14), 520, t, 0.2)
    pop(img, Ch("64' VEIGA", 56, INK, AMB), 640, 760, t, tv)
reg("a4", _a4)
reg("a5", SP(("tint", "navy", "pal2022"), E(0.0, Ch("PRORROGAÇÃO", 66, WHITE, DK), cx, 260), E("aguenta", Sc("PAL", "CHE", 1, 1, 130), cx, 480),
             E("pênaltis", St("OS PÊNALTIS ESTÃO CHEGANDO…", 80, AMB), cx, 760, -3)))
def _a6(img, t, d, T):
    th = M.S.wt(M.S.i, "havertz", 0, 3) - 0.2
    if has("havertz") and t > th: pfbg(img, "havertz", t - th, d, 1450, 470, 420, 680, "HAVERTZ (FOTO DE 2020)")
    else: tbg(img, "red", T)
    tp = M.S.wt(M.S.i, "cento", 0, 0.2)
    pop(img, odometer(117, 3, 200, t - tp, 0.7), 640, 300, t, tp); pop(img, Tx("MINUTOS", 70, AMB), 640, 460, t, tp + 0.2)
    td = M.S.wt(M.S.i, "dois", 0, 5) - 0.15
    pop(img, Sc("PAL", "CHE", 1, 2 if t > td else 1, 100), 640 + shake(t, td, 16), 700, t, M.S.wt(M.S.i, "pênalti", 0, 2) - 0.2)
reg("a6", _a6)
def _a7(img, t, d, T):
    tbg(img, "gray", T, "pal2022")
    tm = 0.1; pop(img, odometer(3, 1, 300, t, 0.5), cx, 340, t, tm)
    pop(img, Tx("MINUTOS", 100, WHITE), cx, 540, t, 0.3)
    pop(img, Ch("PRA LEVAR PROS PÊNALTIS", 60, INK, AMB), cx, 720, t, M.S.wt(M.S.i, "pênaltis", 0, 2) - 0.3)
reg("a7", _a7)
reg("a8", SP(("tint", "red"), E(0.0, Lg("CHE", 300), cx, 380), E("carrasco", St("O CARRASCO", 140, RED), cx, 680, -4, sh=12),
             E("três", Ch("E ELE IA VOLTAR…", 56, INK, WHITE), cx, 840)))

# =====================================================================
# CAP 5 — 2025
reg("cap5", lambda img, t, d, T: chapter_card(img, t, T, 5, "FILADÉLFIA", "linc", "gray"))
reg("f1", SP(("tint", "navy", "linc"),
             E(0.0, Dt("JULHO DE 2025", 60), cx, 160), E("novo", Tx("NOVO MUNDIAL DE CLUBES", 120, WHITE), cx, 360),
             E("trinta", Tx("32 TIMES", 130, GOLD), cx, 560), E("estados", Ch("ESTADOS UNIDOS", 60, INK, AMB), cx, 740)))
reg("f2", SP(("tint", "green", "linc"),
             E(0.0, Ch("FASE DE GRUPOS: PASSOU", 54, INK, AMB), cx, 160), E("botafogo", Sc("PAL", "BOT", 1, 0, 130, "OITAVAS • PRORROGAÇÃO"), cx, 440),
             E("paulinho", Nm("PAULINHO", "GOL DA CLASSIFICAÇÃO", 680), cx, 760)))
def _f2b(img, t, d, T):
    tbg(img, "red", T, "linc")
    pop(img, Ch("QUARTAS DE FINAL", 56, WHITE, DK), cx, 160, t, 0.0)
    pop(img, Lg("PAL", 220), 600, 450, t, 0.1); tc = M.S.wt(M.S.i, "chelsea", 0, 3) - 0.2
    pop(img, Tx("x", 100, AMB), cx, 450, t, tc); pop(img, Lg("CHE", 260), 1320, 450, t, tc)
    pop(img, St("DE NOVO ELE", 120, RED), cx, 760, t, tc + 0.2, 0.3, -4)
reg("f2b", _f2b)
reg("f3", SP(("photo", "linc", "color", 130, 0, "navy"), E(0.0, Dt("04/07/2025", 60), cx, 200), E("lincoln", Tx("LINCOLN FINANCIAL FIELD", 110, WHITE), cx, 470), E("filadélfia", Ch("FILADÉLFIA • EUA", 56, INK, AMB), cx, 650)))
reg("f4", SP(("tint", "red", "linc"), E(0.1, Tx("MIN", 70, AMB), 420, 560),
             E("cole", Nm("COLE PALMER", "CHELSEA", 640, (30, 60, 160)), 1250, 360), E("um", Sc("PAL", "CHE", 0, 1, 100), 1250, 640, sh=12),
             post=lambda img, t, d, T: pop(img, odometer(16, 2, 200, t, 0.7), 420, 420, t, 0.0)))
def _f5(img, t, d, T):
    pfbg(img, "estevao", t, d, 1450, 470, 480, 700, "ESTÊVÃO")
    pop(img, Ch("2º TEMPO", 56, WHITE, DK), 640, 200, t, 0.0)
    pop(img, Ch("JÁ VENDIDO AO CHELSEA", 50, INK, AMB), 640, 380, t, M.S.wt(M.S.i, "vendido", 0, 2) - 0.2)
    te = M.S.wt(M.S.i, "empata", 0, 4) - 0.15
    pop(img, Sc("PAL", "CHE", 1, 1, 100), 640 + shake(t, te, 14), 620, t, te)
reg("f5", _f5)
def _f6(img, t, d, T):
    tbg(img, "red", T, "linc")
    pop(img, Ch("38' DO 2º TEMPO", 56, WHITE, DK), cx, 170, t, 0.0)
    pop(img, pitch(900, 420, t, [(0.6, 0.3), (0.85, 0.42), (0.93, 0.55), (0.99, 0.5)], M.S.wt(M.S.i, "desvia", 0, 1) - 0.4, 0.8), cx, 440, t, 0.1)
    tg = M.S.wt(M.S.i, "gol", 0, 3) - 0.2
    pop(img, St("GOL CONTRA", 120, RED), cx, 440, t, tg, 0.3, -5)
    pop(img, Sc("PAL", "CHE", 1, 2, 90), cx, 790, t, M.S.wt(M.S.i, "dois", 0, 4) - 0.2)
reg("f6", _f6)
def _f7(img, t, d, T):
    tbg(img, "gray", T)
    for k, (yr, kw) in enumerate((("ABU DHABI 2022", ("duas", 0)), ("FILADÉLFIA 2025", ("duas", 1)))):
        t0 = M.S.wt(M.S.i, kw[0], kw[1], 0.5 + k) - 0.2
        pop(img, Sc("PAL", "CHE", 1, 2, 95, yr), 520 + 880 * k, 380, t, t0)
    pop(img, St("2 x O CHELSEA", 100, RED), cx, 680, t, M.S.wt(M.S.i, "chelsea", 0, 1) - 0.2, 0.3, -3)
    pop(img, Ch("GOL DECISIVO NO FIM", 56, INK, AMB), cx, 830, t, M.S.wt(M.S.i, "fim", 0, 4) - 0.3)
reg("f7", _f7)
reg("f8", SP(("tint", "green", "jassim"), E(0.0, Dt("DEZEMBRO DE 2026", 60), cx, 160), E("tetracampeão", Tx("TETRA DA AMÉRICA", 130, GOLD), cx, 340),
             E("psg", Lg("PSG", 230), cx, 590), E("esperando", Ch("ESPERANDO NA FINAL", 56, INK, AMB), cx, 790)))

# =====================================================================
# CAP 6 — 2026
reg("cap6", lambda img, t, d, T: chapter_card(img, t, T, 6, "DOHA", "jassim", "gray"))
def _d0(img, t, d, T):
    tbg(img, "navy", T, "jassim")
    pop(img, Ch("COPA INTERCONTINENTAL 2026 • O CAMINHO", 50, INK, AMB), cx, 160, t, 0.0)
    for k, (lg, kw) in enumerate((("TOL", "toluca"), ("MAM", "mamelodi"), ("PSG", "psg"))):
        x = 420 + 540 * k; t0 = M.S.wt(M.S.i, kw, 0, 1 + k) - 0.2
        pop(img, Lg(lg, 230), x, 470, t, t0); pop(img, Ch(("ESTREIA", "SEMIFINAL", "FINAL")[k], 46, WHITE, DK), x, 680, t, t0 + 0.1)
        if k < 2 and t > t0 + 0.3: ImageDraw.Draw(img).line((x + 150, 470, x + 390, 470), fill=AMB, width=10)
reg("d0", _d0)
reg("d1", SP(("tint", "green", "jassim"), E(0.0, Sc("PAL", "TOL", 2, 1, 130, "ESTREIA • DERBY DAS AMÉRICAS"), cx, 380),
             E("ramón", Nm("RAMÓN SOSA", "GOL DECISIVO", 680), cx, 700)))
def _d2(img, t, d, T):
    kb(img, "jassim", t, d, dim=140)
    pop(img, Ch("SEMIFINAL • ESTÁDIO JASSIM BIN HAMAD", 48, WHITE, DK), cx, 150, t, 0.0)
    pop(img, Lg("MAM", 260), 640, 470, t, M.S.wt(M.S.i, "mamelodi", 0, 2) - 0.2)
    pop(img, Ch("ÁFRICA DO SUL", 50, INK, AMB), 640, 700, t, M.S.wt(M.S.i, "áfrica", 0, 3) - 0.2)
    pop(img, Nm("MIGUEL CARDOSO", "TÉCNICO PORTUGUÊS", 640, (240, 200, 40)), 1340, 520, t, M.S.wt(M.S.i, "técnico", 0, 4) - 0.2)
reg("d2", _d2)
reg("d3", SP(("tint", "navy", "jassim"), E(0.0, Ch("PRIMEIROS MINUTOS", 56, WHITE, DK), cx, 160),
             E("faz", Tx("GOL DO SOSA?", 150, WHITE), cx, 380, sh=10), E("anulado", St("ANULADO", 150, RED), cx, 600, -5, sh=14),
             E("impedimento", Ch("IMPEDIMENTO", 60, INK, AMB), cx, 790)))
def _d4(img, t, d, T):
    tbg(img, "navy", T, "jassim")
    pop(img, Nm("RONWEN WILLIAMS", "CAPITÃO DA ÁFRICA DO SUL", 780, (240, 200, 40)), cx, 180, t, 0.0)
    tf = M.S.wt(M.S.i, "flaco", 0, 3) - 0.3
    if has("flaco") and t > tf: pop(img, _fitcard("flaco", 330, 420), 420, 590, t, tf, 0.3, -3); pop(img, Ch("FLACO LÓPEZ", 40, WHITE, DK), 420, 840, t, tf); credit_for("flaco")
    for k, (s, kw) in enumerate((("FLACO LÓPEZ", "flaco"), ("RAMÓN SOSA", "sosa"), ("VITOR ROQUE", "vitor"))):
        t0 = M.S.wt(M.S.i, kw, 0, 3 + k) - 0.2
        pop(img, Ch("DEFESA: " + s, 50, WHITE, (30, 120, 60)), 1250, 420 + 150 * k, t, t0, 0.3, (-2, 2, -1)[k])
reg("d4", _d4)
def _d5(img, t, d, T):
    tg = M.S.wt(M.S.i, "giay", 0, 0.3) - 0.2
    tm = M.S.wt(M.S.i, "maurício", 0, 3) - 0.2
    if has("giay") and t < tm: pfbg(img, "giay", t, d, 1450, 470, 460, 680, "AGUSTÍN GIAY")
    else: tbg(img, "red", T, "jassim")
    pop(img, St("NA TRAVE!", 120, AMB), 640, 300, t, tg + 0.5, 0.3, -5)
    pop(img, Ch("GIAY • 2º TEMPO", 54, WHITE, DK), 640, 470, t, tg)
    if t > tm:
        pop(img, St("NA TRAVE DE NOVO!", 110, AMB), cx, 650, t, tm + 0.3, 0.3, 4); pop(img, Ch("MAURÍCIO • PRORROGAÇÃO", 54, WHITE, DK), cx, 820, t, tm)
reg("d5", _d5)
reg("d6", SP(("tint", "navy", "jassim"), E(0.0, Tx("7 DEFESAS", 160, GOLD), cx, 240), E("cento", Ch("EM 120 MINUTOS", 60, INK, WHITE), cx, 400),
             E("zero", Sc("PAL", "MAM", 0, 0, 105), cx, 590), E("pênaltis", St("PÊNALTIS", 100, RED), cx, 800, -3)))
SHOOT = [("RAYNERS", True, "M"), ("VITOR ROQUE", True, "P"), ("KHOZA", True, "M"), ("GUSTAVO GÓMEZ", False, "P"), ("MVALA", True, "M"), ("MAURÍCIO", True, "P"),
         ("ARTHUR SALES", False, "M"), ("ANDREAS PEREIRA", True, "P"), ("ZWANE", True, "M"), ("MARLON FREITAS", True, "P"), ("ALLENDE", True, "M"), ("FELIPE ANDERSON", False, "P")]
def shoot_board(n, hl=None):
    w, h = 1500, 360; im = panel(w, h, (12, 14, 20, 230), 30); d = ImageDraw.Draw(im)
    im.alpha_composite(logo("PAL", 110), (30, 50)); im.alpha_composite(logo("MAM", 110), (30, 200))
    pk = mk = 0
    for k, (nm, ok, tm) in enumerate(SHOOT[:n]):
        r = k // 2; y = 105 if tm == "P" else 255; x = 230 + r * 150
        im.alpha_composite(xmark(90, ok), (x, y - 45))
        if tm == "P": pk += ok
        else: mk += ok
    d.text((w - 60, 105), str(pk), font=F("anton", 110), fill=WHITE, anchor="rm"); d.text((w - 60, 255), str(mk), font=F("anton", 110), fill=WHITE, anchor="rm")
    return im
def _pen(nfun, extra=None):
    def f(img, t, d, T):
        tbg(img, "navy", T, "jassim")
        n = nfun(t); paste(img, shoot_board(n), cx, 330, 1.0)
        if extra: extra(img, t)
    return f
def _d7x(img, t):
    tg = M.S.wt(M.S.i, "williams", 0, 2) - 0.2
    pop(img, Ch("GUSTAVO GÓMEZ", 60, WHITE, DK), cx, 640, t, 0.0)
    pop(img, St("DEFENDEU WILLIAMS", 110, RED), cx, 800, t, tg, 0.3, -4)
reg("d7", _pen(lambda t: 3 if t < M.S.wt(M.S.i, "williams", 0, 2) - 0.1 else 4, _d7x))
def _d8x(img, t):
    pop(img, Ch("CARLOS MIGUEL PEGA: ARTHUR SALES", 52, INK, AMB), cx, 640, t, 0.0)
    pop(img, Ch("VITOR ROQUE • MAURÍCIO • ANDREAS • MARLON: GOL", 44, WHITE, (30, 120, 60)), cx, 790, t, M.S.wt(M.S.i, "vitor", 0, 3) - 0.2)
reg("d8", _pen(lambda t: 6 if t < 0.3 else (8 if t < M.S.wt(M.S.i, "vitor", 0, 3) else 10), _d8x))
def _d9x(img, t):
    pop(img, Ch("ALTERNADAS", 60, WHITE, DK), cx, 640, t, 0.0)
    pop(img, Ch("FELIPE ANDERSON PRECISA MARCAR", 56, INK, AMB), cx, 790, t, M.S.wt(M.S.i, "felipe", 0, 3) - 0.2)
reg("d9", _pen(lambda t: 10 if t < M.S.wt(M.S.i, "allende", 0, 1) else 11, _d9x))
def _d10x(img, t):
    pop(img, St("PEGOU DE NOVO", 120, RED), cx, 660, t, 0.0, 0.3, -4)
    pop(img, Ch("MAMELODI 5 x 4", 70, WHITE, RED), cx, 840, t, M.S.wt(M.S.i, "cinco", 0, 1.5) - 0.2)
reg("d10", _pen(lambda t: 12, _d10x))
def _d11(img, t, d, T):
    tbg(img, "gray", T, "jassim")
    pop(img, Ch("FINAL • QUARTA-FEIRA, 16/12", 50, INK, AMB), cx, 160, t, 0.0)
    pop(img, Lg("MAM", 220), 640, 400, t, 0.1); pop(img, Tx("x", 90, AMB), cx, 400, t, 0.2); pop(img, Lg("PSG", 220), 1280, 400, t, 0.3)
    tv = M.S.wt(M.S.i, "palmeiras", 0, 3) - 0.2
    pop(img, Lg("PAL", 150), cx, 640, t, tv); bigx(img, t, tv + 0.4, cx, 640, 200)
    pop(img, St("DE NOVO", 100, RED), cx, 820, t, M.S.wt(M.S.i, "novo", 0, 5) - 0.2, 0.3, -4)
reg("d11", _d11)

# =====================================================================
# CAP 7 — A CONTA
reg("cap7", lambda img, t, d, T: chapter_card(img, t, T, 7, "A CONTA", "rio_taca", "gray"))
reg("n1", SP(("tint", "navy"), E(0.0, Tx("O NÚMERO", 200, GOLD), cx, 400), E("prometi", Ch("QUE EU TE PROMETI", 60, INK, WHITE), cx, 600)))
GAMES = [("MUN", "0 x 1", "1999"), ("TIG", "0 x 1", "2021"), ("AHL", "0 x 0", "2021"), ("CHE", "1 x 2", "2022"), ("CHE", "1 x 2", "2025"), ("MAM", "0 x 0", "2026")]
def games_row(img, t, t0, hl=None):
    for k, (lg, sc, yr) in enumerate(GAMES):
        x = 230 + k * 292; tk = t0 + 0.12 * k
        if t < tk: continue
        pop(img, crest(lg, 130), x, 330, t, tk); pop(img, Tx(sc, 64, AMB if (hl and k in hl) else WHITE), x, 470, t, tk); pop(img, Tx(yr, 40, (200, 200, 200)), x, 545, t, tk)
def _n2(img, t, d, T):
    tbg(img, "navy", T)
    pop(img, Ch("OS 6 JOGOS DA MALDIÇÃO", 54, INK, AMB), cx, 150, t, 0.0)
    games_row(img, t, M.S.wt(M.S.i, "manchester", 0, 1) - 0.3)
    td = M.S.wt(M.S.i, "dois", 0, 6) - 0.2
    pop(img, Tx("2 GOLS", 190, RED), cx, 770, t, td, 0.3)
reg("n2", _n2)
def _n3(img, t, d, T):
    tbg(img, "navy", T)
    games_row(img, t, 0.0, hl=[3, 4])
    pop(img, Ch("RAPHAEL VEIGA (PÊNALTI) • 2022", 50, INK, AMB), 620, 720, t, M.S.wt(M.S.i, "pênalti", 0, 2) - 0.2)
    pop(img, Ch("ESTÊVÃO • 2025", 50, INK, AMB), 1380, 720, t, M.S.wt(M.S.i, "estêvão", 0, 3) - 0.2)
    pop(img, Tx("2 GOLS EM 6 JOGOS", 90, WHITE), cx, 860, t, 0.2)
reg("n3", _n3)
def _n3b(img, t, d, T):
    tbg(img, "navy", T)
    for k, (s, kw, col) in enumerate((("2 DERROTAS POR 1 x 0", ("duas", 0), RED), ("2 DERROTAS POR 2 x 1", ("duas", 1), RED), ("2 EMPATES SEM GOL + PÊNALTIS PERDIDOS", ("empates", 0), AMB))):
        pop(img, Ch(s, 66, WHITE if col == RED else INK, col), cx, 280 + 200 * k, t, M.S.wt(M.S.i, kw[0], kw[1], 1 + 1.2 * k) - 0.2, 0.3, (-2, 2, -1)[k])
reg("n3b", _n3b)
reg("n4", SP(("tint", "red"), E("pênaltis", Ch("2 DECIDIDOS NOS PÊNALTIS", 64, WHITE, DK), cx, 220),
             E("carrasco", Lg("CHE", 260), cx, 500), E("chelsea", St("2 x CHELSEA", 120, RED), cx, 760, -4)))
def _n5(img, t, d, T):
    tbg(img, "green", T)
    pop(img, Tx("4 VEZES CAMPEÃO DA AMÉRICA NO MUNDIAL", 76, WHITE), cx, 150, t, 0.0)
    for k, (yr, kw) in enumerate((("1999", "noventa"), ("2021", "vinte"), ("2022", ("vinte", 1)), ("2026", "agora"))):
        kk = kw if isinstance(kw, tuple) else (kw, 0); t0 = M.S.wt(M.S.i, kk[0], kk[1], 1 + k) - 0.2; x = 330 + 420 * k
        pop(img, St(yr, 100, GOLD), x, 420, t, t0, 0.3, (-3, 3, -2, 2)[k])
        bigx(img, t, M.S.wt(M.S.i, "voltou", 0, 6) - 0.1 + 0.15 * k, x, 420, 170)
    pop(img, Ch("0 TAÇAS", 80, WHITE, RED), cx, 720, t, M.S.wt(M.S.i, "voltou", 0, 6) + 0.5)
reg("n5", _n5)
reg("n6", SP(("tint", "gray"), E(0.0, Tx("NÃO É SÓ AZAR", 140, WHITE), cx, 340, -2),
             E("para", St("O GOL SOME", 140, RED), cx, 600, 3, sh=12)))
reg("n6b", PS("rio_taca", E("estrela", Ch("ESTRELA VERMELHA NA CAMISA", 44, INK, AMB), 640, 380), E("fora", St("FORA DA LISTA DA FIFA", 76, RED), 640, 600, -3),
              x=1450, y=480, mw=520, mh=720))
reg("n7", SP(("tint", "sepia", "rio_time"), E("setenta", Tx("75 ANOS DEPOIS", 140, WHITE), cx, 340),
             E("procura", Ch("AINDA À PROCURA DO MUNDIAL QUE A FIFA CONTA", 46, INK, AMB), cx, 540),
             E("libertadores", St("PRÓXIMA CHANCE: OUTRA LIBERTADORES", 70, GR), cx, 720, -2)))
@functools.lru_cache(8)
def _btn(s, w=420):
    b = Image.new("RGBA", (w, 150), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); bd.rounded_rectangle((0, 0, w, 150), 30, fill=(20, 22, 30), outline=WHITE, width=5)
    bd.text((w / 2, 75), s, font=F("anton", 70), fill=WHITE, anchor="mm"); return b
def _n8(img, t, d, T):
    tbg(img, "navy", T)
    pop(img, Tx("QUAL DOEU MAIS?", 120, WHITE), cx, 170, t, 0.1)
    for k, (s, kw) in enumerate((("TÓQUIO 99", "tóquio"), ("ABU DHABI 22", "abu"), ("FILADÉLFIA 25", "filadélfia"), ("DOHA 26", "doha"))):
        pop(img, _btn(s), 520 + 880 * (k % 2), 400 + 190 * (k // 2), t, M.S.wt(M.S.i, kw, 0, 2 + k) - 0.2, 0.3, (-2, 2, 2, -2)[k])
    tc = M.S.wt(M.S.i, "comenta", 0, 6) - 0.2
    if t > tc:
        box = panel(900, 120, (250, 250, 250, 245), 26); dd = ImageDraw.Draw(box)
        n = int(min(1, (t - tc) / 0.8) * 7); dd.text((40, 60), "Comentar: " + "TÓQUIO"[:n] + ("|" if int(t * 3) % 2 else ""), font=font("blk", 46), fill=INK, anchor="lm")
        pop(img, box, cx, 820, t, tc)
reg("n8", _n8)
CRED = ["Músicas: Kevin MacLeod (incompetech.com), CC BY 4.0 — Long Note Four, Achilles, Nowhere Land, Myst on the Moor,",
        "Heavy Interlude, Return of Lazarus, Clean Soul, Healing",
        "Fotos: Wikimedia Commons (autores e licenças na tela e na descrição) • Escudos: marcas dos clubes, uso informativo",
        "Fontes: CNN Brasil, Gazeta Esportiva, Mix Vale, O Curioso do Futebol, TMC, ESPN, FIFA, RTÉ, 11v11, RSSSF,",
        "Trivela, Lance!, Jornal do Comércio, Al Jazeera, Wikipedia"]
def _n9(img, t, d, T):
    tbg(img, "green", T)
    pop(img, Lg("PAL", 190), cx, 170, t, 0.0)
    pop(img, Tx("SYLENCE FC", 110, WHITE), cx, 340, t, 0.1)
    pop(img, Ch("INSCREVA-SE", 60, WHITE, RED), cx, 470, t, M.S.wt(M.S.i, "inscreve", 0, 0.5) - 0.2)
    pop(img, Ch("LONGOS TODA QUARTA E DOMINGO", 52, INK, AMB), cx, 590, t, M.S.wt(M.S.i, "quarta", 0, 2) - 0.3)
    for k, s in enumerate(CRED): paste(img, text_el(s, font("sb", 23), (235, 235, 235), 3), cx, 680 + 36 * k, ease((t - 0.5) / 0.5))
reg("n9", _n9)

# ---------- HUD em todas as cenas ----------
for _n, _f in list(SCN.items()):
    def _wrap(f=_f, n=_n):
        def g(img, t, d, T):
            f(img, t, d, T); hud(img, n, t)
        return g
    SCN[_n] = _wrap()
