"""Cenas do mini-doc ABEL (registradas em SCN). Assinatura: f(img, t, dur, T).
Sistema declarativo: SP(fundo, *elementos). Elemento = E(gatilho, imagem, x, y, rot, modo)."""
from __main__ import *  # noqa
import __main__ as M
import glob
from gfx import panel
cx, cy = W / 2, H / 2
GR = (30, 160, 80); DK = (12, 14, 20); PGREEN = (90, 230, 130)
def clamp(u, a=0.0, b=1.0): return max(a, min(b, u))

# ---------- fotos ----------
def _first(folder, k=0):
    fs = sorted(f for f in glob.glob(f"/home/claude/doc/fotos/{folder}/*.jpg") if "head" not in f)
    return fs[min(k, len(fs) - 1)] if fs else None
PH = {}
for key, folder, k in [("abelA", "abel", 0), ("abelB", "abel", 1), ("abelC", "abel", 2), ("abelD", "abel", 3), ("abelE", "abel", 2), ("abelF", "abel", 3),
                       ("allianz", "torcida", 1), ("allianz2", "torcida", 0), ("maraca", "maraca", 0), ("mane", "mane", 0), ("cent", "cent", 0), ("cent2", "cent", 1),
                       ("breno", "breno", 0), ("dey", "dey", 0), ("endrick", "endrick", 0), ("leila", "leila", 0), ("sosa", "sosa", 0), ("arias", "arias", 0),
                       ("veiga", "veiga", 0), ("roque", "roque", 0), ("flaco", "flaco", 0), ("cmig", "cmig", 0), ("torcida", "torcida", 0), ("torcida2", "torcida", 1),
                       ("braga", "braga", 0), ("paok", "paok", 0), ("doha", "doha", 0), ("lima", "lima", 0), ("nilton", "nilton", 0), ("gomez", "gomez", 0)]:
    f = _first(folder, k)
    if f: PH[key] = f; M.P[key] = f
def has(k): return k in PH
def alt(*ks):
    for k in ks:
        if has(k): return k
    return None

TINTBG = {"c0": "abelA", "c1": "abelA", "c2": "cent", "c3": "allianz", "c4": "allianz", "c5": "cent", "c6": "abelB"}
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

# ---------- HUD de taças (motivo recorrente) ----------
from roteiro import CAPS
ORDER = [n for c in CAPS for n, _, _ in c[3]]
INC = ["a12", "a13", "b8", "m2", "m3", "m4", "m5", "m6", "m10", "m11", "v2", "v8", "v14"]
@functools.lru_cache(8)
def mini_taca(h): return trophy_draw(h, GOLD)
def hud(img, name, t):
    if name.startswith("cap") or M.S.cid in ("c0", "c6"): return
    gi = ORDER.index(name); n = sum(1 for x in INC if ORDER.index(x) <= gi)
    new = name in INC and t < 0.6
    p = panel(330, 92, (12, 14, 20, 225), 22); d = ImageDraw.Draw(p)
    p.alpha_composite(mini_taca(66), (18, 13)); d.text((92, 47), "TAÇAS", font=font("blk", 30), fill=WHITE, anchor="lm")
    d.text((300, 47), str(n), font=F("anton", 70), fill=GOLD if new else WHITE, anchor="rm")
    sc = 1.0 + (0.18 * (1 - t / 0.6) if new else 0)
    paste(img, p, W - 200, 70, 0.95, sc)

# ---------- helpers de cena ----------
def shelf(img, n, t, t0=0.0, y=560, h=150, lab=None, step=0.12):
    gap = min(135, 1700 / max(n, 1)); x0 = cx - gap * (n - 1) / 2
    for k in range(n):
        tk = t0 + step * k
        if t < tk: continue
        pop(img, mini_taca(h), x0 + gap * k, y, t, tk, 0.25)
        if lab: pop(img, Tx(lab[k], 30, WHITE, "anton", 4), x0 + gap * k, y + h * 0.62 + 10, t, tk + 0.05)

def quote_card(lines, size=64):
    f = F("anton", size); wmax = max(f.getlength(l) for l in lines) + 140; h = int(len(lines) * size * 1.3 + 120)
    im = Image.new("RGBA", (int(wmax), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, wmax, h), 30, fill=(245, 240, 230, 240)); d.rectangle((0, 0, 18, h), fill=GR)
    for k, l in enumerate(lines): d.text((80, 60 + k * size * 1.3), l, font=f, fill=INK)
    return im

def tv_frame(w, h, inner):
    im = Image.new("RGBA", (w + 40, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w + 40, h + 40), 26, fill=(20, 20, 24, 255), outline=(90, 90, 96), width=4)
    im.alpha_composite(inner.resize((w, h)), (20, 20)); d.rectangle(((w + 40) / 2 - 60, h + 40, (w + 40) / 2 + 60, h + 70), fill=(40, 40, 44))
    d.ellipse((w - 10, h + 8, w + 4, h + 22), fill=(230, 40, 40)); return im

def mapline(img, t, pts, t0, dur=1.0, col=WHITE):
    dr = ImageDraw.Draw(img)
    for k, (nm, (x, y)) in enumerate(pts.items()):
        u = ease((t - t0 - 0.3 * k) / 0.35)
        if u <= 0: continue
        r = 16 * u; dr.ellipse((x - r, y - r, x + r, y + r), fill=AMB, outline=INK, width=4); paste(img, Tx(nm, 46), x, y - 50, u)
    names = list(pts.values())
    if len(names) > 1 and t > t0 + 0.6:
        u = ease((t - t0 - 0.6) / dur); a, b = names[0], names[-1]
        mx, my = (a[0] + b[0]) / 2, min(a[1], b[1]) - 260
        prev = a
        for s in range(1, int(40 * u) + 1):
            v = s / 40; x = (1 - v) ** 2 * a[0] + 2 * (1 - v) * v * mx + v * v * b[0]; y = (1 - v) ** 2 * a[1] + 2 * (1 - v) * v * my + v * v * b[1]
            if s % 2: dr.line((prev, (x, y)), fill=col, width=6)
            prev = (x, y)

def redcard(w=100, h=140):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, w, h), 12, fill=(220, 30, 40), outline=WHITE, width=4); return c

# =====================================================================
# COLD OPEN
reg("o1", SP(("photo", ("allianz", "allianz2", "torcida"), "gray", 140),
             E(0.0, Dt("06 DE AGOSTO DE 2025", 60), cx, 200), E("allianz", Tx("ALLIANZ PARQUE", 150, WHITE, "anton", 8), cx, 560, sh=10)))
reg("o2", SP(("tint", "red"),
             E(0.0, Ch("COPA DO BRASIL • OITAVAS", 50, WHITE, DK), cx, 170), E("eliminado", Sc("PAL", "COR", 0, 2, 140), cx, 460, sh=14),
             E("eliminado", St("ELIMINADO", 130, RED), cx, 760, -5, sh=12), E("casa", Ch("DENTRO DE CASA", 54, INK, WHITE), cx, 900)))
def _o3(img, t, d, T):
    k = alt("allianz", "torcida")
    if k: kb(img, k, t, d, "gray", dim=120); img.alpha_composite(Image.new("RGBA", (W, H), (120, 10, 20, 110)))
    else: tbg(img, "red", T)
    t0f = M.S.wt(M.S.i, "fora", 0, 1.0) - 0.15
    for k, (x, y, r) in enumerate(((430, 330, -8), (1490, 300, 7), (960, 470, -3))):
        t0 = t0f + 0.18 * k
        if t > t0: pop(img, St("FORA, ABEL", 120 - 10 * k, RED), x + 8 * math.sin(t * 6 + k), y, t, t0, 0.25, r + 2 * math.sin(t * 4 + k))
    t1 = M.S.wt(M.S.i, "precisa", 0, 3.0) - 0.6
    if t > t1: pop(img, quote_card(["O PALMEIRAS NÃO", "PRECISA DE VOCÊ"], 70), cx, 760, t, t1, 0.3, -2)
