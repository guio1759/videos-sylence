# python3 hint.py out.jpg W H cols "set:state:hint|char id,anchor,js;..." ...   (dev helper: render camera hints)
import sys,json,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
def run(items,w,h,cols,out,extra={},each=None):
    I=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page();g.on("console",lambda m:None if any(k in m.text for k in('GL Driver','GPU stall','ReadPixels','sigmaRad')) else print('LOG',' '.join(x for x in m.text.split('\n') if 'ERROR' in x or '> ' in x)[:700] or m.text[:400]));g.on("pageerror",lambda e:print("ERR",str(e)[:600]))
        g.goto(f"http://127.0.0.1:8161/chars/setdemo.html?w={w}&h={h}");g.wait_for_function("window.ready");last=None
        for it in items:
            head,_,cs=it.partition('|');st,state,hint=head.split(':',2);t=1.0
            if (st,state)!=last:g.evaluate("a=>use(...a)",[st,state]);last=(st,state)
            else:g.evaluate("a=>use(...a)",[st,state])
            g.evaluate("clearC()")
            for i,c in enumerate([c for c in cs.split(';;') if c.strip()]):
                if c.startswith('js='):g.evaluate("a=>run(a)",c[3:]);continue
                q=c.split('@');cid=q[0];an=q[1] if len(q)>1 else '';js=q[2] if len(q)>2 else ''
                g.evaluate("a=>add(...a)",[f"c{i}",cid,(f"const n=S.anchors.{an};c.place(n[0],n[2],n[3]);if(!('lift' in c))c.group.position.y=0;c._y=n[1];" if an else '')+js+";"])
            try:
                u=g.evaluate("([t,h,w,H])=>{const c=typeof h=='string'&&h[0]=='{'?JSON.parse(h):S.camHints[h];return shot(t,{...c,w,h:H})}",[t,hint,w,h]);m=g.evaluate("[ms,st.renderer.info.render.triangles]")
                g.evaluate("([t,h,w,H])=>{const c=typeof h=='string'&&h[0]=='{'?JSON.parse(h):S.camHints[h];shot(t+.1,{...c,w,h:H})}",[t,hint,w,h]);m2=g.evaluate("ms")
                im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
            except Exception as e:print(it,str(e)[:500]);im=Image.new('RGB',(w,h),(90,0,0));m=[0,0];m2=0
            if each:each(it,im,m2,m[1])
            d=im.copy();ImageDraw.Draw(d).text((8,6),f"{head} {m2:.0f}ms {m[1]//1000}k",fill=(255,60,60));I.append(d)
        b.close()
    c=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
    for i,m in enumerate(I):c.paste(m,(i%cols*w,i//cols*h))
    c.save(out,quality=90)
if __name__=='__main__':a=sys.argv;run(a[5:],int(a[2]),int(a[3]),int(a[4]),a[1])
