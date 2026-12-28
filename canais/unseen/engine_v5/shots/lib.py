"""Shared by preview/clip/check/render: local server, per-scene bundle, headless page."""
import os,sys,subprocess,json,base64,io,time,socket,glob,hashlib,re
from PIL import Image
R='/home/claude/filme/';S=R+'shots/';PORT=8151;ESB='/home/claude/v5/node_modules/.bin/esbuild'
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
def serve():
    k=socket.socket();ok=k.connect_ex(('127.0.0.1',PORT))==0;k.close()
    if ok:return
    subprocess.Popen([sys.executable,'-c',f"import http.server,socketserver,os;os.chdir('{R}')\nclass H(http.server.SimpleHTTPRequestHandler):\n  def log_message(s,*a):pass\n  def end_headers(s):s.send_header('Cache-Control','no-store');super().end_headers()\nclass Q(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;allow_reuse_address=True\nQ(('127.0.0.1',{PORT}),H).serve_forever()"],start_new_session=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
def scenes():return sorted(re.findall(r's\d\d(?=\.js$)',f)[0] for f in glob.glob(S+'s[0-9][0-9].js'))
def build(sc):
    """bundle one scene (a broken scene file never blocks the others). Atomic: safe with several people working."""
    src=f"import * as M from './{sc}.js';import {{boot}} from './core.js';fetch('../audio/timeline.json').then(r=>r.json()).then(t=>boot([M],t)).catch(e=>console.error('BOOT '+e.stack));"
    tmp=f'{S}dist/.{sc}.{os.getpid()}.js';p=subprocess.run([ESB,'--bundle','--format=iife','--outfile='+tmp,'--log-level=warning',f'--metafile={S}dist/.{sc}.{os.getpid()}.json','--sourcefile=entry.js','--loader=js'],input=src,text=True,capture_output=True,cwd=S)
    if p.returncode:sys.exit('BUILD '+sc+'\n'+p.stderr[:3000])
    os.replace(f'{S}dist/.{sc}.{os.getpid()}.json',f'{S}dist/{sc}.meta.json');os.replace(tmp,f'{S}dist/{sc}.js');open(f'{S}_{sc}.html','w').write(f'<body style="margin:0;background:#111"><script src="dist/{sc}.js"></script>')
class Page:
    def __init__(s,sc,w=640,h=360,rebuild=True):
        from playwright.sync_api import sync_playwright
        serve()
        if rebuild:build(sc)
        os.path.exists(f'{S}_{sc}.html') or build(sc)
        s.p=sync_playwright().start();s.sc=sc;s.w,s.h=w,h;s.warn=[];s.reopened=0;s._open();s.shots=s.g.evaluate('API.list()')
    def _open(s):
        s.b=s.p.chromium.launch(args=ARGS);s.g=s.b.new_page();s.n=0;s.seen=set();sc=s.sc
        def log(m):
            if 'favicon' in str(m.location):return
            x=m.text
            if any(k in x for k in('GL Driver','GPU stall','ReadPixels','sigmaRad','CONTEXT_LOST','willReadFrequently')):return
            print('LOG',(' '.join(l for l in x.split('\n') if 'ERROR' in l or '> ' in l) or x)[:900],flush=True)
        s.g.on('console',log);s.g.on('pageerror',lambda e:print('ERR',str(e)[:900],flush=True))
        s.g.goto(f'http://127.0.0.1:{PORT}/shots/_{sc}.html');s.g.wait_for_function('window.ready',timeout=90000)
    def reopen(s):
        """a new browser: GPU memory is given back, a lost WebGL context is replaced. Pictures do not change (order.py)"""
        try:s.b.close()
        except Exception:pass
        s._open()
    def tidy(s,id,shots=8,frames=260):
        """call before a chunk: restarts the browser every `shots` shots or `frames` pictures"""
        if s.n>=frames or (id not in s.seen and len(s.seen)>=shots):s.reopen()
        s.seen.add(id)
    def raw(s,id,ts,**o):return [s.one(id,t,o) for t in ts]
    def one(s,id,t,o):
        """one picture, checked: lost context, exception, black or uniform picture -> new browser, drawn again. A picture that comes back black from a fresh browser is really like that: kept, and listed in s.warn (unless the shot is black on purpose: fade, or black:true)"""
        for k in range(4):
            try:
                u=s.g.evaluate("async([i,t,o])=>{const u=(await API.frames(i,[t],o))[0];return[u,API.lost(),!!window.blankOK]}",[id,t,dict(w=s.w,h=s.h,**o)]);s.n+=1
            except Exception as e:
                if k==3 or 'no shot' in str(e):raise
                print('REOPEN',id,f'{t:.2f}',str(e)[:160].replace(chr(10),' '),flush=True);s.reopened+=1;s.reopen();continue
            b=base64.b64decode(u[0].split(',',1)[1]);bl=not u[2] and blank(b)
            if not u[1] and not bl:return b
            if bl and not u[1] and k>=1:s.warn.append((id,round(t,3)));print('BLANK',id,f'{t:.2f}','also in a fresh browser',flush=True);return b
            print('REOPEN',id,f'{t:.2f}','context lost' if u[1] else 'black picture',flush=True);s.reopened+=1;s.reopen()
        raise RuntimeError(f'{id} {t}: context lost four times')
    def img(s,id,ts,**o):return [Image.open(io.BytesIO(b)).convert('RGB') for b in s.raw(id,ts,**o)]
    def ev(s,js,a=None):return s.g.evaluate(js,a)
    def close(s):s.b.close();s.p.stop()
def blank(b):
    m=Image.open(io.BytesIO(b));m.draft('L',(240,136));m=m.convert('L').resize((80,45),Image.BOX);from PIL import ImageStat;q=ImageStat.Stat(m);return q.mean[0]<3 or q.stddev[0]<1.5
def pick(shots,a):
    """'s01' all, 's01_03' one, 's01_03-07' range, prefix match otherwise"""
    m=re.match(r'(s\d\d)_(\w+)-(\w+)$',a)
    if m:
        i=[x['id'] for x in shots];return shots[i.index(m[1]+'_'+m[2]):i.index(m[1]+'_'+m[3])+1]
    return [x for x in shots if x['id'].startswith(a)]
def sheet(I,cols,out,labels=None,q=88):
    from PIL import ImageDraw
    w,h=I[0].size;c=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
    for i,m in enumerate(I):
        if labels:ImageDraw.Draw(m).text((6,4),labels[i],fill=(255,70,70))
        c.paste(m,(i%cols*w,i//cols*h))
    c.save(out,quality=q)
