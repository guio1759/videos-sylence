"""Empire Math v4 (17/12/2026) — pedido do usuário: vídeos com mais criatividade, animação, transições em que uma coisa
se abre na outra (não só corte de tela), fontes bonitas, segunda voz, música que às vezes some, efeitos sonoros fluidos.
Este módulo carrega as fontes novas, registra cenas novas (doc, scene) e as transições, por cima do engine/gfx3 do v2.
Importar ANTES de usar o engine:  import v4; E = v4.E"""
import os, sys, math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, "/home/claude/vs/toolkit/common")
FD4 = "/home/claude/vs/assets/fonts/v3/"

# ---------- 1. fontes: uma família só (Inter Tight) no lugar de Anton/Bebas; Caveat continua nas anotações à mão
import fonts as _F
_orig = _F.F.__wrapped__ if hasattr(_F.F, "__wrapped__") else _F.F


@functools.lru_cache(256)
def F4(name, size):
    if name in ("anton", "bebas"):
        f = ImageFont.truetype(FD4 + "InterTight[wght].ttf", int(size * (0.95 if name == "anton" else 0.8)))
        try: f.set_variation_by_axes([900 if name == "anton" else 800])
        except Exception: pass
        return f
    return _orig(name, size)


_F.F = F4
import engine as E  # noqa: E402  (usa F4 via "from fonts import F")
E.FF = F4
import gfx3 as G  # noqa: E402
G.FF = F4


def fi4(size, bold=False):
    f = ImageFont.truetype(FD4 + "InterTight[wght].ttf", int(size))
    try: f.set_variation_by_axes([700 if bold else 560])
    except Exception: pass
    return f


E.fi = fi4

# ---------- 2. cenas novas
def sc_doc(img, t, dur, head, lines, stamp):
    """documento oficial (tribunal/SEC) em papel, linhas digitadas e carimbo vermelho batendo"""
    W, H = E.W, E.H; G.paper(img, t); d = ImageDraw.Draw(img, "RGBA")
    pw, ph = (W * 0.56, H * 0.84) if W > H else (W * 0.86, H * 0.56)
    x0, y0 = W / 2 - pw / 2, H / 2 - ph / 2 + (1 - E.ease(t / 0.5)) * H * 0.3
    sheet = Image.new("RGBA", (int(pw), int(ph)), (250, 248, 240, 255)); ds = ImageDraw.Draw(sheet)
    for k in range(0, int(ph), 34): ds.line((0, k, pw, k), fill=(236, 232, 220), width=1)
    fh = fi4(E.S(30), True); ds.text((pw / 2, E.S(70)), head, font=fh, fill=(30, 30, 30), anchor="mm")
    ds.line((E.S(50), E.S(110), pw - E.S(50), E.S(110)), fill=(40, 40, 40), width=3)
    fl = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", int(E.S(36))) if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf") else fi4(E.S(30))
    per = max(0.35, (dur * 0.5) / max(1, len(lines)))
    for i, ln in enumerate(lines):
        n = int(len(ln) * E.ease((t - 0.4 - i * per) / max(0.3, per * 0.9)))
        ds.text((E.S(60), E.S(180) + i * E.S(76)), ln[:n], font=fl, fill=(20, 20, 20))
    sh = Image.new("RGBA", (sheet.width + 80, sheet.height + 80), (0, 0, 0, 0)); sh.paste((0, 0, 0, 150), (40, 52), sheet)
    sh = sh.filter(ImageFilter.GaussianBlur(E.S(16))); img.paste(sh, (int(x0 - 40), int(y0 - 40)), sh)
    rot = sheet.rotate(-1.5, expand=True, resample=Image.BICUBIC); img.paste(rot, (int(x0), int(y0)), rot)
    ts = 0.5 + len(lines) * per + 0.2
    if stamp and t > ts:  # carimbo batendo (escala 1.6 -> 1)
        u = E.ease((t - ts) / 0.22); sz = E.S(120) * (1.6 - 0.6 * u)
        st = Image.new("RGBA", (int(sz * 6), int(sz * 1.8)), (0, 0, 0, 0)); dst = ImageDraw.Draw(st)
        fs = F4("anton", sz); dst.rounded_rectangle((8, 8, st.width - 8, st.height - 8), 18, outline=(200, 20, 30, 230), width=int(sz * 0.09))
        dst.text((st.width / 2, st.height / 2), stamp, font=fs, fill=(200, 20, 30, 230), anchor="mm")
        st = st.crop(st.getbbox()).rotate(-12, expand=True, resample=Image.BICUBIC)
        img.paste(st, (int(W / 2 - st.width / 2 + E.S(60)), int(y0 + ph * 0.72 - st.height / 2)), st)