reg("o3", _o3)
def _o4(img, t, d, T):
    tbg(img, "green", T, alt("cent", "abelA"))
    t1 = M.S.wt(M.S.i, "levanta", 0, 2) - 0.15; t2 = M.S.wt(M.S.i, "oito", 0, 4) - 0.15
    pop(img, Tx("MENOS DE 16 MESES DEPOIS", 90, AMB), cx, 150, t, 0.0)
    if t > t1:
        pop(img, taca(280), 560, 500, t, t1); pop(img, Ch("LIBERTADORES • 28/11/2026", 44, INK, AMB), 560, 820, t, t1 + 0.1)
    if t > t2:
        pop(img, mini_taca(300), 1360, 500, t, t2); pop(img, Ch("COPA DO BRASIL • 06/12/2026", 44, INK, WHITE), 1360, 820, t, t2 + 0.1)
reg("o4", _o4)
def _o5(img, t, d, T):
    tbg(img, "navy", T, "abelA")
    t0 = M.S.wt(M.S.i, "treze", 0, 0.5) - 0.2
    if t > t0: pop(img, odometer(13, 2, 240, t - t0, 0.9), cx, 260, t, t0)
    pop(img, Tx("TAÇAS", 100, GOLD), cx, 430, t, t0 + 0.4)
    shelf(img, 13, t, t0 + 0.5, 630, 120, step=0.06)
    pop(img, St("RECORDE NO PALMEIRAS", 80, GR), cx, 830, t, M.S.wt(M.S.i, "nenhum", 0, 2) - 0.1, 0.3, -3)
reg("o5", _o5)
def _o6(img, t, d, T):
    tbg(img, "navy", T, "abelB")
    inner = cover(photo("abelB"), 1.0).convert("RGBA") if has("abelB") else Image.new("RGBA", (16, 9), (30, 30, 40, 255))
    pop(img, tv_frame(860, 484, inner), cx, 470, t, 0.0)
    pop(img, Ch("NA TV, DEPOIS DO TÍTULO", 46, WHITE, RED), cx, 110, t, 0.1)
    pop(img, St("“ … ? ”", 150, AMB), cx + shake(t, 1.2, 12), 450, t, M.S.wt(M.S.i, "frase", 0, 2) - 0.15, 0.3, -4)
    pop(img, Ch("PALMEIRENSE PREOCUPADO", 50, INK, WHITE), cx, 840, t, M.S.wt(M.S.i, "preocupado", 0, 3) - 0.2)
    if has("abelB"): credit_for("abelB")
reg("o6", _o6)
def _o7(img, t, d, T):
    tbg(img, "green", T, "abelA")
    if has("abelA"):
        u = ease(t / 0.6); paste(img, cutout("abelA", 900), 1420, 600 + 40 * (1 - u), u); credit_for("abelA")
    pop(img, Tx("A ERA", 110, WHITE), 600, 260, t, 0.2)
    pop(img, Tx("ABEL", 300, GOLD, "anton", 12), 600, 470, t, 0.35)
    t1 = M.S.wt(M.S.i, "torcida", 0, 3) - 0.15; t2 = M.S.wt(M.S.i, "única", 0, 6) - 0.15
    pop(img, Ch("DE “FORA, ABEL”…", 50, WHITE, RED), 600, 700, t, t1, 0.3, -2)
    pop(img, Ch("…À TAÇA QUE FALTA", 50, INK, AMB), 600, 810, t, t2, 0.3, 2)
reg("o7", _o7)

# =====================================================================
# CAP 1 — O DESCONHECIDO
reg("cap1", lambda img, t, d, T: chapter_card(img, t, T, 1, "O DESCONHECIDO", alt("abelC", "abelA"), "gray"))
def _a1(img, t, d, T):
    tbg(img, "navy", T)
    mapline(img, t, {"PENAFIEL": (1350, 430)}, 0.2)
    pop(img, Tx("PORTUGAL", 130, WHITE), 620, 380, t, M.S.wt(M.S.i, "portugal", 0, 2) - 0.2)
    pop(img, Dt("NASCEU EM 22/12/1978", 54), 620, 560, t, M.S.wt(M.S.i, "mil", 0, 3) - 0.2)
reg("a1", _a1)
reg("a2", SP(("tint", "green", "abelC"),
             E(0.0, Ch("COMO JOGADOR", 50, WHITE, DK), cx, 140), E("lateral", Tx("LATERAL-DIREITO", 120), cx, 310),
             E("quase", Tx("296 JOGOS", 120, WHITE), 600, 540), E("sete", Tx("7 GOLS", 120, RED), 1320, 540, sh=10),
             E("sporting", Nm("SPORTING", "2006–2011 • 5 TEMPORADAS", 760), cx, 770, mode="slide")))
reg("a3", SP(("tint", "navy", "braga"),
             E(0.0, Ch("COMO TÉCNICO", 50, INK, AMB), cx, 140), E("braga", Nm("BRAGA B", "2015–2017", 560), 420, 400, mode="slide"),
             E("principal", Nm("BRAGA", "2017–2019", 560), 960, 560, mode="slide"), E("grécia", Nm("PAOK", "GRÉCIA • 2019–2020", 600), 1500, 720, mode="slide")))
reg("a4", SP(("photo", "paok", "color", 150, 0, "navy"),
             E(0.0, Ch("PAOK • 2019/20", 50, WHITE, DK), cx, 150), E("vice", St("VICE-CAMPEÃO GREGO", 110, AMB), cx, 400, -3),
             E("ajax", Ch("CAIU PRO AJAX NA PRÉVIA DA CHAMPIONS", 50, WHITE, RED), cx, 570),
             E("brasil", Ch("O BRASIL NEM PRESTOU ATENÇÃO", 56, INK, WHITE), cx, 730)))
reg("a5", SP(("photo", ("allianz2", "allianz"), "gray", 150),
             E(0.0, Dt("OUTUBRO DE 2020", 56), cx, 160), E("demite", St("LUXEMBURGO DEMITIDO", 110, RED), cx, 450, -4, sh=10),
             E("técnico", Ch("PROCURA-SE TÉCNICO", 60, INK, AMB), cx, 700)))
def _a6(img, t, d, T):
    tbg(img, "green", T)
    mapline(img, t, {"PORTUGAL": (1450, 330), "SÃO PAULO": (560, 640)}, 0.1, 1.0, AMB)
    pop(img, Dt("30/10/2020 • ANUNCIADO", 50), cx, 120, t, 0.0)
    pop(img, Nm("ABEL FERREIRA", "41 ANOS • PORTUGUÊS", 720), 1350, 640, t, M.S.wt(M.S.i, "português", 0, 2) - 0.2)
    pop(img, Ch("CONTRATO: 2 ANOS", 54, INK, WHITE), 1350, 800, t, M.S.wt(M.S.i, "contrato", 0, 3) - 0.2)
reg("a6", _a6)
reg("a7", SP(("tint", "gray", "abelA"),
             E(0.0, Tx("QUEM É ESSE CARA?", 140, WHITE), cx, 380, -2, sh=10), E("desconfiança", St("DESCONFIANÇA", 120, RED), cx, 640, 4)))
reg("a8", SP(("tint", "green"),
             E(0.0, Dt("05/11/2020 • ESTREIA", 54), cx, 160), E("bragantino", Sc("PAL", "RBB", 1, 0, 140, "COPA DO BRASIL"), cx, 500)))
reg("a9", SP(("photo", ("abelD", "abelA"), "color", 130),
             E(0.4, Tx("NINGUÉM ESPERAVA", 130, AMB), cx, 760, -2)))
