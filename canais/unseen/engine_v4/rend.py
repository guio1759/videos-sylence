import sys,base64,os,json
from playwright.sync_api import sync_playwright
k,n,tl,out,w,h=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5],sys.argv[6]
J=[]
for i,s in enumerate(json.load(open(tl))['shots']):
    if s['n'][0].islower():
        d=s['b']-s['a']; J+=[(i,s['n'],j,d) for j in range(round(d*12))]
os.makedirs(out,exist_ok=True); c0=len(J)*k//n; c1=len(J)*(k+1)//n
with sync_playwright() as p:
    def new():
        b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); g=b.new_page(); g.goto(f"http://127.0.0.1:8124/index.html?w={w}&h={h}"); g.evaluate("window.ready"); return b,g
    b,g=new(); c=0
    for i,nm,j,d in J[c0:c1]:
        f=f'{out}/{i:03d}_{j:04d}.jpg'
        if os.path.exists(f): continue
        c+=1
        if c%900==0: b.close(); b,g=new()
        for a in range(3):
            try: x=base64.b64decode(g.evaluate(f"draw('{nm}',{j/12},{d},{j},.94)").split(',')[1]); break
            except Exception as e: print(nm,j,str(e)[:150],flush=True); b,g=new()
        open(f+'.t','wb').write(x); os.rename(f+'.t',f)
