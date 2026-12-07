from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance, ImageFont
W,H=1280,720; FD="/home/claude/videos-sylence/assets/fonts/"
RED=(214,32,40); BONE=(238,228,208)
bg=Image.open("img/uboat.jpg").convert("L"); r=W/H
bw,bh=bg.size; ch=bw/r
bg=bg.crop((0,int((bh-ch)*0.6),bw,int((bh-ch)*0.6+ch))).resize((W,H))
bg=ImageOps.colorize(ImageEnhance.Contrast(bg).enhance(1.3),(5,10,18),(150,170,190)).convert("RGBA")
img=bg; img.alpha_composite(Image.new("RGBA",(W,H),(0,0,0,90)))
# mugshots à direita
m=Image.open("img/cg.jpg").convert("L"); m=ImageEnhance.Contrast(m).enhance(1.25)
mh=560; mw=int(m.width*mh/m.height); m=m.resize((mw,mh),Image.LANCZOS).convert("RGBA")
fr=Image.new("RGBA",(mw+24,mh+24),(240,235,225,255)); fr.alpha_composite(m,(12,12)); fr=fr.rotate(-4,expand=True,resample=Image.BICUBIC)
sh=Image.new("RGBA",(fr.width+60,fr.height+60),(0,0,0,0)); ImageDraw.Draw(sh).rectangle((30,40,fr.width+30,fr.height+40),fill=(0,0,0,220)); sh=sh.filter(ImageFilter.GaussianBlur(14))
img.alpha_composite(sh,(W-fr.width-60,60)); img.alpha_composite(fr,(W-fr.width-40,70))
d=ImageDraw.Draw(img)
f1=ImageFont.truetype(FD+"Anton-Regular.ttf",190); f2=ImageFont.truetype(FD+"Anton-Regular.ttf",120)
d.text((40,40),"NAZI SPIES",font=f1,fill=BONE,stroke_width=8,stroke_fill=(0,0,0))
t2="IN MAINE"; w2=d.textlength(t2,font=f2); d.rectangle((40,300,40+w2+40,300+150),fill=RED); d.text((60,300),t2,font=f2,fill=BONE)
# selo
f3=ImageFont.truetype(FD+"BebasNeue-Regular.ttf",64)
st=Image.new("RGBA",(520,110),(0,0,0,0)); sd=ImageDraw.Draw(st); sd.rounded_rectangle((4,4,516,106),14,outline=(255,196,70),width=8); sd.text((260,58),"WRECK FOUND 2026",font=f3,fill=(255,196,70),anchor="mm")
st=st.rotate(4,expand=True,resample=Image.BICUBIC); img.alpha_composite(st,(40,520))
img.convert("RGB").save("thumb.jpg",quality=92); print("ok")
