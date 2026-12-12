import sys; sys.argv=['doc.py','c0','x']
exec(open('/home/claude/long13/doc.py').read().split('if __name__')[0])
S = Doc("c0")
sys.modules['__main__'].__dict__.update(globals())
import scenes as SC
def make(out):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    bp = cover(photo("jassim"), 1.1).filter(ImageFilter.GaussianBlur(8)).convert("RGBA"); img.paste(bp, (0, 0))
    g = Image.new("RGBA", (W, H)); gd = ImageDraw.Draw(g)
    for x in range(W):
        u = x / W; c = (int(20 * (1 - u) + 140 * u), int(70 * (1 - u) + 10 * u), int(40 * (1 - u) + 16 * u))
        gd.line((x, 0, x, H), fill=c + (215,))
    img.alpha_composite(g); img.alpha_composite(vig(140))
    pal = logo("PAL", 760); img.alpha_composite(pal, (40, 170))
    d = ImageDraw.Draw(img)
    # rachadura vermelha sobre o escudo
    pts = [(330, 210), (380, 360), (310, 480), (430, 620), (370, 760), (420, 915)]
    d.line(pts, fill=(230, 30, 40), width=26, joint="curve"); d.line(pts, fill=(255, 120, 120), width=8, joint="curve")
    paste(img, text_el("A MALDIÇÃO", F("anton", 250), WHITE, 16), 1310, 330, 1, 1.0, -3)
    paste(img, text_el("DO MUNDIAL", F("anton", 180), GOLD, 14), 1310, 560, 1, 1.0, -3)
    pan = Image.new("RGBA", (920, 220), (0, 0, 0, 0)); ImageDraw.Draw(pan).rounded_rectangle((0, 0, 920, 220), 30, fill=(20, 6, 8, 200), outline=(230, 40, 50), width=6); img.alpha_composite(pan, (1230 - 460 + 0, 720))
    for k, lg in enumerate(["MUN", "TIG", "CHE", "MAM"]):
        x = 900 + k * 220 - 0; paste(img, crest(lg, 150), x, 830, 1)
    paste(img, stamp("1951–2026", 70, AMB), 1650, 120, 1, 1.0, 6)
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)
make("/home/claude/long13/thumb/maldicao.jpg"); print("ok")
