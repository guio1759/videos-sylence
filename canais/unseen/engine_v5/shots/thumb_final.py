import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
RV='/home/claude/filme/review/';FT='/home/claude/videos-sylence/assets/fonts/Anton-Regular.ttf'
def fr(t):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',RV+'TheSeamstress_1080p.mp4','-frames:v','1','/tmp/tf.png'],check=True);return Image.open('/tmp/tf.png').convert('RGB')
def crop(im,cx,cy,w,h,s):  # s = zoom
    W,H=w/s,h/s;return im.crop((int(cx-W/2),int(cy-H/2),int(cx+W/2),int(cy+H/2))).resize((w,h),Image.LANCZOS)
def grade(im,rgb,b,c,sat):
    im=ImageEnhance.Color(im).enhance(sat);im=ImageEnhance.Brightness(im).enhance(b);im=ImageEnhance.Contrast(im).enhance(c)
    r=im.split();return Image.merge('RGB',[x.point(lambda v,k=k:min(255,int(v*k))) for x,k in zip(r,rgb)])
a=fr(12);k=fr(311)
def make(name,txt):
    im=Image.new('RGB',(2560,1440))
    A=grade(crop(a,960,536,1560,1440,1.345),(1,1,1.02),1.12,1.12,1.15)
    K=grade(crop(k,790,538,1400,1440,1.345),(.84,.95,1.16),.98,1.2,.85)
    im.paste(K,(1160,0));m=Image.new('L',A.size,0);ImageDraw.Draw(m).polygon([(0,0),(1500,0),(1280,1440),(0,1440)],fill=255);im.paste(A,(0,0),m)
    ImageDraw.Draw(im).line([(1500,-10),(1280,1450)],fill=(255,255,255),width=16)
    v=Image.new('L',(1,1440));v.putdata([0 if y<1000 else int(200*((y-1000)/440)) for y in range(1440)]);im.paste((6,6,12),(0,0),v.resize(im.size));im=im.convert('RGBA')
    f=ImageFont.truetype(FT,290);tot=sum(f.getlength(t) for t,_ in txt);x=1280-tot/2
    for t,c in txt:
        s=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(s).text((x+8,1408),t,font=f,anchor='ls',fill=(0,0,0,235),stroke_width=24,stroke_fill=(0,0,0,235));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
        ImageDraw.Draw(im).text((x,1400),t,font=f,anchor='ls',fill=c,stroke_width=15,stroke_fill=(10,8,8));x+=f.getlength(t)
    o=im.convert('RGB').resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2));o.save(RV+name,quality=93,subsampling=0);return o
o=make('thumb_C.jpg',[('ALONE ',(255,255,255)),('WITH HIM',(255,214,40))])
s=Image.new('RGB',(1280,980),(24,24,24));s.paste(o,(0,0));s.paste(o.resize((320,180)),(20,760));s.paste(o.resize((160,90)),(380,760));s.save(RV+'thumb_C_test.jpg',quality=90)
