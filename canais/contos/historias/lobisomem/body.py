"""Corpo INTEIRO dos personagens (pedido do usuário 17/12: nada de busto voando; corpo inteiro, pé no chão, encaixado no cenário).
fig(F_, nome, expressão, x_pé, y_pé, altura_px, ...) desenha a pessoa de pé no ponto do chão (coordenadas do cenário 1920x1080,
a câmera do Fr aplica zoom/pan igual ao fundo), com sombra no chão, luz/tinta da cena e adereço na mão.
Escala por perspectiva: hpx(cena, y_pé, metros) usa a linha do horizonte (altura dos olhos da câmera) de cada fundo."""
import math, random, cairo, numpy as np
from PIL import Image
import chars as C, cast
from chars import c, ell, mix, OUT
# horizonte (y dos olhos da câmera) e pixels-por-metro = s*(y - yh), medidos em cada fundo
PERSP = {"casa_dia": (720, .633), "casa_noite": (844, .61), "cozinha": (357, .625), "cerca": (520, 1.05), "galinheiro": (600, .76),
         "canavial": (600, .59), "portao": (580, 1.02), "quarto": (540, .625)}
ALT = {"tio": 1.80, "tio_suj": 1.80, "tonho": 1.68, "voce": 1.58}
def hpx(bgn, y, who): yh, s = PERSP[bgn]; return max(40, s * (y - yh) * ALT[who])
LOOK = {  # roupa de cada um (calça, sapato, manga comprida?, xadrez?, cinto, suspensório)
 "voce": dict(pants=c(52, 74, 112), shoe=c(230, 230, 226), sole=c(150, 40, 40), long=False, plaid=False, belt=False),
 "tio": dict(pants=c(96, 72, 50), shoe=c(70, 40, 24), sole=c(40, 24, 14), long=True, plaid=True, belt=True),
 "tio_suj": dict(pants=c(96, 72, 50), shoe=c(70, 40, 24), sole=c(40, 24, 14), long=True, plaid=True, belt=True, mud=True),
 "tonho": dict(pants=c(84, 84, 80), shoe=c(60, 42, 30), sole=c(30, 20, 14), long=False, plaid=False, belt=False, susp=c(70, 46, 30)),
}
def _st(ctx, col=OUT, w=5):
    ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def tube(ctx, pts, w, col, ow=4.5):
    """membro como tubo: contorno escuro largo + cor por cima (juntas redondas, sem disco no joelho)"""
    for lw, cc in ((w + 2 * ow, mix(col, (0, 0, 0), .6)), (w, col)):
        ctx.move_to(*pts[0])
        for q in pts[1:]: ctx.line_to(*q)
        ctx.set_source_rgb(*cc); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def limb(ctx, a, b, w0, w1, col, out=True): tube(ctx, [a, b], (w0 + w1) / 2, col)
def arm_pts(side, pose, t):
    """ombro, cotovelo, pulso (unidades: pé em 0, topo da cabeça em -1000)"""
    sx = side; sh = (sx * 112, -800); sw = math.sin(t * 1.6 + sx) * 4
    if pose == "gun" and sx > 0: return sh, (sx * 168, -690), (sx * 150, -770)
    if pose in ("lamp",) and sx > 0: return sh, (sx * 148, -650), (sx * 150, -500)
    if pose == "cheese": return sh, (sx * 140, -660), (sx * 60, -610)
    if pose == "palms": return sh, (sx * 165, -660), (sx * 120, -760)
    if pose == "machete" and sx > 0: return sh, (sx * 160, -690), (sx * 120, -820)
    if pose == "fist": return sh, (sx * 138, -650), (sx * 50, -620)
    return sh, (sx * 136 + sw * .3, -640), (sx * 128 + sw, -480)
