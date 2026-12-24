from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter,ImageOps
import numpy as np
FD="/home/claude/videos-sylence/assets/fonts/Anton-Regular.ttf"; F=lambda s:ImageFont.truetype(FD,s); W,H=1280,720
bg=Image.open("th_pegs.jpg").convert("RGB").crop((0,0,1280,720)); bg=bg.transform((W,H),Image.EXTENT,(140,40,140+1100,40+619),Image.BICUBIC)
bg=ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.4)).enhance(1.3)
yy,xx=np.mgrid[0:H,0:W]; v=(1-.75*np.clip(((xx/W-.45)**2*2.4+(yy/H-.5)**2*2.4),0,1))[...,None]
bg=Image.fromarray((np.asarray(bg)*v).clip(0,255).astype(np.uint8)).convert("RGBA"); d=ImageDraw.Draw(bg)
def tx(xy,t,z,c,a="mm",w=10): d.text(xy,t,font=F(z),fill=c,anchor=a,stroke_width=w,stroke_fill=(0,0,0))
cx,cy=(430-140)*1280/1100,(390-40)*720/619
d.ellipse((cx-150,cy-260,cx+150,cy+260),outline=(230,30,36),width=13)
for x0 in (590,758):
    x=(x0-140)*1280/1100; y=(232-40)*720/619; tx((x,y-70),"?",110,(255,255,255))
ph=Image.open("img/cell.jpg").convert("RGB"); ph=ph.crop((300,150,900,600)).resize((250,188)); fr=Image.new("RGB",(274,230),(240,236,226)); fr.paste(ph,(12,12)); fr=fr.rotate(-6,expand=True,fillcolor=(0,0,0,0)) if False else fr
fr=fr.convert("RGBA").rotate(-6,expand=True); sh=Image.new("RGBA",fr.size,(0,0,0,0)); sh.paste((0,0,0,170),(0,0),fr.getchannel("A")); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)),(1003,38)); bg.alpha_composite(fr,(990,25)); d=ImageDraw.Draw(bg)
tx((1250,300),"3 MEN GONE.",120,(255,214,0),"ra",11); tx((1250,440),"ONE COAT LEFT.",92,(255,255,255),"ra",10)
bg.convert("RGB").save("flannan_thumb.jpg",quality=92)
