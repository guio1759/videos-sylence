import base64,sys
from playwright.sync_api import sync_playwright
n,u,w,h,out=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); g=b.new_page(); g.goto(f"http://127.0.0.1:8125/index.html?w={w}&h={h}"); g.evaluate("window.ready")
    open(out,'wb').write(base64.b64decode(g.evaluate(f"draw('{n}',{u*6},6,{int(u*72)},.95)").split(',')[1]))