def sc_scene(img, t, dur, key, caption=""):
    """imagem em tela cheia (foto real ou cena gerada a partir dela): push-in lento + varredura de luz + legenda opcional"""
    W, H = E.W, E.H
    cr = E.kb(img, key, t, dur, "color", 1.02, 1.16, (0.5, 0.52), (0.48, 0.45))
    # varredura de luz diagonal
    u = (t / max(dur, 0.1)) * 1.4 - 0.2
    lay = Image.new("L", (W, H), 0); dl = ImageDraw.Draw(lay); x = u * W * 1.4 - W * 0.2
    dl.polygon([(x, 0), (x + W * 0.12, 0), (x - W * 0.2 + W * 0.12, H), (x - W * 0.2, H)], fill=38)
    lay = lay.filter(ImageFilter.GaussianBlur(40)); img.paste((255, 240, 220), (0, 0), lay)
    if caption:
        d = ImageDraw.Draw(img); f = fi4(E.S(54), True); a = E.ease((t - 0.3) / 0.5)
        x0, y0 = E.S(70), H - E.S(170); tw = f.getlength(caption)
        d.rectangle((x0 - E.S(20), y0 - E.S(14), x0 - E.S(20) + (tw + E.S(40)) * a, y0 + E.S(74)), fill=(204, 30, 38))
        if a > 0.6: d.text((x0, y0 + E.S(30)), caption, font=f, fill=(255, 255, 255), anchor="lm")
    return cr


E.EXT.update({"doc": sc_doc, "scene": sc_scene})


def sc_chap4(img, t, dur, n, title):
    """capítulo: número gigante vazado + título em Inter Tight Black, linha que se desenha"""
    W, H = E.W, E.H; d = ImageDraw.Draw(img); u = E.ease(t / 0.7)
    fN = F4("anton", E.S(620)); d.text((W / 2, H * 0.47), str(n), font=fN, fill=None, anchor="mm", stroke_width=int(E.S(4)), stroke_fill=E.mix(E.BG, (90, 80, 60), u))
    f = E.fit_font(title, W * 0.86, int(E.S(190)), lambda s: F4("anton", s))
    d.text((W / 2, H * 0.52), title, font=f, fill=E.mix(E.BG, E.CREAM, E.ease((t - 0.15) / 0.6)), anchor="mm")
    lw = W * 0.22 * u; d.rectangle((W / 2 - lw, H * 0.66, W / 2 + lw, H * 0.66 + E.S(7)), fill=E.GOLD)
    d.text((W / 2, H * 0.36), f"CHAPTER {n}", font=fi4(E.S(40), True), fill=E.mix(E.BG, E.GOLD, u), anchor="mm")


E.sc_chap = sc_chap4
_old_rs = E._render_scene_old


def _rs(img, spec, t, dur, extra=None):
    if spec[0] == "chap": return sc_chap4(img, t, dur, *spec[1:])
    return _old_rs(img, spec, t, dur, extra)


E._render_scene_old = _rs

# ---------- 3. transições: uma cena se abre na outra
TR_DUR = 0.55


def pick_tr(a, b):
    ka, kb_ = a["spec"][0], b["spec"][0]
    if kb_ == "chap" or ka == "chap": return "zoom"
    if kb_ in ("photo", "scene") or ka in ("photo", "scene"): return "circle"
    if kb_ == "doc": return "zoom"
    if kb_ == "big" and (str(b["spec"][1]).startswith(("BUT", "WAIT", "CLOSED", "NO ")) or b["spec"][1] in ("BUT", "WAIT")): return "flash"
    return ("slide", "push_up")[sum(map(ord, str(b["spec"][1:2])[:8])) % 2]


def _zoom(im, z, cx=0.5, cy=0.5):
    W, H = im.size; w2, h2 = W / z, H / z; x0 = (W - w2) * cx; y0 = (H - h2) * cy
    return im.crop((int(x0), int(y0), int(x0 + w2), int(y0 + h2))).resize((W, H), Image.BILINEAR)


def blend_tr(A, B, u, kind):
    """u em 0..1 ao longo da transição; A = cena que sai, B = cena que entra"""
    W, H = A.size; e = u * u * (3 - 2 * u)
    if kind == "zoom":  # mergulha para dentro de A e B surge de dentro
        za = 1 + 2.2 * e ** 1.6; a2 = _zoom(A, za).filter(ImageFilter.GaussianBlur(int(10 * e)))
        b2 = _zoom(B, 1.35 - 0.35 * e); return Image.blend(a2, b2, min(1, max(0, (e - 0.25) / 0.6)))
    if kind == "slide":  # whip pan com borrão de movimento
        dx = int(W * e); out = Image.new("RGB", (W, H)); out.paste(A, (-dx, 0)); out.paste(B, (W - dx, 0))
        bl = int(60 * math.sin(math.pi * u)); return out.filter(ImageFilter.BoxBlur(bl // 6)) if bl > 6 else out
    if kind == "push_up":
        dy = int(H * e); out = Image.new("RGB", (W, H)); out.paste(A, (0, -dy)); out.paste(B, (0, H - dy))
        return out
    if kind == "circle":  # B abre num círculo que cresce, com aro claro
        m = Image.new("L", (W, H), 0); r = (W * 0.62) * e; dm = ImageDraw.Draw(m)
        dm.ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), fill=255); m = m.filter(ImageFilter.GaussianBlur(6))
        out = A.copy(); out.paste(B, (0, 0), m)
        if 0 < e < 1: ImageDraw.Draw(out).ellipse((W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r), outline=(255, 214, 0), width=6)
        return out
    if kind == "flash":  # clarão quente (light leak) no meio
        base = Image.blend(A, B, e); k = math.sin(math.pi * u) ** 1.5
        leak = Image.new("RGB", (W, H), (255, 190, 120)); return Image.blend(base, leak, 0.75 * k)
    return Image.blend(A, B, e)


TR_SFX = {"zoom": ("whoosh_grave", -13), "slide": ("swipe_rapido", -15), "push_up": ("whoosh_2", -17), "circle": ("swish_1", -15), "flash": ("whoosh_boom", -12)}
