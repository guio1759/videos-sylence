import sys; sys.path.insert(0, '/home/claude/em'); import engine as E, roteiro as RT
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
E.PH.update(RT.PHOTOS)
W, H = 1920, 1080
img = Image.new("RGB", (W, H)); E.kb(img, "g1", 0, 1, "color", 1.0, 1.0)
img = ImageEnhance.Brightness(img.filter(ImageFilter.GaussianBlur(6))).enhance(0.35)
d = ImageDraw.Draw(img)
card = E._card_img(820, E.EMER, "BALANCE", "$3.17", 1.0, "NEVER SPENT").rotate(-8, expand=True, resample=Image.BICUBIC)
img.paste(card, (W - card.width - 40, 250), card)
d.text((70, 120), "$222M", font=E.fb(400), fill=E.GOLD, stroke_width=12, stroke_fill=(0, 0, 0))
d.text((80, 540), "FOR", font=E.fb(230), fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
d.text((80, 760), "NOTHING", font=E.fb(230), fill=(255, 255, 255), stroke_width=10, stroke_fill=(0, 0, 0))
d.rectangle((80, 1005, 760, 1020), fill=E.RED)
e = E.emblem(110); img.paste(e, (W - 150, 30), e)
img.resize((1280, 720), Image.LANCZOS).save('/home/claude/em/out/thumb.jpg', quality=92)
