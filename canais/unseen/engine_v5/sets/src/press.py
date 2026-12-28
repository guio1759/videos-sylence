# press pictures: portrait of the film's Harold Noice and three film stills as grey plates -> halftone
import sys,base64,io;import numpy as np;from PIL import Image,ImageFilter,ImageOps
from playwright.sync_api import sync_playwright
T='/home/claude/filme/sets/tex/';E='/home/claude/filme/sets/evidence/'
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page();g.on("pageerror",lambda e:print("ERR",str(e)[:300]));g.goto("http://127.0.0.1:8141/sets/demo.html?w=1000&h=1120");g.wait_for_function("window.ready");g.evaluate("propStage()")
    g.evaluate("add('n','noice',\"c.hat(true);c.place(0,0,.30).setPose('idle');c.setEmotion('determined',.45);c.look([.5,1.62,4])\")")
    u=g.evaluate("(()=>{S.key.intensity=3.4;const h=C.n;S.update(1);h.update(1);const p=h.at('eyes');return shot(1,{pos:[p.x+.28,p.y-.02,p.z+1.9],target:[p.x+.01,p.y-.10,p.z],fov:23,near:.05,w:1000,h:1120,shadow:[p.x,p.y,p.z,.7],grade:{sat:0,contrast:1.15,exposure:.72,vignette:.1}})})()")
    im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('L');im.save('/tmp/claude-0/r2/noice.jpg');b.close()
def tone(im,st,W,H,ang=45,up=2):
    a=np.asarray(ImageOps.autocontrast(im.resize((W,H),Image.LANCZOS),cutoff=1).filter(ImageFilter.UnsharpMask(6,120))).astype(float)/255;a=np.repeat(np.repeat(a,up,0),up,1);Y,X=np.mgrid[:H*up,:W*up];c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang));u=(X*c+Y*s)/(st*up)*np.pi;v=(-X*s+Y*c)/(st*up)*np.pi;t=(np.cos(u)*np.cos(v)+1)/2;t=(np.argsort(np.argsort(t[:st*up*8,:st*up*8].ravel())).reshape(st*up*8,-1)/(st*up*8)**2) if 0 else t
    d=np.clip(((1-a*.93-.03)-(1-t)*1.02)*9+.5,0,1);o=1-d*.88;return Image.fromarray((o*255).astype(np.uint8)).resize((W,H),Image.BOX)
tone(im,7,1000,1120).save(T+'noice_halftone.png')
for i,(f,box) in enumerate([('beach_autumn1921_mountains',(330,200,1290,900)),('beach_fog_dawn_rescue',(60,150,1500,980)),('beach_autumn1921',(560,150,1560,900)),('desk_papers1924_reading',(520,150,1180,1000))]):
    m=Image.open(E+f+'.jpg').convert('L').crop(box);m=ImageOps.autocontrast(m,cutoff=2);m.thumbnail((520,520));m.save(T+f'news_{i+1}.jpg',quality=88);print(m.size)
