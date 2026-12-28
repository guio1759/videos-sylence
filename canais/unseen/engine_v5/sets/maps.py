# map_<set>.jpg : top views with anchors
import sys,io,base64
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf',17);B=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf',26)
M=[('nome_porch','sept1923_morning',[-1,1.0,11],'nome_porch',''),('beach_camp','autumn1921',[0,2.2,13.5],'beach_camp','for(const T_ of[S.camp.main,S.camp.second])T_.parts.shell.visible=true'),('tent','june_light',[0,0,3.3],'tent_main',''),('tent','second_tent_june',[0,0,2.7],'tent_second',''),('snowfield','winter_dusk',[-3,0,9],'snowfield',''),('desk','papers1924',[0,.05,.72],'desk','')]
HIDE="const T_=S.T_;if(T_){S.fit=function(){};for(const k of['shell','frame','laundry','rig'])if(T_.parts[k])T_.parts[k].visible=false;T_.flapG.forEach(o=>o.visible=false);S.camp.w.g.visible=true}"
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page();g.on("pageerror",lambda e:print("ERR",str(e)[:400]));g.goto("http://127.0.0.1:8141/sets/demo.html?w=1600&h=1200");g.wait_for_function("window.ready")
    for st,state,(cx,cz,half),nm,js in M:
        g.evaluate("a=>use(...a)",[st,state]);
        if st=='tent':g.evaluate("window._fit=S.fit;0");g.evaluate("a=>run(a)",HIDE)
        if st=='nome_porch':g.evaluate("G.uFogM.x=0;0")
        if js:g.evaluate("a=>run(a)",js)
        H=half*9;u=g.evaluate("([x,z,h,H,f,s])=>shot(1,{pos:[x,H,z+.001],target:[x,0,z],fov:f,near:H*.3,w:1600,h:1200,shadow:[x,0,z,Math.min(h*1.4,24)],grade:{vignette:0,exposure:s=='snowfield'?1.6:1.05,ao:0}})",[cx,cz,half,H,12.68,st])
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');A=g.evaluate("S.anchors")
        if st=='tent':g.evaluate("S.fit=Object.getPrototypeOf(S).fit;delete S.fit;0")
        d=ImageDraw.Draw(im);k=600/half
        X=lambda x:800+(x-cx)*k
        Z=lambda z:600+(z-cz)*k
        step=.2 if half<1 else .5 if half<4 else 2
        i=int((cx-half*1.4)/step)-1
        while i*step<cx+half*1.4:
            x=X(i*step);d.line([(x,1182),(x,1200)],fill=(255,255,255),width=2);d.text((x+3,1178),f'{i*step:g}',font=F,fill=(255,255,255));i+=1
        i=int((cz-half)/step)-1
        while i*step<cz+half:
            z=Z(i*step);d.line([(0,z),(14,z)],fill=(255,255,255),width=2);d.text((18,z-9),f'{i*step:g}',font=F,fill=(255,255,255));i+=1
        import math;used=[];off=[]
        for n,v in A.items():
            x,z=X(v[0]),Z(v[2]);
            if not(0<x<1600 and 0<z<1180):off.append(f'{n} [{v[0]:g},{v[2]:g}]');continue
            a=v[3];d.ellipse([x-6,z-6,x+6,z+6],fill=(255,80,40),outline=(0,0,0));d.line([(x,z),(x+26*math.sin(a),z+26*math.cos(a))],fill=(255,220,60),width=4)
            tx,tz=x+11,z-9;w=d.textlength(n,font=F);r=None
            for t in range(24):
                if all(abs(tz-q[1])>18 or tx>q[0]+q[2] or tx+w<q[0] for q in used):break
                tz+=18 if t%2==0 else 0;tz+=0 if t%2==0 else 1
            used.append((tx,tz,w));d.rectangle([tx-2,tz-1,tx+w+2,tz+17],fill=(15,18,24));d.text((tx,tz),n,font=F,fill=(255,240,200))
        d.rectangle([0,0,1600,40],fill=(15,18,24));d.text((12,6),f'{nm}   top view, metres. +x right, +z down (yaw 0 faces +z). off map: '+(', '.join(off) or 'none'),font=F if len(off)>2 else B if len(off)==0 else F,fill=(255,240,200))
        im.save(f'evidence/map_{nm}.jpg',quality=90);print(nm,flush=True)