reg("a10", SP(("photo", "maraca", "color", 150, 0, "navy"),
              E(0.0, Ch("FINAL DA LIBERTADORES 2020", 52, INK, AMB), cx, 150), E("santos", Sc("PAL", "SAN", 0, 0, 140, "MARACANÃ • 30/01/2021"), cx, 460),
              E("três", Ch("MENOS DE 3 MESES DE ABEL", 50, WHITE, DK), cx, 780)))
def _a11(img, t, d, T):
    tbg(img, "navy", T, "maraca")
    tm = M.S.wt(M.S.i, "noventa", 0, 2) - 0.2; tg = M.S.wt(M.S.i, "sobe", 0, 6) - 0.1
    pop(img, odometer(99, 2, 220, t - tm, 0.8), 400, 400, t, tm); pop(img, Tx("MIN", 70, AMB), 400, 570, t, tm + 0.2)
    pop(img, pitch(980, 560, t, [(0.55, 0.1), (0.82, 0.25), (0.9, 0.48), (0.99, 0.5)], M.S.wt(M.S.i, "cruzamento", 0, 4) - 0.1, 1.6), 1260, 420, t, 0.1)
    pop(img, Nm("BRENO LOPES", "SAIU DO BANCO", 640), 1260, 800, t, M.S.wt(M.S.i, "breno", 0, 5) - 0.2)
    if t > tg: pop(img, St("GOOOL!", 150, GR), 1260, 420 + shake(t, tg, 14), t, tg, 0.25, -6)
reg("a11", _a11)
def _a12(img, t, d, T):
    tbg(img, "green", T); img.alpha_composite(rays(W, H, cx, 440, T, (255, 230, 140), 14, 60))
    pop(img, taca(300), cx, 420, t, 0.0); pop(img, St("BICAMPEÃO DA AMÉRICA", 110, GOLD), cx, 740, t, 0.2, 0.3, -3)
    pop(img, Ch("1999  →  2020", 50, INK, WHITE), cx, 880, t, M.S.wt(M.S.i, "vinte", 0, 2) - 0.2)
reg("a12", _a12)
reg("a13", SP(("tint", "green"),
              E(0.0, Ch("COPA DO BRASIL 2020 • FINAL", 50, INK, AMB), cx, 150), E(0.1, Lg("PAL", 240), 560, 420), E("grêmio", Tx("x", 100, AMB), cx, 420), E("grêmio", Lg("GRE", 240), 1360, 420),
              E("grêmio", Tx("CAMPEÃO", 100, GOLD), 560, 630), E("estrangeiro", St("1º TÉCNICO ESTRANGEIRO CAMPEÃO", 76, AMB), cx, 820, -2)))
reg("a14", SP(("tint", "navy"),
              E(0.0, Lg("GRE", 330), cx, 400), E("guarda", St("GUARDA ESSE NOME", 110, AMB), cx, 740, -4, sh=10)))
def _a15(img, t, d, T):
    tbg(img, "navy", T)
    pop(img, Tx("2 TAÇAS EM 4 MESES", 120, GOLD), cx, 260, t, 0.0); shelf(img, 2, t, 0.2, 520, 200)
    pop(img, St("A CONTA VEIO", 120, RED), cx, 790, t, M.S.wt(M.S.i, "cobrar", 0, 2) - 0.2, 0.3, -4)
reg("a15", _a15)

# =====================================================================
# CAP 2 — O FANTASMA
reg("cap2", lambda img, t, d, T: chapter_card(img, t, T, 2, "O FANTASMA", alt("doha", "cent"), "gray"))
reg("b1", SP(("photo", "doha", "gray", 150, 0, "navy"),
             E(0.0, Dt("FEVEREIRO DE 2021", 56), cx, 160), E("mundial", Tx("MUNDIAL DE CLUBES", 140), cx, 450), E("catar", Ch("CATAR", 60, INK, AMB), cx, 630)))
reg("b2", SP(("tint", "red"),
             E(0.0, Ch("SEMIFINAL", 52, WHITE, DK), cx, 150), E("tigres", Sc("PAL", "TIG", 0, 1, 140, "GOL DE PÊNALTI"), cx, 440, sh=12),
             E("estreia", St("CAIU NA ESTREIA", 110, RED), cx, 760, -3)))
reg("b3", SP(("tint", "red"),
             E(0.0, Ch("DISPUTA DE 3º LUGAR • AL AHLY", 52, WHITE, DK), cx, 150), E("empate", Tx("0 x 0", 190), cx, 360),
             E("pênaltis", Ch("PERDEU NOS PÊNALTIS", 60, WHITE, RED), cx, 560), E("quarto", St("4º LUGAR", 150, AMB), cx, 760, -4, sh=12)))
reg("b4", SP(("tint", "gray"),
             E("provocação", Tx("“O PALMEIRAS", 140, WHITE), cx, 360, -2), E(("não", 0), Tx("NÃO TEM MUNDIAL”", 140, RED), cx, 540, 2, sh=12),
             E("conhece", Ch("A ZOEIRA QUE TODO PALMEIRENSE CONHECE", 44, INK, WHITE), cx, 760)))
reg("b5", SP(("photo", ("abelE", "abelB"), "color", 130),
             E("ganhando", St("GANHANDO DE NOVO", 120, GR), cx, 760, -3)))
reg("b6", SP(("photo", "cent", "color", 140, 0, "navy"),
             E(0.0, Dt("27/11/2021 • FINAL DA LIBERTADORES", 50), cx, 150), E("flamengo", Sc("PAL", "FLA", 0, 0, 140), cx, 440),
             E("centenário", Tx("ESTÁDIO CENTENÁRIO", 120), cx, 740)))
def _b7(img, t, d, T):
    tbg(img, "green", T, "cent")
    tv, tg, td = M.S.wt(M.S.i, "veiga", 0, 1) - 0.15, M.S.wt(M.S.i, "gabigol", 0, 3) - 0.15, M.S.wt(M.S.i, "faz", 0, 8) - 0.1
    ga = (1 if t > tv else 0) + (1 if t > td else 0); gb = 1 if t > tg else 0
    pop(img, Sc("PAL", "FLA", ga, gb, 120), cx + shake(t, tv) + shake(t, tg) + shake(t, td), 230, t, 0.0)
    pop(img, Ch("5' RAPHAEL VEIGA", 50, INK, AMB), 470, 470, t, tv); pop(img, Ch("GABIGOL", 50, WHITE, RED), 1450, 470, t, tg)
    tp = M.S.wt(M.S.i, "prorrogação", 0, 4) - 0.15
    pop(img, Ch("PRORROGAÇÃO", 54, WHITE, DK), cx, 580, t, tp)
    tdy = M.S.wt(M.S.i, "deyverson", 0, 5) - 0.2
    if has("dey"):
        pop(img, Pol("dey", 340), 470, 740, t, tdy, 0.3, 4)
        if t > tdy: credit_for("dey")
    pop(img, Nm("DEYVERSON", "ROUBOU A BOLA E FEZ", 680), 1300, 760, t, tdy)
reg("b7", _b7)
def _b8(img, t, d, T):
    tbg(img, "green", T); img.alpha_composite(rays(W, H, cx, 420, T, (255, 230, 140), 14, 60))
    pop(img, taca(280), cx, 400, t, 0.0); pop(img, St("TRICAMPEÃO DA AMÉRICA", 110, GOLD), cx, 700, t, 0.2, 0.3, -3)
    pop(img, Ch("1º TÉCNICO COM 2 LIBERTADORES PELO PALMEIRAS", 44, INK, WHITE), cx, 850, t, M.S.wt(M.S.i, "primeiro", 0, 2) - 0.2)
reg("b8", _b8)
reg("b9", SP(("tint", "navy"),
             E(0.0, Dt("FEVEREIRO DE 2022 • ABU DHABI", 52), cx, 150), E("final", Ch("FINAL DO MUNDIAL", 60, WHITE, RED), cx, 290),
             E("chelsea", Sc("PAL", "CHE", 0, 0, 140), cx, 500), E("europa", Ch("CAMPEÃO DA EUROPA", 50, INK, WHITE), cx, 760)))
