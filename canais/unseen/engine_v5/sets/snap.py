# python3 snap.py out.jpg spec.json|- : spec = [{set,state,js,chars:[[key,id,js]],t,cam:{pos,target,fov,...},label}]
import sys,json,base64,io,time
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
def run(L,w=960,h=540,cols=2,out=None,label=True,base='http://127.0.0.1:8141/sets/demo.html',q=.93):
    I=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page()
        g.on("console",lambda m:None if any(k in m.text for k in('GL Driver','GPU stall','ReadPixels')) else print('LOG',' '.join(x for x in m.text.split(chr(10)) if 'ERROR' in x or '> ' in x)[:700] or m.text[:300]));g.on("pageerror",lambda e:print("ERR",str(e)[:600]))
        g.goto(f"{base}?w={w}&h={h}");g.wait_for_function("window.ready");last=None
        for s in L:
            k=(s['set'],s['state'])
            if k!=last:g.evaluate("a=>use(...a)",list(k));last=k
            if not s.get('keep'):g.evaluate("clearC()")
            if s.get('js'):g.evaluate("a=>run(a)",s['js'])
            for c in s.get('chars',[]):g.evaluate("a=>add(...a)",c)
            o=dict(s['cam']);o.update(w=w,h=h,q=q);u=g.evaluate("a=>shot(...a)",[s.get('t',1.),o])
            if s.get('time'):
                ms=[]
                for i in range(3):g.evaluate("a=>shot(...a)",[s.get('t',1.)+i+1,o]);ms.append(g.evaluate("ms"))
                s['ms']=sum(ms)/3
            im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');m=g.evaluate("[ms,st.renderer.info.render.triangles,st.renderer.info.render.calls]")
            if label:ImageDraw.Draw(im).text((8,6),f"{s.get('label',s['state'])} {m[0]:.0f}ms {m[1]//1000}k {m[2]}",fill=(255,60,60))
            if s.get('out'):im.save(s['out'],quality=94)
            I.append(im)
        b.close()
    if out:
        cols=min(cols,len(I));c=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
        for i,m in enumerate(I):c.paste(m,(i%cols*w,i//cols*h))
        c.save(out,quality=90)
    return L
if __name__=='__main__':
    a=sys.argv;L=json.load(open(a[2]));run(L,int(a[3]) if len(a)>3 else 960,int(a[4]) if len(a)>4 else 540,int(a[5]) if len(a)>5 else 2,a[1])
