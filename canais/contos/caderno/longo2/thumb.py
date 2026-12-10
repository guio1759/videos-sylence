"""Thumb 1280x720 da Página 2: NÃO / DEITE + mãe-impostora sorrindo de olho vermelho + você assustado, fundo claro e saturado."""
import sys; sys.path.insert(0, "/home/claude/longo2")
from film import *
F_ = Fr(1.0); F_.bg("quarto", 1.0, 960, 540, dim=1.25, sat=1.3, tint=(1.05, 1.0, 1.1))
im = F_.img; wash(im, (255, 214, 0), .25)
c = F_.ctx()
p = dict(C.EXP["disf2"]); p["monster"] = .35; p["glint"] = 1.0; p["look_x"] = -.4
C.draw(c, "rose_hn", p, 1430, 470, 2.75, 0.3, None, .08, False, False, True)
k = dict(C.EXP["pavor"]); k["look_x"] = .7; k["look_y"] = -.3
C.draw(c, "kid", k, 960, 700, 1.75, 0.3, None, -.12, False, False, True)
F_.flush((1, 1, 1)); im = F_.img
for (x, y) in ((1430 - 36 * 2.75, 470 - 12 * 2.75), (1430 + 36 * 2.75, 470 - 12 * 2.75)):
    glow(im, x, y, 90, (255, 0, 0), .55)
d = ImageDraw.Draw(im)
paste(im, Tx("NÃO", 300, WHITE, 18), 380, 300, 1, 1, -4)
paste(im, Tx("DEITE", 300, RED, 18), 400, 620, 1, 1, -4)
paste(im, Tx("3:00", 110, WHITE, 10), 1780, 120, 1, 1, 6)
el = Image.new("RGBA", (440, 96), (12, 12, 14, 255)); ImageDraw.Draw(el).text((220, 46), "PÉS PRA PORTA", font=F("anton", 70), fill=YEL, anchor="mm"); paste(im, el, 380, 900, 1, 1, -4)
im.convert("RGB").resize((1280, 720), Image.LANCZOS).save("/home/claude/longo2/Caderno_da_Vo_Pagina2_thumb.jpg", quality=92)
print("ok")
