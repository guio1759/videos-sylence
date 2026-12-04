from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
W,H=1280,720; F=lambda s: ImageFont.truetype("/home/claude/fonts/Anton-Regular.ttf",s)
img=Image.new("RGB",(W,H))
for i,k in enumerate(["baleia","sequoia","fungo"]):
    ph=ImageOps.fit(Image.open(f"fotos/{k}.jpg").convert("RGB"),(W//3,H),centering=(0.5,0.4))
    ph=ImageEnhance.Contrast(ph).enhance(1.25); img.paste(ph,(i*W//3,0))
d=ImageDraw.Draw(img)
for i in (1,2): d.rectangle((i*W//3-5,0,i*W//3+5,H),fill=(255,214,90))
for i,l in enumerate("ABC"):
    x=i*W//3+W//6; d.ellipse((x-42,30,x+42,114),fill=(255,214,90),outline="black",width=5); d.text((x,70),l,font=F(60),fill="black",anchor="mm")
grad=Image.new("L",(1,H)); 
for y in range(H): grad.putpixel((0,y),int(max(0,(y-260))/460*235))
img.paste((8,10,28),(0,0),grad.resize((W,H)))
d=ImageDraw.Draw(img)
d.text((W/2,440),"QUAL É O",font=F(120),fill="white",anchor="mm",stroke_width=10,stroke_fill="black")
d.text((W/2,590),"MAIOR?",font=F(210),fill=(255,214,90),anchor="mm",stroke_width=12,stroke_fill="black")
d.rounded_rectangle((W-420,150,W-30,240),20,fill=(235,64,52)); d.text((W-225,195),"SÓ GÊNIO ACERTA",font=F(54),fill="white",anchor="mm")
img.save("thumb.jpg",quality=92)
