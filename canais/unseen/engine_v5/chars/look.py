import sys,base64,io,json
from playwright.sync_api import sync_playwright
from PIL import Image
def shots(L,out,cols=4,w=480,h=540):
    """L: list of dict(f,cam,tg,fov,m)"""
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page();g.on("console",lambda m:None if 'GL Driver' in m.text or 'GPU' in m.text else print(m.text[:300]));g.on("pageerror",lambda e:print("ERR",e))
        g.goto("http://127.0.0.1:8131/look.html");I=[]
        for s in L:I.append(Image.open(io.BytesIO(base64.b64decode(g.evaluate("a=>go(...a)",[s['f'],w,h,s['cam'],s['tg'],s.get('fov',24),s.get('m',{}),s.get('wire',0)]).split(',')[1]))).convert('RGB'))
    n=len(I);c=Image.new('RGB',(w*min(cols,n),h*((n+cols-1)//cols)))
    for i,m in enumerate(I):c.paste(m,(i%cols*w,i//cols*h))
    c.save(out,quality=92)