def _b10(img, t, d, T):
    tbg(img, "red", T)
    tp = M.S.wt(M.S.i, "pênalti", 0, 4) - 0.15; th = M.S.wt(M.S.i, "chelsea", 0, 6) - 0.15
    pop(img, Sc("PAL", "CHE", 1, 2 if t > th else 1, 120), cx + shake(t, th, 16), 220, t, 0.0)
    pop(img, Ch("PRORROGAÇÃO", 54, WHITE, DK), cx, 450, t, M.S.wt(M.S.i, "prorrogação", 0, 2) - 0.15)
    pop(img, odometer(117, 3, 160, t - tp, 0.7), 620, 680, t, tp); pop(img, Tx("MIN", 60, AMB), 620, 820, t, tp + 0.2)
    pop(img, Nm("HAVERTZ", "PÊNALTI", 560, (30, 60, 160)), 1280, 700, t, M.S.wt(M.S.i, "havertz", 0, 5) - 0.2)
reg("b10", _b10)
reg("b11", SP(("tint", "gray", "cent"),
              E(0.0, Tx("O FANTASMA", 200, WHITE, "anton", 10), cx, 380, -2, sh=12), E("era", Ch("DA ERA ABEL", 60, INK, AMB), cx, 580),
              E("voltar", St("E ELE IA VOLTAR", 110, RED), cx, 770, 3)))

# =====================================================================
# CAP 3 — A MÁQUINA
reg("cap3", lambda img, t, d, T: chapter_card(img, t, T, 3, "A MÁQUINA", alt("allianz", "torcida"), "color"))
reg("m1", SP(("photo", ("torcida", "allianz"), "color", 140),
             E("resto", Tx("O RESTO VINHA", 150, WHITE), cx, 420, -2), E("sequência", St("EM SEQUÊNCIA", 120, GR), cx, 640, 3)))
reg("m2", SP(("tint", "green"),
             E(0.0, Dt("2022", 60), cx, 150), E("recopa", Tx("RECOPA SUL-AMERICANA", 120, GOLD), cx, 320),
             E("athletico", Lg("CAP", 240), cx, 570), E("athletico", Ch("CAMPEÃO", 60, INK, AMB), cx, 790)))
def _m3(img, t, d, T):
    tbg(img, "green", T, "allianz")
    pop(img, Ch("FINAL DO PAULISTA 2022", 52, INK, AMB), cx, 130, t, 0.0)
    pop(img, Sc("SAO", "PAL", 3, 1, 105, "IDA"), 520, 390, t, M.S.wt(M.S.i, "perde", 0, 1) - 0.15)
    tv = M.S.wt(M.S.i, "quatro", 0, 4) - 0.15
    pop(img, Sc("PAL", "SAO", 4, 0, 105, "VOLTA • ALLIANZ"), 1400, 390, t, tv)
    pop(img, St("VIRADA HISTÓRICA", 120, GOLD), cx + shake(t, tv + 0.1, 14), 760, t, tv + 0.1, 0.3, -3)
reg("m3", _m3)
reg("m4", SP(("photo", ("allianz2", "allianz"), "color", 150),
             E(0.0, Dt("BRASILEIRÃO 2022", 56), cx, 150), E("folga", St("CAMPEÃO COM FOLGA", 120, GOLD), cx, 440, -3),
             E("primeiro", Ch("1º BRASILEIRO DO ABEL", 60, INK, WHITE), cx, 690)))
reg("m5", SP(("photo", "mane", "color", 150, 0, "green"),
             E(0.0, Ch("SUPERCOPA DO BRASIL 2023", 52, INK, AMB), cx, 140), E("flamengo", Sc("PAL", "FLA", 4, 3, 125), cx, 390, sh=12),
             E("mané", Tx("MANÉ GARRINCHA", 110), cx, 640), E("guarda", St("GUARDA ESSE ESTÁDIO", 90, AMB), cx, 810, -3)))
reg("m6", SP(("tint", "green"),
             E(0.0, Ch("PAULISTA 2023", 60, INK, AMB), cx, 240), E("maluco", Tx("O BRASILEIRÃO MAIS MALUCO", 120, WHITE), cx, 500, -2),
             E("década", Ch("DA DÉCADA", 60, WHITE, RED), cx, 680)))
reg("m7", SP(("tint", "gray"),
             E(0.0, Lg("BOT", 300), 560, 440), E("dispara", Tx("LÍDER DISPARADO", 120, WHITE), 1260, 380),
             E("decidido", St("DECIDIDO?", 120, RED), 1260, 590, -4)))
def _m8(img, t, d, T):
    tbg(img, "gray", T, "nilton")
    pop(img, Dt("01/11/2023 • NILTON SANTOS", 50), cx, 130, t, 0.0)
    pop(img, Sc("BOT", "PAL", 3, 0, 140), cx + shake(t, 1.0, 14), 410, t, M.S.wt(M.S.i, "três", 0, 2) - 0.15)
    pop(img, St("“É CAMPEÃO!”", 120, RED), cx, 720, t, M.S.wt(M.S.i, "campeão", 0, 4) - 0.2, 0.3, -4)
reg("m8", _m8)
def _m9(img, t, d, T):
    tbg(img, "green", T, "endrick")
    tq = M.S.wt(M.S.i, "quatro", 0, 4) - 0.15; te = M.S.wt(M.S.i, "endrick", 0, 1) - 0.2
    pop(img, Sc("BOT", "PAL", 3, 4 if t > tq else 0, 130), cx + shake(t, tq, 18), 230, t, 0.0)
    X = 1300 if has("endrick") else cx
    if has("endrick"):
        pop(img, Pol("endrick", 330), 520, 660, t, te, 0.3, -4)
        if t > te: credit_for("endrick")
    pop(img, Nm("ENDRICK", "17 ANOS", 560), X, 590, t, te)
    pop(img, St("VIRADA!", 130, GOLD), X, 790, t, tq, 0.3, -5)
reg("m9", _m9)
reg("m10", SP(("photo", ("torcida2", "torcida", "allianz"), "color", 140),
              E(0.1, St("BICAMPEÃO BRASILEIRO", 120, GOLD), cx, 440, -3), E(0.4, Ch("2022 • 2023", 60, INK, WHITE), cx, 660)))
def _m11(img, t, d, T):
    tbg(img, "navy", T)
    pop(img, Ch("PAULISTA 2024", 56, INK, AMB), cx, 140, t, 0.0)
    labs = ["LIB 20", "CDB 20", "LIB 21", "REC 22", "PAU 22", "BRA 22", "SUP 23", "PAU 23", "BRA 23", "PAU 24"]
    shelf(img, 10, t, M.S.wt(M.S.i, "dez", 0, 2) - 0.6, 450, 150, labs, 0.07)
    pop(img, Tx("10 TAÇAS EM 4 ANOS", 110, GOLD), cx, 760, t, M.S.wt(M.S.i, "dez", 0, 2) - 0.15)
reg("m11", _m11)
def _m12(img, t, d, T):
    tbg(img, "navy", T)
    bars(img, [("ABEL", 10, GR), ("O. BRANDÃO", 10, (120, 120, 130))], t, M.S.wt(M.S.i, "empata", 0, 1) - 0.2, 600, 300, 11, 1000)
    pop(img, St("EMPATADOS NO TOPO", 100, AMB), cx, 640, t, M.S.wt(M.S.i, "técnico", 0, 2) - 0.2, 0.3, -3)
    pop(img, Ch("FALTAVA 1 PRA FICAR SOZINHO", 50, INK, WHITE), cx, 800, t, M.S.wt(M.S.i, "faltava", 0, 5) - 0.2)