def draw_body(ctx, name, p, t, mouth=None, pose="rest", walk=0.0, tilt=0.0, prop_t=0.0):
    cfg = C.CFG[name]; L = LOOK[name]; top, inner = cfg["top"]; skin = cfg["skin"]; br = math.sin(t * 2.0) * 3
    kid = cfg["age"] < .2; hs = 1.06 if kid else 1.0
    ctx.save()
    if kid: ctx.translate(0, 0)
    # --- pernas
    for sx in (-1, 1):
        a = math.sin(walk * 2 * math.pi) * .32 * sx if walk else 0
        ctx.save(); ctx.translate(sx * 46, -515); ctx.rotate(a)
        tube(ctx, [(0, 0), (sx * 4, 245), (sx * 2, 462)], 78, L["pants"])
        if L.get("mud"):
            for k in range(4): ell(ctx, sx * 8 + k * 6 - 10, 380 + k * 22, 10, 6); ctx.set_source_rgba(.35, .22, .1, .7); ctx.fill()
        ctx.move_to(sx * 2 - 34, 470); ctx.curve_to(sx * 2 - 40, 440, sx * 2 + 30, 440, sx * 2 + 36, 470); ctx.line_to(sx * 2 + sx * 30 + 10, 505); ctx.line_to(sx * 2 - 40 + (sx < 0) * -10, 505); ctx.close_path()
        ctx.set_source_rgb(*L["shoe"]); ctx.fill_preserve(); _st(ctx, mix(L["shoe"], (0, 0, 0), .6), 4)
        ctx.rectangle(sx * 2 - 44, 498, 88, 10); ctx.set_source_rgb(*L["sole"]); ctx.fill()
        ctx.restore()
    # --- braço de trás e tronco
    def arm(sx):
        s0, e0, w0 = arm_pts(sx, pose, t)
        if L["long"]: tube(ctx, [s0, e0, w0], 56, top)
        else:
            mid = (s0[0] + (e0[0] - s0[0]) * .55, s0[1] + (e0[1] - s0[1]) * .55); tube(ctx, [mid, e0, w0], 44, skin); tube(ctx, [s0, mid], 64, top)
        hand_bandage = (name == "tonho" and sx < 0 and prop_t >= 1)
        ell(ctx, w0[0], w0[1] + 18, 26, 30); ctx.set_source_rgb(*(c(240, 238, 230) if hand_bandage else skin)); ctx.fill_preserve(); _st(ctx, mix(skin, (0, 0, 0), .5), 3.5)
        return w0
    ctx.move_to(-122, -800 + br); ctx.curve_to(-140, -700, -112, -600, -100, -500); ctx.line_to(100, -500); ctx.curve_to(112, -600, 140, -700, 122, -800 + br)
    ctx.curve_to(60, -828 + br, -60, -828 + br, -122, -800 + br); ctx.close_path()
    g = cairo.LinearGradient(-140, 0, 140, 0); g.add_color_stop_rgb(0, *mix(top, (0, 0, 0), .25)); g.add_color_stop_rgb(.5, *top); g.add_color_stop_rgb(1, *mix(top, (0, 0, 0), .45))
    ctx.set_source(g); ctx.fill_preserve(); path_torso = ctx.copy_path(); _st(ctx, mix(top, (0, 0, 0), .6), 5)
    if L["plaid"]:
        ctx.save(); ctx.append_path(path_torso); ctx.clip()
        for k in range(-6, 7): ctx.rectangle(k * 46 - 6, -840, 12, 360); ctx.set_source_rgba(.08, .04, .04, .35); ctx.fill()
        for k in range(0, 8): ctx.rectangle(-150, -820 + k * 46, 300, 10); ctx.set_source_rgba(.08, .04, .04, .3); ctx.fill()
        for k in range(-6, 7): ctx.rectangle(k * 46 + 14, -840, 4, 360); ctx.set_source_rgba(1, .9, .7, .25); ctx.fill()
        ctx.restore()
    # gola / decote
    if L["plaid"] or name == "tonho":
        ctx.move_to(-40, -815 + br); ctx.line_to(0, -742); ctx.line_to(40, -815 + br); ctx.close_path(); ctx.set_source_rgb(*inner); ctx.fill()
        for sx in (-1, 1): ctx.move_to(sx * 42, -818 + br); ctx.line_to(sx * 8, -760); ctx.line_to(sx * 30, -748); _st(ctx, mix(top, (0, 0, 0), .5), 4)
        for k in range(4): ell(ctx, 0, -720 + k * 50, 4, 4); ctx.set_source_rgb(.9, .85, .75); ctx.fill()
    else:
        ctx.move_to(-38, -816 + br); ctx.curve_to(-26, -785, 26, -785, 38, -816 + br); _st(ctx, mix(top, (1, 1, 1), .2), 10)
    if L.get("susp"):
        for sx in (-1, 1): ctx.move_to(sx * 70, -815); ctx.line_to(sx * 58, -505); _st(ctx, L["susp"], 12)
    if L["belt"]:
        ctx.rectangle(-102, -528, 204, 26); ctx.set_source_rgb(.18, .1, .06); ctx.fill(); ctx.rectangle(-16, -530, 32, 30); ctx.set_source_rgb(.75, .62, .3); ctx.fill()
    hands = [arm(-1), arm(1)]
    # pescoço
    ctx.move_to(-30, -850); ctx.line_to(-34, -805 + br); ctx.curve_to(-12, -792 + br, 12, -792 + br, 34, -805 + br); ctx.line_to(30, -850); ctx.close_path()
    g = cairo.LinearGradient(0, -850, 0, -800); g.add_color_stop_rgb(0, *mix(skin, (0, 0, 0), .35)); g.add_color_stop_rgb(1, *skin); ctx.set_source(g); ctx.fill()
    # cabeça (o rosto do chars: raio ~95 -> escala .6)
    ctx.save(); ctx.translate(math.sin(t * 1.3) * 1.2, -912 + math.sin(t * 2.0) * 1.5); ctx.rotate(tilt + math.sin(t * .9) * .012); ctx.scale(.6 * hs, .6 * hs)
    cast.head(ctx, cfg, p, t, mouth); ctx.restore()
    ctx.restore()
    return hands
