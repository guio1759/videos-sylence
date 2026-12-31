import base64,io,time
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import os;S=os.environ.get('CHOUT','/tmp/claude-0/-home-claude-videos-sylence/7c4eed9b-3914-5a9d-a719-b3ffc3fb4bd8/scratchpad/ch/')
class Stage:
    def __enter__(s):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=s.g=s.b.new_page();g.on("console",lambda m:None if 'GL Driver' in m.text or 'GPU' in m.text else print(m.text[:400]));g.on("pageerror",lambda e:print("ERR",e));g.goto("http://127.0.0.1:8131/index.html?auto=0");g.wait_for_function("window.ready");return s
    def __exit__(s,*a):s.b.close();s.p.stop()
    def setup(s,id,js='',reset=1):s.g.evaluate("a=>setup(...a)",[id,js,reset])
    def shot(s,t,w,h,pos,tg,fov=28,**o):
        im=Image.open(io.BytesIO(base64.b64decode(s.g.evaluate("a=>shot(...a)",[t,w,h,pos,tg,fov,o]).split(',')[1]))).convert('RGB');s.ms=s.g.evaluate("window.ms");return im
def sheet(I,cols,out,labels=None):
    w,h=I[0].size;c=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
    for i,m in enumerate(I):
        if labels:ImageDraw.Draw(m).text((8,6),labels[i],fill=(255,230,120))
        c.paste(m,(i%cols*w,i//cols*h))
    c.save(out,quality=92)
