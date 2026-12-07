import sys; sys.argv=['doc.py','c0','x']
exec(open('/home/claude/doc/doc.py').read().split('if __name__')[0])
S = Doc("c0"); import builtins
sys.modules['__main__'].__dict__.update(globals())
import scenes as SC
def make(out, bgkey):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    if bgkey and SC.has(bgkey):
        bp = cover(photo(bgkey), 1.1).filter(ImageFilter.GaussianBlur(6)).convert("RGBA"); img.paste(bp, (0, 0))
    # metade esquerda vermelha (crise) -> direita verde (glória)
    g = Image.new("RGBA", (W, H)); gd = ImageDraw.Draw(g)
    for x in range(W):
        u = x / W; c = (int(150 * (1 - u) + 10 * u), int(15 * (1 - u) + 90 * u), int(20 * (1 - u) + 45 * u))
        gd.line((x, 0, x, H), fill=c + (205,))
    img.alpha_composite(g); img.alpha_composite(vig(120))
    ab = SC.cutout("abelA", 1050); img.alpha_composite(ab, (W - ab.width + 30, H - ab.height + 60))
    paste(img, stamp("FORA, ABEL", 140, RED), 560, 230, 1, 1.0, -7)
    d = ImageDraw.Draw(img); d.line((200, 240, 920, 215), fill=WHITE, width=22)
    paste(img, text_el("13", F("anton", 430), GOLD, 18), 330, 650, 1, 1.0, -3)
    paste(img, text_el("TAÇAS", F("anton", 250), WHITE, 16), 820, 690, 1, 1.0, -3)
    paste(img, logo("PAL", 170), 1180, 150, 1)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)
make("/home/claude/doc/thumb/abel_13.jpg", SC.alt("allianz", "torcida", "cent"))
print("ok")
