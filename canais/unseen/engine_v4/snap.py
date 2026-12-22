import sys,base64,io,time
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
a=sys.argv[1:]; L=[]
for q in a:
    n,*f=q.split(':'); L+=[(n,float(x)) for x in (f or ['.3','.95'])]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); g=b.new_page(); g.on("console",lambda m:None if 'GL Driver' in m.text else print(m.text[:300])); g.on("pageerror",lambda e:print("ERR",e))
    g.goto("http://127.0.0.1:8124/index.html?w=640"); g.evaluate("window.ready"); I=[]
    for n,u in L:
        d=6; a0=time.time()
        try: im=Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"draw('{n}',{u*d},{d},{int(u*d*12)})").split(',')[1])))
        except Exception as e: print(n,str(e)[:300]); im=Image.new("RGB",(640,360),(90,0,0))
        ImageDraw.Draw(im).text((8,6),f"{n} {u} {time.time()-a0:.1f}s",fill=(255,0,0)); I.append(im)
N=4; c=Image.new("RGB",(640*N,360*((len(I)+N-1)//N)))
for i,m in enumerate(I): c.paste(m,(i%N*640,i//N*360))
c.save("snap.jpg",quality=85)
