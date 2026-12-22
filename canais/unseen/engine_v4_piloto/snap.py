import sys,base64,time,io
from playwright.sync_api import sync_playwright
from PIL import Image
w=int(sys.argv[1]); shots=[(s[0],float(s[1:])) for s in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); g=b.new_page(); g.on("console",lambda m:print(m.text[:200])); g.on("pageerror",lambda e:print("ERR",e))
    g.goto(f"http://127.0.0.1:8123/index.html?w={w}"); g.evaluate("window.ready"); I=[]
    for s,t in shots:
        a=time.time(); d=g.evaluate(f"draw('{s}',{t},{int(t*12)})"); I.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])))); print(s,t,round(time.time()-a,2))
c=Image.new("RGB",(I[0].width*2,I[0].height*((len(I)+1)//2)))
for i,m in enumerate(I): c.paste(m,(i%2*m.width,i//2*m.height))
c.save("snap.jpg",quality=88)