reg("m12", _m12)
reg("m13", SP(("tint", "gray"),
              E(0.0, Tx("2025", 260, WHITE, "anton", 10), cx, 380), E("nada", St("NADA", 220, RED), cx, 680, -6, sh=18)))

# =====================================================================
# CAP 4 — O ANO ZERO
reg("cap4", lambda img, t, d, T: chapter_card(img, t, T, 4, "O ANO ZERO", alt("allianz", "torcida"), "gray"))
reg("z1", SP(("tint", "navy"),
             E(0.0, Dt("2025", 60), cx, 150), E("mundial", Tx("NOVO MUNDIAL DE CLUBES", 120), cx, 390), E("estados", Ch("ESTADOS UNIDOS", 60, INK, AMB), cx, 590)))
def _z2(img, t, d, T):
    tbg(img, "red", T)
    pop(img, Sc("PAL", "BOT", 1, 0, 95, "OITAVAS"), 500, 300, t, M.S.wt(M.S.i, "botafogo", 0, 1) - 0.15)
    pop(img, Sc("PAL", "CHE", 1, 2, 95, "QUARTAS"), 1420, 300, t, M.S.wt(M.S.i, "chelsea", 0, 3) - 0.15)
    pop(img, St("DE NOVO O CHELSEA", 120, RED), cx + shake(t, 3, 14), 680, t, M.S.wt(M.S.i, "chelsea", 0, 3) + 0.4, 0.3, -3)
reg("z2", _z2)
reg("z3", SP(("tint", "gray"),
             E(0.2, Tx("O FUNDO", 200, WHITE), cx, 360), E("poço", Tx("DO POÇO", 200, RED), cx, 580, sh=14)))
reg("z4", SP(("photo", ("allianz", "allianz2"), "gray", 160),
             E(0.0, Dt("06/08/2025 • COPA DO BRASIL", 52), cx, 140), E("corinthians", Sc("PAL", "COR", 0, 0, 120, "VOLTA • ALLIANZ PARQUE"), cx, 390),
             E("expulso", St("12' ANÍBAL MORENO EXPULSO", 90, RED), cx, 740, -3, sh=12)))
def _z5(img, t, d, T):
    tbg(img, "red", T, "allianz")
    pop(img, Sc("PAL", "COR", 0, 2, 115), cx, 220, t, M.S.wt(M.S.i, "dois", 0, 1) - 0.15)
    tr = M.S.wt(M.S.i, "cinco", 0, 3) - 0.15
    for k in range(5): pop(img, redcard(), cx - 300 + 150 * k, 500, t, tr + 0.12 * k, 0.2, (-8, 5, -3, 7, -5)[k])
    pop(img, Ch("5 CARTÕES VERMELHOS NO JOGO", 52, WHITE, DK), cx, 660, t, tr + 0.3)
    pop(img, St("ELIMINADO EM CASA", 110, RED), cx, 820, t, M.S.wt(M.S.i, "cai", 0, 6) - 0.15, 0.3, -3)
reg("z5", _z5)
def _z6(img, t, d, T):
    k = alt("allianz", "torcida")
    if k: kb(img, k, t, d, "gray", dim=120); img.alpha_composite(Image.new("RGBA", (W, H), (120, 10, 20, 110)))
    else: tbg(img, "red", T)
    t0f = M.S.wt(M.S.i, "fora", 0, 1.0) - 0.15
    for k, (x, y, r) in enumerate(((430, 300, -8), (1490, 280, 7), (960, 450, -3))):
        t0 = t0f + 0.18 * k
        if t > t0: pop(img, St("FORA, ABEL", 120 - 10 * k, RED), x + 8 * math.sin(t * 6 + k), y, t, t0, 0.25, r + 2 * math.sin(t * 4 + k))
    t1 = M.S.wt(M.S.i, "precisa", 0, 5.0) - 0.6
    if t > t1: pop(img, quote_card(["O PALMEIRAS NÃO", "PRECISA DE VOCÊ"], 70), cx, 740, t, t1, 0.3, -2)
reg("z6", _z6)
def _z7(img, t, d, T):
    tbg(img, "red", T, "lima")
    pop(img, Dt("29/11/2025 • LIMA", 52), cx, 140, t, 0.0)
    pop(img, Ch("FINAL DA LIBERTADORES", 54, WHITE, DK), cx, 260, t, M.S.wt(M.S.i, "final", 0, 2) - 0.2)
    pop(img, Sc("PAL", "FLA", 0, 1, 135), cx + shake(t, 3, 14), 490, t, M.S.wt(M.S.i, "perde", 0, 3) - 0.15)
    pop(img, Nm("DANILO", "GOL DE CABEÇA", 520, (200, 20, 30)), cx, 770, t, M.S.wt(M.S.i, "danilo", 0, 6) - 0.2)
reg("z7", _z7)
reg("z8", SP(("tint", "red"),
             E(0.0, Ch("BRASILEIRÃO 2025", 56, INK, AMB), cx, 150), E("vice", Tx("2º LUGAR", 200, WHITE), cx, 400, sh=10),
             E("flamengo", Lg("FLA", 170), 720, 690), E("flamengo", Tx("CAMPEÃO", 90, RED), 1150, 690)))
def _z9(img, t, d, T):
    tbg(img, "gray", T)
    shelf(img, 10, t, 0.0, 340, 130, step=0.04)
    pop(img, St("2025: ZERO TÍTULOS", 140, RED), cx + shake(t, 1.2, 16), 640, t, M.S.wt(M.S.i, "nenhum", 0, 3) - 0.2, 0.3, -4)
    pop(img, Ch("A 1ª VEZ NA ERA ABEL", 54, INK, WHITE), cx, 820, t, M.S.wt(M.S.i, "primeira", 0, 0.3) - 0.2)
reg("z9", _z9)
def _z10(img, t, d, T):
    tbg(img, "navy", T, "leila")
    X = 1300 if has("leila") else cx
    if has("leila"): pop(img, Pol("leila", 400), 560, 500, t, 0.05, 0.3, -3); credit_for("leila")
    pop(img, Nm("LEILA PEREIRA", "PRESIDENTE DO PALMEIRAS", 760), X, 400, t, M.S.wt(M.S.i, "leila", 0, 1) - 0.2)
    pop(img, St("A DECISÃO", 140, AMB), X, 640, t, M.S.wt(M.S.i, "decisão", 0, 2) - 0.2, 0.3, -4)
reg("z10", _z10)
@functools.lru_cache(2)
def contrato():
    doc = Image.new("RGBA", (620, 420), (0, 0, 0, 0)); dd = ImageDraw.Draw(doc)
    dd.rounded_rectangle((0, 0, 620, 420), 20, fill=(250, 248, 240), outline=INK, width=5)
    dd.text((310, 70), "CONTRATO", font=F("anton", 70), fill=INK, anchor="mm")
    for k in range(4): dd.line((60, 140 + 40 * k, 560, 140 + 40 * k), fill=(180, 180, 180), width=6)
    dd.text((310, 340), "ATÉ DEZ/2027", font=F("anton", 64), fill=GR, anchor="mm"); return doc
def _z11(img, t, d, T):
    tbg(img, "green", T)
    pop(img, Dt("DEZEMBRO DE 2025", 54), cx, 130, t, 0.0)
    pop(img, Ch("0 TAÇAS NA TEMPORADA", 56, WHITE, RED), cx, 260, t, M.S.wt(M.S.i, "sem", 0, 1) - 0.2)
    tr = M.S.wt(M.S.i, "renova", 0, 2) - 0.15
    pop(img, contrato(), cx, 570, t, tr, 0.3, -3)
    pop(img, St("RENOVADO", 110, GR), cx + 220, 720, t, tr + 0.5, 0.25, -12)
reg("z11", _z11)
reg("z12", SP(("tint", "gray"),
              E("teimosia", St("TEIMOSIA?", 160, RED), cx, 400, -4, sh=12), E("ninguém", Tx("NINGUÉM PREVIU", 120, AMB), cx, 680)))

