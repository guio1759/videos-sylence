from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np
B='/home/claude/filme/shots/boards/';FT='/home/claude/w/vs/assets/fonts/Anton-Regular.ttf'
def grade(im,rgb,b,c,sat):
    im=ImageEnhance.Color(im).enhance(sat);im=ImageEnhance.Brightness(im).enhance(b);im=ImageEnhance.Contrast(im).enhance(c)
    a=np.asarray(im).astype(float)*np.array(rgb);return Image.fromarray(a.clip(0,255).astype('uint8'))
def crop(im,cx,cy,w,h,s):
    W,H=w/s,h/s;return im.crop((int(cx-W/2),int(cy-H/2),int(cx+W/2),int(cy+H/2))).resize((w,h),Image.LANCZOS)
A=Image.open(B+'TH_0.png');K=Image.open(B+'TH_1.png')
im=Image.new('RGB',(2560,1440))
a=grade(crop(A,1230,720,1460,1440,1.0),(.92,1.0,1.16),1.18,1.10,1.18)
k=grade(crop(K,1530,720,1420,1440,1.0),(1.12,1.0,.80),1.02,1.14,1.15)
im.paste(k,(1140,0));m=Image.new('L',a.size,0);ImageDraw.Draw(m).polygon([(0,0),(1380,0),(1190,1440),(0,1440)],fill=255);im.paste(a,(0,0),m)
g=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(g).line([(1380,-10),(1190,1450)],fill=(255,190,60,255),width=34);im=im.convert('RGBA');im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)));ImageDraw.Draw(im).line([(1380,-10),(1190,1450)],fill=(255,236,180),width=13)
v=np.zeros((1440,2560,4),'uint8');v[...,3]=(np.clip((np.arange(1440)-930)/400,0,1)*215)[:,None];im.alpha_composite(Image.fromarray(v))
f=ImageFont.truetype(FT,300);T=[('NOT ',(255,255,255)),('AGAIN',(255,214,20))];x=1280-sum(f.getlength(t) for t,_ in T)/2
for t,c in T:
    s=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(s).text((x+8,1400),t,font=f,anchor='ls',fill=(0,0,0,235),stroke_width=26,stroke_fill=(0,0,0,235));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).text((x,1392),t,font=f,anchor='ls',fill=c,stroke_width=16,stroke_fill=(8,8,10));x+=f.getlength(t)
o=im.convert('RGB').resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2));o.save(B+'thumb_L.jpg',quality=93,subsampling=0)
s=Image.new('RGB',(1280,910),(24,24,24));s.paste(o,(0,0));s.paste(o.resize((320,180)),(20,725));s.paste(o.resize((160,90)),(380,725));s.save('/tmp/tt.jpg')
