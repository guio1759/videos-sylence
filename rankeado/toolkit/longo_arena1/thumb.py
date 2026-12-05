from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
from itens import IT
W,H=1280,720; F=lambda s: ImageFont.truetype("/home/claude/fonts/Anton-Regular.ttf",s)
im=Image.new("RGB",(W,H),(10,4,6))
ks=list(IT)[:72]
for i,k in enumerate(ks):
    r,c=divmod(i,12); p=ImageOps.fit(Image.open(f"fotos/{k}.jpg").convert("RGB"),(107,120))
    im.paste(ImageEnhance.Brightness(p).enhance(0.35),(c*107,r*120))
d=ImageDraw.Draw(im)
big=[("leao",(30,60)),("tubarao_branco",(330,60)),("elefante_af",(30,380)),("crocodilo",(330,380))]
for k,(x,y) in big:
    p=ImageOps.fit(Image.open(f"fotos/{k}.jpg").convert("RGB"),(280,280),centering=(0.5,0.4))
    d.rounded_rectangle((x-6,y-6,x+286,y+286),22,fill=(255,255,255))
    m=Image.new("L",(280,280),0); ImageDraw.Draw(m).rounded_rectangle((0,0,279,279),18,fill=255)
    im.paste(p,(x,y),m)
for k,(x,y) in big[:3]:
    d.line((x+40,y+40,x+240,y+240),fill=(235,30,30),width=26); d.line((x+40,y+240,x+240,y+40),fill=(235,30,30),width=26)
d.rounded_rectangle((680,90,1250,250),20,fill=(220,25,30))
d.text((965,170),"100 ENTRAM",font=F(118),fill="white",anchor="mm",stroke_width=4,stroke_fill="black")
d.text((965,450),"SÓ 1",font=F(250),fill=(255,205,40),anchor="mm",stroke_width=10,stroke_fill="black")
d.text((965,630),"SAI",font=F(150),fill=(255,205,40),anchor="mm",stroke_width=8,stroke_fill="black")
d.ellipse((520,390,606,476),fill=(255,205,40),outline="black",width=5); d.text((563,436),"?",font=F(70),fill="black",anchor="mm")
im.save("thumb.jpg",quality=92); print("ok")
