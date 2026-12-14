"""Thumb 1280x720 da Página 3: NÃO / SUBA + mãe-impostora sorrindo de olho vermelho em cima do telhado + você assustado (banguela), fundo claro e saturado."""
import sys; sys.path.insert(0, "/home/claude/longo3")
from film import *
F_ = Fr(1.0); F_.bg("telhado", 1.0, 960, 540, dim=1.35, sat=1.4, tint=(.95, 1.0, 1.15))
im = F_.img; wash(im, (90, 160, 255), .18)
g = Fr(1.0); g.blank((0, 0, 0)); p = dict(C.EXP["disf2"]); p["monster"] = .3; p["glint"] = 1.0; p["look_x"] = -.4; p["look_y"] = .3
C.draw(g.ctx(), "rose_nm", p, 1420, 175, 2.2, 0.3, None, .08, False, False, True); g.flush((1, 1, 1))
al = (np.asarray(g.img)[:, :, :3].max(2) > 6).astype(np.uint8) * 255; al[EAVE + 8:, :] = 0; im.paste(g.img.convert("RGB"), (0, 0), Image.fromarray(al))
for (x, y) in ((1420 - 36 * 2.2, 175 - 12 * 2.2), (1420 + 36 * 2.2, 175 - 12 * 2.2)): glow(im, x, y, 80, (255, 0, 0), .6)
c = F_.ctx(); k = dict(C.EXP["pavor"]); k["look_x"] = .7; k["look_y"] = -.6
C.draw(c, "kidg", k, 1080, 760, 1.6, 0.3, None, -.12, False, False, True); tooth(c, 1700, 640, 2.0, .3); F_.flush((1, 1, 1)); im = F_.img
paste(im, Tx("NÃO", 300, WHITE, 18), 380, 300, 1, 1, -4)
paste(im, Tx("SUBA", 300, RED, 18), 400, 620, 1, 1, -4)
paste(im, Tx("3:00", 110, WHITE, 10), 1780, 990, 1, 1, 6)
el = Image.new("RGBA", (560, 96), (12, 12, 14, 255)); ImageDraw.Draw(el).text((280, 46), "PEDRA NO TELHADO", font=F("anton", 70), fill=YEL, anchor="mm"); paste(im, el, 400, 900, 1, 1, -4)
im.convert("RGB").resize((1280, 720), Image.LANCZOS).save("/home/claude/longo3/Caderno_da_Vo_Pagina3_thumb.jpg", quality=92)
print("ok")
