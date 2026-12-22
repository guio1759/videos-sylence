import sys,base64,os
from playwright.sync_api import sync_playwright
k,n=int(sys.argv[1]),int(sys.argv[2]); J=[('A',i) for i in range(0,205)]+[('B',i) for i in range(0,170)]+[('C',i) for i in range(0,266)]+[('D',i) for i in range(0,62)]
os.makedirs('fr',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); g=b.new_page(); g.goto("http://127.0.0.1:8123/index.html?w=1920"); g.evaluate("window.ready")
    for s,i in J[k::n]:
        f=f'fr/{s}{i:04d}.jpg'
        if not os.path.exists(f): open(f,'wb').write(base64.b64decode(g.evaluate(f"draw('{s}',{i/12},{i},.95)").split(',')[1]))
