"""QUA 23/12 12:30 — VOCÊ PREFERE? edição SUPERCOPA (Flamengo x Palmeiras, 24/01/2027, Brasília; faltam 32 dias).
Fontes: Revista Oeste 06/12 (atual. 18/12) e Correio da Manhã/Flashscore (Supercopa 24/01/2027, Fla campeão brasileiro 2026, Palmeiras campeão da Copa do Brasil 2x1 Grêmio 06/12);
Revista Oeste 18/12 e 442 Perfil 17/12 (Recopa: Boca campeão da Sul-Americana, ida 18/02 na Bombonera, volta 25/02);
Palmeiras tetra da Libertadores (final 28/11 x Estudiantes) e penta da Copa do Brasil (1998, 2012, 2015, 2020, 2026)."""
import sys; sys.path.insert(0, "/home/claude/videos-sylence/toolkit/shorts_v3"); sys.path.insert(0, "/home/claude/qua23")
from extra import *
sys.modules.pop("scripts", None)
from scripts import NEWS
sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); import emoji, fotofx as FX
from fonts import F
import gfx as _G, os, json as _j
_G.PALETTE["blk"] = ((24, 24, 28), (6, 6, 8))
_G.PALETTE["pal"] = ((20, 120, 70), (4, 40, 22))
_G.PALETTE["mam"] = ((150, 120, 10), (20, 16, 4))
YEL = (255, 222, 40); PG = (16, 128, 66); MAMY = (230, 190, 20); PSGB = (20, 40, 110); BOTB = (40, 40, 46)
DAN = "/home/claude/fotos_dl/danilo.jpg"; HAS_DAN = os.path.exists(DAN) and os.path.getsize(DAN) > 5000
CRED_DAN = "Foto: Bryan Berlin / Wikimedia Commons, CC BY-SA 4.0"

import inspect as _ins, textwrap as _tw
_src = _tw.dedent(_ins.getsource(Short.caption)).replace("sp = 22", "sp = 36")
_ns = {}; exec(_src, globals(), _ns); Short.caption = _ns["caption"]


def wt(i, w, d=0.5):
    for c in S.caps:
        if S.segs[i][0] - 0.05 <= c["t0"] <= S.segs[i][1] + 0.1 and norm(c["w"]).startswith(norm(w)): return c["t0"] - S.segs[i][0]
    return d


def big(s, size, col=WHITE, st=12, fn="anton"): return text_el(s, F(fn, size), col, st)


def flash(img, t, t0, col=(255, 255, 255), a=200, d=0.12):
    if t0 <= t < t0 + d: img.alpha_composite(Image.new("RGBA", (W, H), col + (int(a * (1 - (t - t0) / d)),)))


def emo(img, name, x, y, t, t0, sz=150):
    if t < t0: return
    paste(img, emoji.get(name, sz, t - t0), x, y, 1, 0.3 + 0.7 * back(min(1, (t - t0) / 0.25)))


def grayify(im): return Image.merge("RGBA", (*im.convert("L").convert("RGB").split(), im.split()[3]))


