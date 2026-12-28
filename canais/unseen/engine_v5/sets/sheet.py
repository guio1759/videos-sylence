# props_sheet.jpg: every prop on a neutral sweep
import sys,json,math
sys.path.insert(0,'/home/claude/filme/sets')
import snap
names=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else None
L=[]
JS="""if(!window.PP){window.PP=await(await import_props());}"""
from playwright.sync_api import sync_playwright
import base64,io
from PIL import Image,ImageDraw
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page();g.on("console",lambda m:None if any(k in m.text for k in('GL Driver','GPU stall','ReadPixels')) else print('LOG',' '.join(x for x in m.text.split('\n') if 'ERROR' in x or '> ' in x)[:600] or m.text[:300]));g.on("pageerror",lambda e:print("ERR",str(e)[:900]))
    g.goto("http://127.0.0.1:8141/sets/demo.html?w=480&h=400");g.wait_for_function("window.ready");N=g.evaluate("propStage()")
    if names:N=[n for n in N if any(n.startswith(x) for x in names)]
    I=[]
    for n in N:
        u=g.evaluate("n=>propShot(n)",n);im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');ImageDraw.Draw(im).text((8,6),n,fill=(255,240,120));I.append(im)
c=int(sys.argv[3]) if len(sys.argv)>3 else 8;w,h=I[0].size;S=Image.new('RGB',(w*c,h*((len(I)+c-1)//c)))
for i,m in enumerate(I):S.paste(m,(i%c*w,i//c*h))
S.save(sys.argv[1],quality=88);print(len(I),S.size)
