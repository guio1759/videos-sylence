#!/usr/bin/env python3
"""python3 thumbs.py [-r]   s97_A / s97_B at 2560x1440 (-r = draw again), type in Anton, 1280x720 -> review/thumb_A.jpg, thumb_B.jpg, thumb_test.jpg"""
from lib import *;import numpy as np;from PIL import ImageDraw,ImageFont,ImageFilter,ImageEnhance
RV=R+'review/';FT='/home/claude/videos-sylence/assets/fonts/Anton-Regular.ttf'
if '-r' in sys.argv or not os.path.exists(S+'log/thumb_B.png'):
    P=Page('s97',2560,1440);P.img('s97_A',[10.5],png=1)[0].save(S+'log/thumb_A.png');P.img('s97_B',[123.5],png=1)[0].save(S+'log/thumb_B.png')
    P.ev("async()=>{globalThis.NOK=1;await API.open('s97_A')}");P.img('s97_B',[123.5],png=1)[0].save(S+'log/thumb_B0.png');P.close()# the same picture without Knight: he is laid over it out of focus
def put(im,x,y,txt,size,fill,anchor='ls',stroke=14,rot=0):
    """heavy type: dark outline, soft drop shadow"""
    f=ImageFont.truetype(FT,size);sh=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(sh);d.text((x+8,y+12),txt,font=f,fill=(0,0,0,230),anchor=anchor,stroke_width=stroke+8,stroke_fill=(0,0,0,230));sh=sh.filter(ImageFilter.GaussianBlur(16));im.alpha_composite(sh)
    l=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(l).text((x,y),txt,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(14,8,6,255));im.alpha_composite(l)
def vig(im,box,a):
    """darken softly inside a box (for the type)"""
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rectangle(box,fill=int(255*a));m=m.filter(ImageFilter.GaussianBlur(190));im.paste(Image.new('RGBA',im.size,(8,10,20,255)),(0,0),m)
def soft(im):
    """the shadow is cast on cloth: soft edge (only right of the rifle); the white bead of the front sight goes"""
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rectangle((1230,0,2560,1440),fill=255);m=m.filter(ImageFilter.GaussianBlur(40));im=Image.composite(im.filter(ImageFilter.GaussianBlur(7)),im,m)
    b=(1008,186,1066,252);w=im.crop((b[0]-90,b[1],b[2]-90,b[3]));k=Image.new('L',w.size,0);ImageDraw.Draw(k).polygon([(4,4),(54,4),(54,18),(30,58),(4,58)],fill=255);im.paste(w,b[:2],k.filter(ImageFilter.GaussianBlur(2)));return im
WH=(255,255,255,255);YE=(255,214,40,255);RD=(255,58,36,255)
def A():
    im=Image.open(S+'log/thumb_A.png').convert('RGB');im=soft(im);im=ImageEnhance.Contrast(im).enhance(1.05).convert('RGBA')
    put(im,2500,1240,'NOT TRUSTED.',372,WH,'rs',16);return im
def B():
    a,b=[Image.open(f'{S}log/thumb_{k}.png').convert('RGB') for k in('B','B0')];from PIL import ImageChops
    m=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>7 else 0);ImageDraw.Draw(m).rectangle((1330,0,2560,1440),fill=0);m=m.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    r=22;bl=lambda x:x.filter(ImageFilter.GaussianBlur(r));K=Image.new('RGB',a.size);K.paste(a,(0,0),m);n=np.asarray(bl(m)).astype(float)/255;k=np.asarray(bl(K)).astype(float)/np.maximum(n,.02)[...,None];bg=np.asarray(b).astype(float);im=Image.fromarray(np.clip(bg*(1-n[...,None])+np.minimum(k*.80,255)*n[...,None],0,255).astype(np.uint8))
    im=ImageEnhance.Color(im).enhance(1.10);im=ImageEnhance.Contrast(im).enhance(1.12).convert('RGBA');vig(im,(0,860,1200,1440),.55)
    put(im,84,1030,'THEN HE',318,WH);put(im,84,1366,'NEEDED HER',318,YE);return im
T=[]
for k,f in(('A',A),('B',B)):
    m=f().convert('RGB').resize((1280,720),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2));T.append(m)
    q=94
    while True:
        m.save(RV+f'thumb_{k}.jpg',quality=q,subsampling=0)
        if os.path.getsize(RV+f'thumb_{k}.jpg')<1.95e6:break
        q-=2
    print(k,os.path.getsize(RV+f'thumb_{k}.jpg')//1000,'kB')
o=Image.new('RGB',(1500,460),(24,24,24));d=ImageDraw.Draw(o);f=ImageFont.truetype(FT,22)
for i,m in enumerate(T):
    x=40+i*740
    for w,px,y in((160,0,60),(246,200,60),(360,0,230)):
        t=m.resize((w,w*9//16),Image.LANCZOS);o.paste(t,(x+px,y));d.text((x+px,y-26),f"{'AB'[i]}  {w} px",font=f,fill='white')
        d.rectangle((x+px+w-w*.125,y+w*9/16-w*.066,x+px+w-w*.012,y+w*9/16-w*.012),fill=(0,0,0))
    g=m.resize((160,90),Image.LANCZOS).convert('L');o.paste(g,(x+400,340));d.text((x+400,314),'160 px, grey',font=f,fill='white')
o.save(RV+'thumb_test.jpg',quality=94)
