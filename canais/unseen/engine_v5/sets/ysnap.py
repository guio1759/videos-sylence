"""python3 ysnap.py out.jpg W H cols "state:hint[:js]" ...   js runs before the picture; variables S (set), C (actors), st. Port 8141."""
import sys,json,time,subprocess,socket,functools,http.server,threading,os
import snap
def serve():
    k=socket.socket();ok=k.connect_ex(('127.0.0.1',8141))==0;k.close()
    if not ok:
        class H(http.server.SimpleHTTPRequestHandler):
            def log_message(s,*a):pass
            def end_headers(s):s.send_header('Cache-Control','no-store');super().end_headers()
        threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8141),functools.partial(H,directory='/home/claude/filme')).serve_forever,daemon=True).start()
def job(a,t=1.):
    st,h,*js=a.split(':',2);se='yacht'
    if '/' in st:se,st=st.split('/')
    return dict(set=se,state=st,hint=h,js=js[0] if js else '',t=t)
if __name__=='__main__':
    serve();out,w,h,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);import base64,io
    from playwright.sync_api import sync_playwright
    from PIL import Image,ImageDraw
    I=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page()
        g.on("console",lambda m:None if any(k in m.text for k in('GL Driver','GPU stall','ReadPixels','favicon')) else print('LOG',' '.join(x for x in m.text.split(chr(10)) if 'ERROR' in x or '> ' in x)[:900] or m.text[:400]));g.on("pageerror",lambda e:print("ERR",str(e)[:900]))
        g.goto(f"http://127.0.0.1:8141/sets/ydemo.html?w={w}&h={h}");g.wait_for_function("window.ready")
        for a in sys.argv[5:]:
            q=job(a)
            try:
                t0=time.time();g.evaluate("a=>use(...a)",[q['set'],q['state']]);load=time.time()-t0
                if 'KEEP' not in q['js']:g.evaluate("clearC()")
                g.evaluate("window.T0=1;window.pre=null;window.CAM=null")
                if q['js']:g.evaluate("a=>run(a)",q['js'])
                f="""([h,w,H])=>{const c=h[0]=='{'?JSON.parse(h):S.camHints[h];if(!c)throw new Error('no hint '+h);S.cut&&S.cut(...(c.cut||[]));let o={...c,...(window.CAM||{})};S.update(T0);for(const k in C)C[k].update(T0);window.pre?.(T0);S.update(T0);if(o.boat!=null)o=S.cam(o,o.boat);const a=performance.now();const u=st.snap({...o,w,h:H});window.ms=performance.now()-a;return u}"""
                g.evaluate(f,[q['hint'],w,h]);u=g.evaluate(f,[q['hint'],w,h]);m=g.evaluate("[ms,st.renderer.info.render.triangles,st.renderer.info.render.calls]")
                im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');print(a[:60],f'{m[0]:.0f} ms {m[1]//1000}k tris {m[2]} calls',flush=True)
            except Exception as e:print('FAIL',a[:80],str(e)[:700],flush=True);im=Image.new('RGB',(w,h),(90,0,0))
            if cols>1 or len(sys.argv)>6:ImageDraw.Draw(im).text((8,6),a[:70],fill=(255,60,60))
            I.append(im)
        b.close()
    c=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
    for i,m in enumerate(I):c.paste(m,(i%cols*w,i//cols*h))
    c.save(out,quality=92)
