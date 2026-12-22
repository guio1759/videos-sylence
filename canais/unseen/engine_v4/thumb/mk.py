import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageEnhance,ImageFilter
FD="/home/claude/videos-sylence/assets/fonts/Anton-Regular.ttf"; F=lambda s:ImageFont.truetype(FD,s); W,H=1280,720
im=Image.open("crash2.jpg").convert("L"); s=1.40; im=im.resize((int(960*s),int(644*s)),Image.LANCZOS).crop((60,150,60+W,150+H)); im=ImageEnhance.Contrast(im).enhance(1.15)
bg=ImageOps.colorize(im,(4,10,22),(206,236,255),(38,112,176)).filter(ImageFilter.UnsharpMask(3,70)).convert("RGBA"); d=ImageDraw.Draw(bg)
def tx(xy,t,z,c,a="mm",w=9): d.text(xy,t,font=F(z),fill=c,anchor=a,stroke_width=w,stroke_fill=(0,0,0))
P=[(298*s-60,418*s-150),(581*s-60,480*s-150)]
for (x,y),n in zip(P,"12"): d.ellipse((x-56,y-66,x+56,y+66),outline=(228,30,36),width=11); tx((x,y-104),n,84,(255,255,255))
c=Image.open("th/cut_a.png"); bb=c.getbbox(); c=c.crop(bb); h=int(sys.argv[6]); c=c.resize((int(c.width*h/c.height),h),Image.LANCZOS); c=ImageEnhance.Contrast(ImageEnhance.Color(c).enhance(1.25)).enhance(1.12)
x,y=W-c.width+int(sys.argv[2]),H-h+int(sys.argv[3]); al=c.getchannel("A"); gl=Image.new("RGBA",(W,H)); gl.paste((255,255,255,235),(x,y),al.filter(ImageFilter.MaxFilter(9))); gl2=Image.new("RGBA",(W,H)); gl2.paste((0,0,0,200),(x-14,y+10),al); bg.alpha_composite(gl2.filter(ImageFilter.GaussianBlur(16))); bg.alpha_composite(gl); bg.alpha_composite(c.crop((0,0,min(c.width,W-x),min(c.height,H-y))),(x,y)); d=ImageDraw.Draw(bg)
tx((34,20),sys.argv[4],int(sys.argv[5]),(255,214,0),"la",11)
bg.convert("RGB").save(sys.argv[1],quality=93)