@functools.lru_cache(1)
def danilo(h=430):
    im = Image.open(DAN).convert("RGB"); w0, h0 = im.size
    s = min(w0, int(h0 * 0.8)); im = im.crop(((w0 - s) // 2, 0, (w0 + s) // 2, s)).resize((h, h), Image.LANCZOS)
    m = Image.new("L", (h, h), 0); ImageDraw.Draw(m).ellipse((0, 0, h - 1, h - 1), fill=255)
    out = Image.new("RGBA", (h + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(out); d.ellipse((0, 0, h + 15, h + 15), fill=WHITE)
    out.paste(im, (8, 8), m); return out


def clock(sec, sz=200, col=WHITE):
    mm, ss = divmod(max(0, int(sec)), 60)
    p = panel(int(sz * 3.1), int(sz * 1.35), (10, 10, 14, 240), 30, (255, 80, 80, 200)); d = ImageDraw.Draw(p)
    d.text((p.width / 2, p.height / 2), f"{mm:02d}:{ss:02d}", font=F("anton", sz), fill=col, anchor="mm")
    return p


AY, BY, HH = 640, 1170, 480


def halves(img, t, ca, cb, hiA=0.0, hiB=0.0, t0=0.0):
    for k, (c, y, hi) in enumerate(((ca, AY, hiA), (cb, BY, hiB))):
        p = panel(1000, HH, c + (255,), 44, (255, 255, 255, 90 + int(160 * hi)))
        u = ease(min(1, max(0, t - t0 - 0.06 * k) / 0.25)); dx = (1 - u) * (1200 if k else -1200)
        paste(img, p, cx + dx, y, 1, 1.0 + 0.03 * hi)
        b = Image.new("RGBA", (140, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        d.ellipse((5, 5, 135, 135), fill=WHITE, outline=INK, width=6); d.text((70, 73), "AB"[k], font=F("anton", 92), fill=c, anchor="mm")
        paste(img, b, 105 + dx, y - HH / 2 + 55, 1, 1.0 + 0.15 * hi)


def ou(img, t, t0=0.0):
    if t < t0: return
    p = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((6, 6, 184, 184), fill=YEL, outline=INK, width=8); d.text((95, 99), "OU", font=F("anton", 84), fill=INK, anchor="mm")
    paste(img, p, cx, (AY + BY) / 2, 1, back(min(1, (t - t0) / 0.25)), 6 * math.sin(t * 7))


def timer(img, t, t0, dur):
    if t < t0: return False
    u = min(1, (t - t0) / dur); n = max(1, 3 - int((t - t0) / (dur / 3)))
    p = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((8, 8, 212, 212), fill=INK, outline=WHITE, width=6)
    d.arc((18, 18, 202, 202), -90, -90 + 360 * (1 - u), fill=RED if n == 1 else YEL, width=18)
    d.text((110, 115), str(n) if u < 1 else "!", font=F("anton", 116), fill=WHITE, anchor="mm")
    k = (t - t0) % (dur / 3); paste(img, p, cx, (AY + BY) / 2, 1, 1.0 + 0.12 * max(0, 1 - k * 6))
    return True


def dilema(img, t, i, ca, cb, A, B, tB, tend, lvl, lcol):
    hiA = 1.0 if t < tB else 0.0; hiB = 1.0 if tB <= t < tend else 0.0
    halves(img, t, ca, cb, hiA, hiB)
    A(img, t)
    if t > tB - 0.25: B(img, t)
    if not timer(img, t, tend, 2.1): ou(img, t, 0.2)
    pop(img, chip(lvl, 46, WHITE, lcol), cx, 300, t, 0.0, 0.2, -2)



# ---------------- cenas ----------------
_G.PALETTE["fla"] = ((150, 14, 22), (14, 4, 6))
FLR = (205, 20, 32); CORB = (36, 36, 40)


def stripes(img, t, a=70):
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); off = (t * 120) % 240
    for k in range(-6, 16):
        x = k * 240 + off; d.polygon([(x, 0), (x + 120, 0), (x + 120 - 700, H), (x - 700, H)], fill=(0, 0, 0, a))
    img.alpha_composite(o)


def s0(img, t, T):  # 1º frame NOVO: listras rubro-negras + escudo do Flamengo; "Nº 2" esmaga a tela no "dois"
    stripes(img, t)
    t2 = wt(0, "dois", 1.0) - 0.06; ta = wt(0, "aguenta", 1.7) - 0.08
    z = 1.0 + 0.35 * max(0, 1 - t * 4)
    paste(img, logo("FLA", 360), cx + shake(t, t2, 26), 880, 1, z * (0.86 if t > t2 else 1.0))
    pop(img, big("FLAMENGUISTA,", 128, WHITE, 14), cx, 420, t, -1, 0.2, -2)
    if t > t2:
        flash(img, t, t2, (255, 255, 255), 230, 0.14)
        u = min(1, (t - t2) / 0.16); s = 2.6 - 1.6 * ease(u)
        paste(img, big("Nº 2", 280, YEL, 18), cx + 150, 1060, 1, s, -8)
    if t > ta:
        pop(img, stamp("NÃO AGUENTA", 76, RED), cx - 120 + shake(t, ta, 12), 1330, t, ta, 0.18, -7)


def s1(img, t, T):  # palmeirense, a 3 dói; faltam 32 dias
    tp = wt(1, "palmeirense", 0.2) - 0.08; td = wt(1, "doer", 1.4) - 0.08; tf = wt(1, "faltam", 1.8) - 0.1
    if t < tf:
        paste(img, logo("PAL", 300), cx, 830, 1, back(min(1, max(0, t - tp) / 0.25)) if t > tp else 0)
        pop(img, big("E PALMEIRENSE…", 118, WHITE, 12), cx, 420, t, tp, 0.2, -2)
        for k, (s_, c) in enumerate((("1 • LEVE", PG), ("2 • TRETA", (230, 140, 20)), ("3 • DÓI", RED))):
            tk = tp + 0.25 + 0.2 * k
            if t > tk: slide(img, chip(s_, 54, WHITE, c), cx, 1060 + 105 * k, t, tk, -900 if k % 2 == 0 else 900, 0.22)
        if t > td:
            emo(img, "caveira", 840, 640, t, td, 150)
            pop(img, stamp("CRUEL", 80, RED), cx + 300 + shake(t, td, 14), 1290, t, td, 0.18, 8)
    else:
        u = t - tf
        img.alpha_composite(rays(W, H, cx, 820, T, (255, 230, 140), 14, 45))
        n = 32 if u > 0.5 else int(60 - 28 * ease(min(1, u / 0.5)))
        paste(img, big(str(n), 400, YEL, 20), cx, 640, 1, 1.0 + 0.2 * max(0, 1 - u * 5))
        pop(img, big("DIAS", 130, WHITE, 12), cx, 880, t, tf + 0.1, 0.2)
        paste(img, logo("FLA", 200), cx - 260, 1090, 1, back(min(1, max(0, u - 0.15) / 0.25)) if u > 0.15 else 0)
        paste(img, big("x", 100, WHITE, 8), cx, 1090, 1, 1.0 if u > 0.15 else 0)
        paste(img, logo("PAL", 200), cx + 260, 1090, 1, back(min(1, max(0, u - 0.25) / 0.25)) if u > 0.25 else 0)
        pop(img, chip("SUPERCOPA • 24/01 • BRASÍLIA", 50, INK, YEL), cx, 1270, t, tf + 0.35, 0.2, 2)


def s2(img, t, T):  # Flamengo em Brasília ou Boca na Bombonera
    tB = wt(2, "boca", 2.0) - 0.2; tend = S.segs[2][1] - S.segs[2][0] + 0.05
    def A(img, t):
        u = back(min(1, t / 0.3))
        paste(img, logo("FLA", 230), cx - 270, AY + 10, 1, u)
        paste(img, big("BATER O", 90, WHITE), cx + 160, AY - 90, 1, u, -3)
        paste(img, big("FLAMENGO", 120, YEL), cx + 160, AY + 15, 1, u, -3)
        pop(img, chip("SUPERCOPA • BRASÍLIA", 40, WHITE, INK), cx + 160, AY + 140, t, 0.4, 0.2, 2)
    def B(img, t):
        u = back(min(1, (t - tB + 0.25) / 0.3))
        paste(img, logo("BOC", 230), cx - 270, BY + 10, 1, u)
        paste(img, big("BATER O BOCA", 92, WHITE), cx + 160, BY - 80, 1, u, 3)
        paste(img, big("NA BOMBONERA", 92, YEL), cx + 160, BY + 20, 1, u, 3)
        pop(img, chip("RECOPA • 18/02", 40, INK, YEL), cx + 160, BY + 140, t, tB + 0.3, 0.2, -2)
    dilema(img, t, 2, PG, (16, 50, 130), A, B, tB, tend, "1/3 • LEVE", PG)


def s3(img, t, T):  # o ano do Palmeiras x o ano do Flamengo
    tB = wt(3, "flamengo", 3.6) - 0.6; tend = S.segs[3][1] - S.segs[3][0] + 0.05
    tt = wt(3, "tetra", 1.0) - 0.08; tpn = wt(3, "penta", 2.0) - 0.08
    def A(img, t):
        u = back(min(1, t / 0.3))
        paste(img, logo("PAL", 200), cx - 330, AY + 10, 1, u)
        paste(img, big("O ANO DO PALMEIRAS", 64, WHITE), cx + 110, AY - 150, 1, u, -2)
        if t > tt:
            paste(img, trophy(150), cx - 40, AY + 40, 1, back(min(1, (t - tt) / 0.25)))
            pop(img, big("TETRA", 84, YEL), cx - 40, AY + 160, t, tt, 0.2, -3)
            pop(img, chip("LIBERTA", 34, INK, YEL), cx - 40, AY - 60, t, tt + 0.1, 0.2)
        if t > tpn:
            paste(img, trophy(150, (215, 220, 230)), cx + 270, AY + 40, 1, back(min(1, (t - tpn) / 0.25)))
            pop(img, big("PENTA", 84, YEL), cx + 270, AY + 160, t, tpn, 0.2, 3)
            pop(img, chip("COPA DO BR", 34, INK, YEL), cx + 270, AY - 60, t, tpn + 0.1, 0.2)
    def B(img, t):
        u = back(min(1, (t - tB + 0.25) / 0.3))
        paste(img, logo("FLA", 220), cx - 290, BY + 10, 1, u)
        paste(img, big("O ANO DO FLAMENGO", 70, WHITE), cx + 130, BY - 90, 1, u, 3)
        tc = wt(3, "campeao", 4.5) - 0.1
        if t > tc:
            paste(img, trophy(130), cx + 360, BY + 60, 1, back(min(1, (t - tc) / 0.25)))
            pop(img, big("BRASILEIRÃO", 92, YEL), cx + 60, BY + 50, t, tc, 0.2, 3)
    dilema(img, t, 3, PG, FLR, A, B, tB, tend, "2/3 • TRETA", (230, 140, 20))
    if t > tend: pop(img, chip("FLAMENGUISTA, RESPONDE!", 48, WHITE, FLR), cx, 1540, t, tend, 0.2, -3)


def s4(img, t, T):  # a que dói: Flamengo levanta a Supercopa ou Corinthians campeão paulista
    tA = wt(4, "flamengo", 1.2) - 0.15; tB = wt(4, "corinthians", 3.4) - 0.5; tend = S.segs[4][1] - S.segs[4][0] + 0.05
    def A(img, t):
        if t > tA:
            u = back(min(1, (t - tA) / 0.3))
            paste(img, logo("FLA", 230), cx - 280, AY + 20, 1, u)
            paste(img, trophy(150), cx + 360, AY + 30, 1, u, 5 * math.sin(t * 4))
            paste(img, big("LEVANTA A", 84, WHITE), cx + 60, AY - 60, 1, u, -3)
            paste(img, big("SUPERCOPA", 100, YEL), cx + 60, AY + 50, 1, u, -3)
            pop(img, chip("EM CIMA DE VOCÊ", 38, WHITE, INK), cx + 60, AY + 160, t, tA + 0.35, 0.2, 2)
    def B(img, t):
        u = back(min(1, (t - tB + 0.25) / 0.3))
        paste(img, logo("COR", 230), cx - 280, BY + 10, 1, u)
        paste(img, big("CORINTHIANS", 96, WHITE), cx + 150, BY - 60, 1, u, 3)
        paste(img, big("CAMPEÃO PAULISTA", 74, YEL), cx + 150, BY + 50, 1, u, 3)
    dilema(img, t, 4, FLR, CORB, A, B, tB, tend, "3/3 • A QUE DÓI", RED)
    if t > tend: emo(img, "explodindo", 900, 400, t, tend, 130)


def s_end(img, t, T):
    stripes(img, t, 40)
    img.alpha_composite(rays(W, H, cx, 700, T, (180, 255, 200), 14, 40))
    pop(img, big("A OU B?", 210, YEL), cx, 430, t, 0.0, 0.25, -2)
    pop(img, chip("NA ÚLTIMA • FLAMENGUISTA VALE", 50, WHITE, INK), cx, 620, t, 0.15, 0.2, 2)
    p = panel(900, 220, (255, 255, 255, 255), 30, (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.ellipse((30, 55, 140, 165), fill=(200, 200, 205)); tx = "B, Corinthians campeão nunca…"
    n = int(len(tx) * min(1, max(0, t - 0.4) / 1.1)); d.text((165, 110), tx[:n] + ("|" if int(t * 4) % 2 else ""), font=font("blk", 46), fill=INK, anchor="lm")
    pop(img, p, cx, 900, t, 0.3, 0.25)
    paste(img, logo("FLA", 170), cx - 200, 1200, 1, back(min(1, (t - 0.5) / 0.25)) if t > 0.5 else 0)
    paste(img, big("x", 90, WHITE, 6), cx, 1200, 1, 1.0 if t > 0.5 else 0)
    paste(img, logo("PAL", 170), cx + 200, 1200, 1, back(min(1, (t - 0.6) / 0.25)) if t > 0.6 else 0)
    pop(img, chip("24/01 • BRASÍLIA", 48, INK, YEL), cx, 1340, t, 0.7, 0.2)
    if T > S.total - 2.5: paste(img, text_el(emoji.CREDIT, font("sb", 22), (235, 235, 235), 3), W / 2, H - 170, 0.85)


SC = [s0, s1, s2, s3, s4, s_end]
PAL = ["fla", "blk", "night", "dark", "night", "pal"]
S = Short("/home/claude/qua23", NEWS, SC, "VOCÊ PREFERE? • FLA x PAL", PAL, "Clash_Defiant", 6.0)


def mix_diretor(extra=()):
    """21/12/2026: efeitos SÓ pelo diretor_som (sem ganho na mão), trilha baixa por trás da voz."""
    from scipy.io import wavfile; import subprocess, numpy as np
    sys.path.insert(0, "/home/claude/videos-sylence/toolkit/common"); from diretor_som import Diretor
    SR = 44100; _, v = wavfile.read(os.path.join(S.d, "narr.wav")); v = v.astype(np.float32) / 32768
    if v.ndim > 1: v = v.mean(1)
    N = int(S.total * SR); vo = np.zeros(N, np.float32); vo[:min(N, len(v))] = v[:N]
    subprocess.run(f"ffmpeg -loglevel error -y -ss {S.moff} -t {S.total + 1} -i /home/claude/musica/{S.music}.mp3 -ac 1 -ar 44100 /tmp/claude-0/mus23.wav", shell=True, check=True)
    _, m = wavfile.read("/tmp/claude-0/mus23.wav"); m = m.astype(np.float32) / 32768; m = np.pad(m, (0, max(0, N - len(m))))[:N]
    Dr = Diretor(vo, S.total, longo=False)
    for name, t, *_ in extra: Dr.add(name, t, clima=(name.startswith("torcida")))
    fx = Dr.render(); mu = Dr.musica(m, -20)
    fi = int(0.3 * SR); mu[:fi] *= np.linspace(0, 1, fi); fl = int(0.8 * SR); mu[-fl:] *= np.linspace(1, 0, fl)
    mix = vo + mu + fx; mix /= max(1.0, np.abs(mix).max() / 0.98)
    wavfile.write(os.path.join(S.d, "mix.wav"), SR, (mix * 32767).astype(np.int16))
    subprocess.run(f"ffmpeg -loglevel error -y -i {S.d}/mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 {S.d}/mixn.wav", shell=True, check=True)
    print(Dr.relatorio())


S.mix = mix_diretor

if __name__ == "__main__":
    import sfx_encaixe as _SE
    s = S.segs; P = lambda n, t: (n, max(0, t - _SE.pico(n)))
    ev = [P("whoosh_boom", 0.02), P("tambor_impacto", s[0][0] + wt(0, "dois", 1.0) - 0.06), P("carimbo", s[0][0] + wt(0, "aguenta", 1.7) - 0.08)]
    ev += [P("carimbo", s[1][0] + wt(1, "doer", 1.4) - 0.08), P("bass_hit", s[1][0] + wt(1, "faltam", 1.8) - 0.1)]
    for i, wB in ((2, "boca"), (3, "flamengo"), (4, "corinthians")):
        a = s[i][0]; tend = s[i][1] + 0.05
        ev += [P("whoosh_2", a)] + [("tique", tend + k * 0.7) for k in range(3)] + [P("ding", tend + 2.1)]
    ev += [P("riser", s[4][0] + wt(4, "corinthians", 3.4) - 0.5), ("torcida_aww", s[4][1] + 0.3)]
    ev += [P("whoosh_boom", s[5][0] + 0.05), ("digitando", s[5][0] + 0.4)]
    main(S, extra=ev)
