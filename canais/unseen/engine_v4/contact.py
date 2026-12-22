import json,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
J=[s for s in json.load(open('tl.json'))['shots'] if s['n'][0].islower()]; I=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); g=b.new_page(); g.on("pageerror",lambda e:print("ERR",e)); g.goto("http://127.0.0.1:8124/index.html?w=480"); g.evaluate("window.ready")
    for s in J:
        d=s['b']-s['a']
        for u in(.06,.5,.97):
            im=Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"draw('{s['n']}',{u*d},{d},{int(u*d*12)})").split(',')[1]))); ImageDraw.Draw(im).text((5,4),f"{s['n']} {d:.1f}s",fill=(255,0,0)); I.append(im.resize((320,180)))
for k in range(0,len(I),105):
    P=I[k:k+105]; c=Image.new("RGB",(320*9,180*((len(P)+8)//9)))
    for i,m in enumerate(P): c.paste(m,(i%9*320,i//9*180))
    c.save(f"ct{k//105}.jpg",quality=85)
