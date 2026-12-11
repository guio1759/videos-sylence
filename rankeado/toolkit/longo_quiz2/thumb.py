from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
W,H=1280,720; F=lambda s: ImageFont.truetype("/home/claude/fonts/Anton-Regular.ttf",s)
img=Image.new("RGB",(W,H))
for i,k in enumerate(["it_c","jo_m","ma_m"]):
    ph=ImageOps.fit(Image.open(f"fotos/{k}.jpg").convert("RGB"),(W//3,H),centering=(0.5,0.4))
    ph=ImageEnhance.Contrast(ph).enhance(1.2); ph=ImageEnhance.Color(ph).enhance(1.25); img.paste(ph,(i*W//3,0))
d=ImageDraw.Draw(img)
for i in (1,2): d.rectangle((i*W//3-5,0,i*W//3+5,H),fill=(255,214,90))
for i,l in enumerate(["DICA 1","DICA 2","DICA 3"]):
    x=i*W//3+W//6; d.rounded_rectangle((x-95,24,x+95,96),20,fill=(255,214,90),outline="black",width=4); d.text((x,60),l,font=F(52),fill="black",anchor="mm")
grad=Image.new("L",(1,H))
for y in range(H): grad.putpixel((0,y),int(max(0,(y-250))/470*240))
img.paste((8,10,28),(0,0),grad.resize((W,H)))
d=ImageDraw.Draw(img)
d.text((W/2,470),"QUE PAÍS",font=F(190),fill="white",anchor="mm",stroke_width=12,stroke_fill="black")
d.text((W/2,630),"É ESSE?",font=F(150),fill=(255,214,90),anchor="mm",stroke_width=12,stroke_fill="black")
d.rounded_rectangle((W-400,300,W-30,380),20,fill=(235,64,52)); d.text((W-215,340),"SÓ GÊNIO ACERTA",font=F(52),fill="white",anchor="mm")
img.save("thumb.jpg",quality=92)