# =====================================================================
# CAP 5 — A VOLTA
reg("cap5", lambda img, t, d, T: chapter_card(img, t, T, 5, "A VOLTA", alt("cent", "abelA"), "color"))
def _v1(img, t, d, T):
    tbg(img, "green", T)
    pop(img, Ch("FINAL DO PAULISTA 2026", 52, INK, AMB), cx, 130, t, 0.0)
    pop(img, Sc("PAL", "NOV", 1, 0, 105, "IDA"), 520, 370, t, M.S.wt(M.S.i, "ida", 0, 2) - 0.2)
    pop(img, Sc("NOV", "PAL", 1, 2, 105, "VOLTA"), 1400, 370, t, M.S.wt(M.S.i, "volta", 0, 3) - 0.2)
    pop(img, Nm("VITOR ROQUE", "GOL DO TÍTULO", 620), cx, 720, t, M.S.wt(M.S.i, "vitor", 0, 4) - 0.2)
reg("v1", _v1)
def _v2(img, t, d, T):
    tbg(img, "green", T)
    tb = M.S.wt(M.S.i, "passa", 0, 2) - 0.2
    pop(img, Tx("11º TÍTULO", 110, GOLD), cx, 140, t, 0.0)
    bars(img, [("ABEL", 11, GR), ("O. BRANDÃO", 10, (120, 120, 130))], t, tb, 600, 340, 11.5, 1000)
    pop(img, St("O MAIS VENCEDOR DA HISTÓRIA", 90, GOLD), cx, 700, t, M.S.wt(M.S.i, "vencedor", 0, 4) - 0.2, 0.3, -3)
reg("v2", _v2)
reg("v3", SP(("photo", ("cent2", "cent"), "color", 140),
             E(0.2, Tx("A TAÇA QUE IMPORTAVA", 120, WHITE), cx, 420), E("outra", St("ERA OUTRA", 120, AMB), cx, 630, -3)))
reg("v4", SP(("tint", "red"),
             E(0.0, Ch("LIBERTADORES 2026 • QUARTAS", 50, WHITE, DK), cx, 140), E("quito", Sc("LDU", "PAL", 3, 2, 120, "ALTITUDE DE QUITO"), cx, 410, sh=10),
             E("pênaltis", Ch("PASSOU NOS PÊNALTIS: 4 x 3", 58, INK, AMB), cx, 710)))
def _v5(img, t, d, T):
    tbg(img, "green", T, "cmig")
    pop(img, Ch("SEMIFINAL • FLUMINENSE", 50, WHITE, DK), cx, 130, t, 0.0)
    pop(img, Ch("DE NOVO NOS PÊNALTIS", 58, INK, AMB), cx, 250, t, M.S.wt(M.S.i, "pênaltis", 0, 2) - 0.2)
    th = M.S.wt(M.S.i, "herói", 0, 4) - 0.3
    if has("cmig"):
        pop(img, Pol("cmig", 340), 540, 620, t, th, 0.3, -4)
        if t > th: credit_for("cmig")
    pop(img, Nm("CARLOS MIGUEL", "O HERÓI IMPROVÁVEL", 680), 1300, 560, t, M.S.wt(M.S.i, "carlos", 0, 5) - 0.2)
    pop(img, St("2 DISPUTAS, 2 VAGAS", 80, GR), 1300, 740, t, M.S.wt(M.S.i, "carlos", 0, 5) + 0.3, 0.3, -3)
reg("v5", _v5)
reg("v6", SP(("photo", ("cent", "cent2"), "color", 140),
             E(0.0, Dt("28/11/2026 • FINAL DA LIBERTADORES", 50), cx, 140), E("estudiantes", Sc("PAL", "EST", 0, 0, 125), cx, 400),
             E("centenário", Tx("CENTENÁRIO, DE NOVO", 120), cx, 720)))
def _v7(img, t, d, T):
    tbg(img, "green", T, "sosa")
    tg = M.S.wt(M.S.i, "empurra", 0, 4) - 0.1
    pop(img, pitch(880, 500, t, [(0.45, 0.2), (0.75, 0.3), (0.86, 0.48), (0.99, 0.52)], M.S.wt(M.S.i, "arias", 0, 2) - 0.2, 1.5), 560, 500, t, 0.1)
    pop(img, Sc("PAL", "EST", 1 if t > tg else 0, 0, 100), 1400, 270, t, 0.0)
    pop(img, Ch("51' ARIAS → RAMÓN SOSA", 50, INK, AMB), 1400, 480, t, M.S.wt(M.S.i, "sosa", 0, 3) - 0.2)
    if has("sosa"):
        pop(img, Pol("sosa", 280), 1400, 720, t, tg, 0.3, 4)
        if t > tg: credit_for("sosa")
reg("v7", _v7)
def _v8(img, t, d, T):
    tbg(img, "green", T, "cmig")
    tt = M.S.wt(M.S.i, "tetracampeão", 0, 4) - 0.2
    if t < tt:
        if has("cmig"): pop(img, Pol("cmig", 300), 330, 520, t, 0.0, 0.3, -5); credit_for("cmig")
        pop(img, Ch("BICICLETA DO CARRILLO: DEFENDEU", 52, INK, WHITE), cx, 330, t, M.S.wt(M.S.i, "bicicleta", 0, 1) - 0.2, 0.3, -2)
        pop(img, Ch("CABEÇADA DO CETRÉ: DEFENDEU", 52, INK, WHITE), cx, 500, t, M.S.wt(M.S.i, "cabeçada", 0, 2) - 0.2, 0.3, 2)
    else:
        img.alpha_composite(rays(W, H, cx, 420, T, (255, 230, 140), 14, 60))
        pop(img, taca(280), cx, 400, t, tt); pop(img, St("TETRACAMPEÃO DA AMÉRICA", 100, GOLD), cx, 720, t, tt + 0.2, 0.3, -3)
        img.alpha_composite(confetti(W, H, t - tt, seed=5))
reg("v8", _v8)
def _v9(img, t, d, T):
    tbg(img, "green", T, "abelA")
    if has("abelA"): u = ease(t / 0.5); paste(img, cutout("abelA", 860), 1450, 600 + 40 * (1 - u), u); credit_for("abelA")
    for k, y in enumerate(("2020", "2021", "2026")):
        pop(img, taca(160), 330 + 270 * k, 380, t, 0.2 + 0.25 * k); pop(img, Ch(y, 50, INK, AMB), 330 + 270 * k, 560, t, 0.3 + 0.25 * k)
    pop(img, St("TRI COM O MESMO CLUBE", 90, GOLD), 600, 750, t, M.S.wt(M.S.i, "mesmo", 0, 2) - 0.2, 0.3, -3)
reg("v9", _v9)
reg("v10", SP(("photo", "mane", "color", 140, 0, "navy"),
              E(0.0, Dt("06/12/2026 • 8 DIAS DEPOIS", 52), cx, 130), E("copa", Ch("FINAL DA COPA DO BRASIL", 60, INK, AMB), cx, 270),
              E("único", St("1ª FINAL EM JOGO ÚNICO", 90, RED), cx, 450, -3), E("mané", Tx("MANÉ GARRINCHA", 130), cx, 690)))
reg("v11", SP(("tint", "navy"),
              E(0.2, Lg("GRE", 320), cx, 400, sh=12), E("mesmo", Ch("O MESMO DA FINAL DE 2020", 60, INK, AMB), cx, 730)))
