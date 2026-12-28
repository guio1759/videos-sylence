# close-ups in the film renderer: python3 cu4.py out.png cols "set:state|hintjson|id@anchor/-@js;;..." ...
import sys;sys.path.insert(0,'/home/claude/filme/shots')
from lib import *
PORT=8151
def shots4(items,out,cols=4,w=960,h=640,t=1.4):
    from playwright.sync_api import sync_playwright
    from PIL import ImageDraw
    serve();I=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=ARGS);g=b.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:400]));g.goto(f'http://127.0.0.1:{PORT}/chars/setdemo.html');g.wait_for_function('window.ready');last=None
        for it in items:
            st,cam,cs=it[:3];tt=it[3] if len(it)>3 else t;a,s=st.split(':')
            if st!=last:g.evaluate('a=>use(...a)',[a,s]);last=st
            g.evaluate('clearC()')
            for i,(cid,js) in enumerate(cs):g.evaluate('a=>add(...a)',[f'c{i}',cid,js])
            u=g.evaluate('([t,h,w,H])=>{for(const k in C)C[k].update(t);const c=typeof h=="string"?(new Function("C","return "+h))(C):h;return shot(t,{...c,w,h:H})}',[tt,cam,w,h]);I.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
        b.close()
    if out:sheet(I,cols,out)
    return I