def prop(ctx, kind, hands, t, k=0.0):
    (lx, ly), (rx, ry) = hands
    if kind == "gun":
        ctx.save(); ctx.translate(rx + 40, ry + 10); ctx.rotate(-1.22); ctx.rectangle(0, -9, 440, 18); ctx.set_source_rgb(.15, .14, .14); ctx.fill()
        ctx.move_to(-10, -14); ctx.line_to(-170, -30); ctx.line_to(-180, 24); ctx.line_to(-10, 14); ctx.close_path(); ctx.set_source_rgb(.38, .22, .1); ctx.fill(); ctx.restore()
    elif kind == "lamp":
        x, y = rx, ry + 40; ctx.move_to(x, y - 40); ctx.line_to(x, y - 10); _st(ctx, (.2, .2, .2), 4)
        ctx.rectangle(x - 26, y - 10, 52, 70); ctx.set_source_rgba(1, .8, .4, .95); ctx.fill(); ctx.rectangle(x - 30, y + 60, 60, 12); ctx.rectangle(x - 30, y - 18, 60, 10); ctx.set_source_rgb(.2, .2, .2); ctx.fill()
    elif kind == "cheese":
        x, y = (lx + rx) / 2, ly + 10
        ell(ctx, x, y + 26, 70, 26); ctx.set_source_rgb(.92, .86, .62); ctx.fill(); ctx.rectangle(x - 70, y - 10, 140, 36); ctx.fill(); ell(ctx, x, y - 10, 70, 26); ctx.set_source_rgb(1, .96, .78); ctx.fill()
    elif kind == "machete":
        ctx.save(); ctx.translate(rx, ry); ctx.rotate(-1.75); ctx.rectangle(-10, -10, 60, 20); ctx.set_source_rgb(.25, .14, .07); ctx.fill()
        ctx.move_to(50, -14); ctx.line_to(330, -26); ctx.curve_to(370, -16, 370, 10, 330, 18); ctx.line_to(50, 14); ctx.close_path(); ctx.set_source_rgb(.78, .8, .84); ctx.fill(); ctx.restore()
LAYER = {}
def fig(F_, name, expr, x, y, h, talk=None, look=None, tilt=0.0, blink=True, pose="rest", walk=0.0, props=(), tint=(1, 1, 1), shadow=.45, sil=False, rim=None, off=0.0, flip=False):
    """desenha a pessoa com os pés em (x,y) do cenário e altura h (px do cenário)."""
    T = F_.T; p = dict(C.EXP[expr]) if isinstance(expr, str) else dict(expr)
    if blink and p["glint"] < .3 and p["monster"] < .5 and p["eye_open"] > .3:
        u = (T + off + (hash(name) % 7) * .37) % 3.6
        if u < .16: p["eye_open"] *= abs(u - .08) / .08
    if look: p["look_x"], p["look_y"] = look
    mouth = F_.__class__.__dict__.get("_lip", None)
    import base as BB
    m = BB.lipm(talk, T) if talk else None
    W, H = 1920, 1080; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cx = cairo.Context(s)
    cx.translate(W / 2, H / 2); cx.scale(F_.z, F_.z); cx.translate(-F_.cx, -F_.cy)
    sc = h / 1000.0
    if shadow > 0:   # sombra no chão
        g = cairo.RadialGradient(x, y, 0, x, y, 170 * sc); g.add_color_stop_rgba(0, 0, 0, 0, shadow); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        cx.save(); cx.translate(x, y); cx.scale(1, .18); cx.translate(-x, -y); cx.set_source(g); cx.arc(x, y, 170 * sc, 0, 6.3); cx.fill(); cx.restore()
    cx.save(); cx.translate(x, y); cx.scale(-sc if flip else sc, sc)
    hands = draw_body(cx, name, p, T + off, m, pose, walk, tilt, 1 if "bandage" in props else 0)
    for pr in props:
        if pr != "bandage": prop(cx, pr, hands, T)
    cx.restore()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); rgb = a[:, :, [2, 1, 0]].astype(np.float32)
    if sil: rgb[:] = np.array((8, 8, 14), np.float32) * (a[:, :, 3:4] / 255.0)
    elif tint != (1, 1, 1): rgb = rgb * np.array(tint, np.float32)
    lay = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), a[:, :, 3]]), "RGBA")
    F_.flush(); F_.img.alpha_composite(lay)
    return lay