def _v12(img, t, d, T):
    tbg(img, "green", T, "flaco")
    tf, ta = M.S.wt(M.S.i, "flaco", 0, 2) - 0.15, M.S.wt(M.S.i, "arias", 0, 5) - 0.15
    g = (1 if t > tf + 0.6 else 0) + (1 if t > ta + 0.6 else 0)
    pop(img, Sc("GRE", "PAL", 0, g, 110), cx + shake(t, tf + 0.6) + shake(t, ta + 0.6), 210, t, 0.0)
    pop(img, Ch("VAR", 60, WHITE, (40, 60, 200)), 300, 430, t, M.S.wt(M.S.i, "var", 0, 1) - 0.2, 0.3, -5)
    if has("flaco"): pop(img, Pol("flaco", 300), 620, 600, t, tf, 0.3, -4)
    pop(img, Nm("FLACO LÓPEZ", "25' • PÊNALTI", 520), 620, 820, t, tf)
    if has("arias"): pop(img, Pol("arias", 300), 1300, 600, t, ta, 0.3, 4)
    pop(img, Nm("JHON ARIAS", "40' • ERRO NA SAÍDA", 560), 1300, 820, t, ta)
    k = "arias" if (t > ta and has("arias")) else "flaco"
    if has(k) and t > tf: credit_for(k)
reg("v12", _v12)
def _v13(img, t, d, T):
    tbg(img, "red", T, "mane")
    tw = M.S.wt(M.S.i, "wallace", 0, 1) - 0.15; tr = M.S.wt(M.S.i, "expulso", 0, 4) - 0.15
    pop(img, Sc("GRE", "PAL", 1 if t > tw + 0.4 else 0, 2, 115), cx + shake(t, tw + 0.4), 220, t, 0.0)
    pop(img, Ch("WALLACE, DE CABEÇA", 54, WHITE, (40, 120, 200)), 520, 460, t, tw)
    pop(img, redcard(110, 150), 1200, 470, t, tr, 0.25, -8); pop(img, Ch("VITOR ROQUE EXPULSO", 50, WHITE, RED), 1470, 600, t, tr + 0.1)
    pop(img, St("SUFOCO", 150, RED), cx + shake(t, 4, 16), 780, t, M.S.wt(M.S.i, "sufoco", 0, 6) - 0.2, 0.3, -4)
reg("v13", _v13)
def _v14(img, t, d, T):
    tbg(img, "green", T, "mane"); img.alpha_composite(rays(W, H, cx, 430, T, (255, 230, 140), 14, 60))
    tc = M.S.wt(M.S.i, "pentacampeão", 0, 2)
    pop(img, Sc("GRE", "PAL", 1, 2, 100), cx, 150, t, 0.0)
    pop(img, mini_taca(260), cx, 440, t, tc - 0.2)
    pop(img, St("PENTACAMPEÃO DA COPA DO BRASIL", 88, GOLD), cx, 690, t, tc, 0.3, -3)
    pop(img, Ch("67.072 TORCEDORES", 54, INK, WHITE), cx, 830, t, M.S.wt(M.S.i, "sessenta", 0, 4) - 0.2)
    if t > tc: img.alpha_composite(confetti(W, H, t - tc, seed=9))
reg("v14", _v14)
def _v15(img, t, d, T):
    tbg(img, "green", T)
    pop(img, odometer(13, 2, 220, t, 0.8), cx, 230, t, 0.0); pop(img, Tx("TAÇAS", 100, GOLD), cx, 390, t, 0.3)
    shelf(img, 13, t, 0.3, 580, 120, step=0.05)
    pop(img, Ch("PAULISTA • LIBERTADORES • COPA DO BRASIL", 46, INK, AMB), cx, 800, t, M.S.wt(M.S.i, "três", 0, 1.5) - 0.2)
reg("v15", _v15)

# =====================================================================
# CAP 6 — A FRASE
reg("cap6", lambda img, t, d, T: chapter_card(img, t, T, 6, "A FRASE", alt("abelB", "abelA"), "color"))
def _f1(img, t, d, T):
    tbg(img, "navy", T, "abelB")
    inner = cover(photo("abelB"), 1.0).convert("RGBA") if has("abelB") else Image.new("RGBA", (16, 9), (30, 30, 40, 255))
    pop(img, tv_frame(880, 495, inner), cx, 470, t, 0.0)
    pop(img, Ch("FECHAMENTO SPORTV • 06/12/2026", 46, WHITE, RED), cx, 100, t, M.S.wt(M.S.i, "fechamento", 0, 1) - 0.2)
    if has("abelB"): credit_for("abelB")
reg("f1", _f1)
def _f2(img, t, d, T):
    tbg(img, "navy", T, "abelB")
    L = [("“O MAIOR DESAFIO É PENSAR", ("maior", 0)), ("QUANDO VAI SER A DESPEDIDA.", ("despedida", 0)), ("SEI QUE ELA VAI ACONTECER UM DIA.", ("sei", 0)),
         ("NÃO QUERO QUE ACONTEÇA…", ("não", 0)), ("MAS VAI ACONTECER UM DIA.”", ("mas", 0))]
    p = panel(1500, 640, (245, 240, 230, 238), 30); d2 = ImageDraw.Draw(p); d2.rectangle((0, 0, 20, 640), fill=GR)
    for k, (s, (kw, nth)) in enumerate(L):
        if t >= M.S.wt(M.S.i, kw, nth, 0.5 + 2.2 * k) - 0.15:
            d2.text((70, 80 + 120 * k), s, font=F("anton", 76), fill=RED if k in (1, 4) else INK, anchor="lm")
    paste(img, p, cx, 440, ease(t / 0.4))
    pop(img, Ch("ABEL FERREIRA", 46, WHITE, DK), cx, 820, t, 0.3)
reg("f2", _f2)
reg("f3", SP(("photo", ("abelF", "abelE", "abelA"), "color", 130),
             E(0.3, quote_card(["“EU AMO TRABALHAR", "NO PALMEIRAS”"], 80), cx, 640, -2)))
def _f4(img, t, d, T):
    tbg(img, "navy", T, "leila")
    pop(img, contrato(), cx, 380, t, 0.0, 0.3, -2)
    pop(img, Ch("MESMO MÊS EM QUE ACABA O MANDATO DA LEILA", 50, INK, AMB), cx, 700, t, M.S.wt(M.S.i, "mandato", 0, 3) - 0.3)
reg("f4", _f4)
reg("f5", SP(("tint", "green"), E("números", Tx("OS NÚMEROS", 200, GOLD), cx, 410), E("construiu", Ch("DA ERA ABEL", 70, INK, WHITE), cx, 630)))
def _f6(img, t, d, T):
    tbg(img, "navy", T)
    tn = M.S.wt(M.S.i, "duzentas", 0, 1) - 0.2
    if t > tn: pop(img, odometer(270, 3, 240, t - tn, 1.0), cx, 290, t, tn)
    pop(img, Tx("VITÓRIAS", 110, GOLD), cx, 470, t, tn + 0.4)
    pop(img, Ch("NOV/2020 → NOV/2026", 50, INK, WHITE), cx, 600, t, tn + 0.6)
    pop(img, St("Nº 1 DO MUNDO NO PERÍODO", 90, GR), cx, 770, t, M.S.wt(M.S.i, "nenhum", 0, 4) - 0.2, 0.3, -3)
    if t > M.S.wt(M.S.i, "flashscore", 0, 4) - 0.2: paste(img, Tx("FONTE: FLASHSCORE / A BOLA", 30, (230, 230, 230), "anton", 3), 1680, 880, 0.9)
reg("f6", _f6)
def _f7(img, t, d, T):
    tbg(img, "navy", T)
    pop(img, Ch("VITÓRIAS DESDE NOV/2020 • FLASHSCORE", 46, INK, AMB), cx, 150, t, 0.0)
    bars(img, [("ABEL", 270, GR), ("GUARDIOLA", 240, (110, 170, 230))], t, 0.1, 600, 330, 290, 1000)
    tm = M.S.wt(M.S.i, "melhor", 0, 5) - 0.2
    if t < tm: pop(img, St("+30", 150, GR), cx, 700, t, M.S.wt(M.S.i, "quarenta", 0, 3), 0.3, -4)
    else: pop(img, Ch("MELHOR ANO: 2022 • 48 VITÓRIAS", 56, INK, AMB), cx, 720, t, tm, 0.3, -2)
reg("f7", _f7)
def _f8(img, t, d, T):
    tbg(img, "green", T)
    items = [("3", "LIBERTADORES", "três"), ("2", "BRASILEIROS", "dois"), ("2", "COPAS DO BRASIL", "duas"), ("4", "PAULISTAS", "quatro"), ("1", "RECOPA", "recopa"), ("1", "SUPERCOPA", "supercopa")]
    pop(img, Tx("13 TÍTULOS", 120, GOLD), cx, 120, t, 0.0)
    for k, (n, lab, kw) in enumerate(items):
        x = 540 + 840 * (k % 2); y = 310 + 190 * (k // 2)
        t0 = M.S.wt(M.S.i, kw, 0, 0.8 + 0.8 * k) - 0.2
        if t < t0: continue
        p = panel(780, 160, (12, 14, 20, 230), 24); dd = ImageDraw.Draw(p)
        p.alpha_composite(mini_taca(110), (24, 25)); dd.text((180, 80), n, font=F("anton", 110), fill=GOLD, anchor="lm"); dd.text((290, 80), lab, font=F("anton", 70), fill=WHITE, anchor="lm")
        pop(img, p, x, y, t, t0, 0.25)
reg("f8", _f8)
def _f9(img, t, d, T):
    tbg(img, "gray", T)
    shelf(img, 13, t, 0.0, 380, 110, step=0.03)
    tq = M.S.wt(M.S.i, "não", 0, 1.5) - 0.2
    box = Image.new("RGBA", (170, 200), (0, 0, 0, 0)); bd = ImageDraw.Draw(box); bd.rounded_rectangle((0, 0, 170, 200), 20, outline=AMB, width=6)
    bd.text((85, 100), "?", font=F("anton", 140), fill=AMB, anchor="mm")
    pop(img, box, cx, 610, t, tq, 0.3)
    pop(img, St("FALTA UMA", 130, RED), cx, 830, t, tq + 0.3, 0.3, -4)
reg("f9", _f9)
def _f10(img, t, d, T):
    tbg(img, "gray", T, "doha")
    pop(img, Tx("O MUNDIAL", 220, WHITE, "anton", 10), cx, 320, t, 0.0)
    for k, (s, kw) in enumerate((("CATAR 2021", "catar"), ("ABU DHABI 2022", "abu"), ("CHELSEA 2025", "chelsea"))):
        pop(img, St(s, 64, RED), cx + (k - 1) * 600, 600 + (k % 2) * 150, t, M.S.wt(M.S.i, kw, 0, 1 + k) - 0.2, 0.3, (-4, 3, -2)[k])
reg("f10", _f10)
def _f11(img, t, d, T):
    tbg(img, "navy", T, "doha")
    pop(img, Dt("DEZEMBRO DE 2026 • CATAR", 52), cx, 130, t, 0.0)
    pop(img, Tx("COPA INTERCONTINENTAL DA FIFA", 100, WHITE), cx, 300, t, M.S.wt(M.S.i, "intercontinental", 0, 2) - 0.3)
    pop(img, Lg("PAL", 220), 660, 600, t, M.S.wt(M.S.i, "palmeiras", 0, 1) - 0.2)
    tp = M.S.wt(M.S.i, "psg", 0, 4) - 0.2
    pop(img, Tx("x", 100, AMB), cx, 600, t, tp); pop(img, Lg("PSG", 220), 1260, 600, t, tp)
    pop(img, Ch("ESPERANDO NA FINAL", 50, INK, AMB), 1260, 800, t, M.S.wt(M.S.i, "esperando", 0, 5) - 0.2)
reg("f11", _f11)
def _f12(img, t, d, T):
    tbg(img, "green", T, "abelA")
    if has("abelA"): u = ease(t / 0.6); paste(img, cutout("abelA", 900), 1430, 600 + 40 * (1 - u), u); credit_for("abelA")
    tf = M.S.wt(M.S.i, "fora", 0, 2.5) - 0.15
    pop(img, St("FORA, ABEL", 100, RED), 600, 300, t, tf, 0.25, -6)
    tm = M.S.wt(M.S.i, "maior", 0, 6) - 0.2
    if t > tm:
        u = ease((t - tm) / 0.3); ImageDraw.Draw(img).line((330, 300, 330 + 540 * u, 300), fill=WHITE, width=14)
    pop(img, Tx("O MAIOR DA HISTÓRIA", 100, GOLD), 600, 520, t, tm)
    pop(img, Lg("PAL", 170), 600, 720, t, tm + 0.2)
reg("f12", _f12)
@functools.lru_cache(4)
def _btn(s, col):
    b = Image.new("RGBA", (460, 220), (0, 0, 0, 0)); bd = ImageDraw.Draw(b); bd.rounded_rectangle((0, 0, 460, 220), 36, fill=col, outline=WHITE, width=6)
    bd.text((230, 110), s, font=F("anton", 140), fill=WHITE, anchor="mm"); return b
def _f13(img, t, d, T):
    tbg(img, "navy", T)
    pop(img, Tx("O ABEL JÁ É MAIOR QUE O FELIPÃO?", 96, WHITE), cx, 230, t, 0.1)
    for k, (s, col) in enumerate((("SIM", GR), ("NÃO", RED))):
        pop(img, _btn(s, col), cx - 300 + 600 * k, 520, t, M.S.wt(M.S.i, s.lower(), 0, 2 + k) - 0.2, 0.3, (-3, 3)[k])
    tc = M.S.wt(M.S.i, "comenta", 0, 4) - 0.2
    if t > tc:
        box = panel(900, 120, (250, 250, 250, 245), 26); dd = ImageDraw.Draw(box)
        n = int(min(1, (t - tc) / 0.8) * 3); dd.text((40, 60), "Comentar: " + "SIM"[:n] + ("|" if int(t * 3) % 2 else ""), font=font("blk", 46), fill=INK, anchor="lm")
        pop(img, box, cx, 770, t, tc)
reg("f13", _f13)
CRED = ["Músicas: Kevin MacLeod (incompetech.com) — Interloper, Crossing the Chasm, Ouroboros, Rynos Theme, Malicious, Clash Defiant, Dreamer — CC BY 4.0",
        "Fotos: Wikimedia Commons (autores e licenças na tela e na descrição) • Escudos: marcas dos clubes, uso informativo",
        "Fontes: ESPN, Gazeta Esportiva, Placar, Flashscore, A Bola, CNN Brasil, O Liberal, La Nación, Folha PE, Metrópoles, Wikipedia"]
def _f14(img, t, d, T):
    tbg(img, "green", T)
    pop(img, Lg("PAL", 190), cx, 170, t, 0.0)
    pop(img, Tx("SYLENCE FC", 110, WHITE), cx, 340, t, 0.1)
    pop(img, Ch("LONGOS TODA QUARTA E DOMINGO", 52, INK, AMB), cx, 470, t, M.S.wt(M.S.i, "quarta", 0, 2) - 0.3)
    pop(img, Ch("INSCREVA-SE", 60, WHITE, RED), cx, 590, t, M.S.wt(M.S.i, "inscreve", 0, 1) - 0.2)
    for k, s in enumerate(CRED): paste(img, text_el(s, font("sb", 24), (235, 235, 235), 3), cx, 720 + 40 * k, ease((t - 0.5) / 0.5))
reg("f14", _f14)

# ---------- HUD em todas as cenas ----------
for _n, _f in list(SCN.items()):
    def _wrap(f=_f, n=_n):
        def g(img, t, d, T):
            f(img, t, d, T); hud(img, n, t)
        return g
    SCN[_n] = _wrap()
