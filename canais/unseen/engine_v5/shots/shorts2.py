"""second half of shorts.py: pictures, type, end card, export"""
from shorts import *;import shorts as X;from PIL import ImageDraw,ImageFont,ImageFilter
FELL=S+'fell.ttf';FF='/usr/bin/ffmpeg';THB={f's{i}':'L' for i in range(1,9)}
def pics():
    """segment -> list of (file, film time) for each of its 24 fps frames; a step-12 shot repeats every picture"""
    M=J(S+'v916_steps.json')
    if not M:
        M={}
        for sc in sorted({z[2][:3] for z in segs()}):
            P=X.VP(sc,64,114);M.update({s['id']:(s['t0'],s['step']) for s in P.shots});P.close()
        json.dump(M,open(S+'v916_steps.json','w'))
    o={};V=J(S+'v916.json')
    for k,i,sh,t,n in segs():
        t0,st=M[sh];h=hashlib.md5(json.dumps([V[f'{k}.{i}'],round(t,4)]).encode()).hexdigest()[:8];L=[]
        for f in range(n):
            q=round((t+f/24-t0)*24)
            if st==12:q-=q%2
            L.append((f'{FR}{k}.{i}_{h}_{q:04d}.jpg',t0+q/24))
        o[k,i,sh]=L
    return o
def work(G):
    rv=bool(os.environ.get('REV'))
    for sc,L in (G[::-1] if rv else G):
        P=None
        for (k,i,sh),fs in (L[::-1] if rv else L):
            todo=[x for x in dict(fs).items() if not os.path.exists(x[0])]
            if not todo:continue
            P=P or X.VP(sc,W,H);P.tidy(sh,6,200);P.seg(f'{k}.{i}');a=time.time()
            for f,t in todo:b=P.raw(sh,[t],q=.95)[0];open(f+'.t','wb').write(b);os.replace(f+'.t',f)
            print(f'{k}.{i}',sh,len(todo),f'{(time.time()-a)/len(todo):.1f} s',flush=True)
        if P:P.close()
def F(z,f=FELL):return ImageFont.truetype(f,z)
def lay(txt,z,maxw,lines=2):
    """balanced lines, size reduced until they fit"""
    w=txt.split()
    while True:
        f=F(z);fit=lambda s:f.getlength(s)<=maxw
        if fit(txt):return[txt],z
        for n in range(2,lines+1):
            best=None
            import itertools
            for c in itertools.combinations(range(1,len(w)),n-1):
                p=[' '.join(w[a:b]) for a,b in zip((0,)+c,c+(len(w),))]
                if all(map(fit,p)):
                    m=max(f.getlength(s) for s in p)
                    if best is None or m<best[0]:best=(m,p)
            if best:return best[1],z
        z=int(z*.94)
CACHE={}
def type_(lines,z,yc,fill=(255,252,244),st=5,x=540,lh=1.04,glow=230,y0=None):
    """text block as RGBA layer: dark outline, soft shadow"""
    key=(tuple(lines),z,yc,fill,st,y0)
    if key in CACHE:return CACHE[key]
    im=Image.new('RGBA',(W,H),(0,0,0,0));f=F(z);d=ImageDraw.Draw(im);H_=z*lh;top=y0 if y0 is not None else yc-H_*len(lines)/2
    for i,s in enumerate(lines):d.text((x,top+H_*(i+.5)),s,font=f,fill=(0,0,0,glow),anchor='mm',stroke_width=st+9,stroke_fill=(0,0,0,glow))
    im=im.filter(ImageFilter.GaussianBlur(11));d=ImageDraw.Draw(im)
    for i,s in enumerate(lines):
        c=fill[i] if isinstance(fill[0],tuple) else fill;d.text((x,top+H_*(i+.5)),s,font=f,fill=c+(255,),anchor='mm',stroke_width=st,stroke_fill=(18,12,10,255))
    CACHE[key]=im;return im
def fade(im,a):
    if a>=1:return im
    r=im.copy();r.putalpha(im.getchannel('A').point(lambda v:int(v*max(0,a))));return r
def card(k,d,last):
    bg=last.resize((W//8,H//8)).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.32)).convert('RGBA')
    t=Image.open(f'{R}review/thumb_{THB[k]}.jpg').resize((900,506),Image.LANCZOS);sh=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(sh).rectangle((44,350,956,868),fill=(0,0,0,220));bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)));ImageDraw.Draw(bg).rectangle((45,341,955,859),fill=(245,238,222,255));bg.paste(t,(50,347))
    q=[d['question']];
    if ' OR ' in d['question']:a,b=d['question'].split(' OR ',1);q=[a,'OR '+b]
    else:
        w=q[0].split();j=min(range(1,len(w)),key=lambda j:max(F(100).getlength(' '.join(w[:j])),F(100).getlength(' '.join(w[j:]))));q=[' '.join(w[:j]),' '.join(w[j:])]
    z=160
    while max(F(z).getlength(s) for s in q)>860:z-=3
    bg.alpha_composite(type_(q,z,int(905+z*1.04),x=500,st=6,fill=((255,252,244),(255,214,70))))
    bg.alpha_composite(type_(['Full film on the channel'],66,1290,x=500,st=4));
    c=d['end_card']['credit'];L,cz=lay(c,34,800,3);bg.alpha_composite(type_(L,cz,1425,x=500,st=2,glow=150,fill=(222,216,204)));return bg.convert('RGB')
def night(im):
    """starlight pictures: midtones +15 %, skin a little more; black and white stay"""
    from PIL import ImageChops
    r,g,b=im.split();m=ImageChops.subtract(r,b).point(lambda v:min(255,max(0,v-6)*9)).filter(ImageFilter.GaussianBlur(7))
    c=lambda e:im.point([int(255*(v/255)**e+.5) for v in range(256)]*3)
    return Image.composite(c(.70),c(.84),m)
def curly(x):return re.sub(r'"(\w)','\u201c\\1',x).replace('"','\u201d').replace("'",'\u2019')
NIGHT=lambda sh:'s04_01'<=sh<='s04_19' or sh=='s10_12c'
CAPY=J(S+'v916_capy.json',{})
def make(k,crf=17):
    d=shorts()[k];PI_=pics();fr=[]
    for (kk,i,sh),L in PI_.items():
        if kk==k:fr+=[(p,i,sh) for p,_ in L]
    N=round(d['total']*24);os.makedirs(OUT,exist_ok=True);o=f'{OUT}lightoller_{k}.mp4'
    ff=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i',f'{A}{k}_mix.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-tune','animation','-crf',str(crf),'-maxrate',f'{int(41e6*8/(N/24)-256e3)}','-bufsize','12M','-profile:v','high','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-t',f'{N/24:.5f}','-movflags','+faststart',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    hz=min(150,*[next(z for z in range(150,40,-2) if F(z).getlength(s)<=900) for s in d['hook']]);HK=type_(d['hook'],hz,None,st=7,y0=236,fill=((255,252,244),(255,214,70)),x=500);he=d['segments'][0]['t1'];he=min(2.6,he if he>=1.5 else d['segments'][1]['t1']);he=max(he,2.2)-.2;TOP=Image.new('L',(1,H));TOP.putdata([int(150*max(0,1-abs(y-370)/330)) for y in range(H)]);TOP=TOP.resize((W,H));DK=Image.new('RGBA',(W,H),(8,8,12,255));DK.putalpha(TOP);last=None;pp=None;EC=None
    for n in range(N):
        t=n/24
        if n<len(fr):
            p,i,sh=fr[n]
            if p!=pp:base=Image.open(p).convert('RGB');pp=p;base=night(base) if NIGHT(sh) else base
            im=base.convert('RGBA');a=1-max(0,(t-he)/.2)
            if a>0:im.alpha_composite(fade(DK,a));im.alpha_composite(fade(HK,a))
            for c in d['captions']:
                if c['t0']-.02<=t<c['t1']-.02:
                    L,z=lay(curly(c['text']),92,820);y=CAPY.get(f'{k}.{i}',CAPY.get(sh,1385));im.alpha_composite(type_(L,z,y))
            last=base;im=im.convert('RGB')
        else:
            if EC is None:EC=card(k,d,last)
            u=(n-len(fr)+1)/6;im=EC if u>=1 else Image.blend(last,EC,u)
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait():sys.exit('ffmpeg')
    if os.path.getsize(o+'.tmp.mp4')>44e6 and crf<22:return make(k,crf+1.5)
    os.replace(o+'.tmp.mp4',o);print(o,N,'frames',f'{N/24:.2f} s',os.path.getsize(o)//10**6,'MB',flush=True)
def run(c,a):
    os.makedirs(FR,exist_ok=True)
    if c=='render':
        o=pics();G={}
        for z,L in o.items():
            if not a or z[0] in a or z[2] in a:G.setdefault(z[2][:3],[]).append((z,L))
        n=lambda L:sum(len([1 for f in dict(x[1]) if not os.path.exists(f)]) for x in L);NP=int(os.environ.get('P916','2'));B=[[] for _ in range(NP)];C=[0]*NP
        for sc,L in sorted(G.items(),key=lambda x:-n(x[1])):j=C.index(min(C));B[j].append((sc,L));C[j]+=n(L)
        print('pictures',C,flush=True);Q=[Process(target=work,args=(b,)) for b in B if b];[q.start() for q in Q];[q.join() for q in Q];print('RENDERED',[q.exitcode for q in Q],flush=True)
    if c=='make':
        for k in a or shorts():make(k)
    if c=='sheet':
        for k in a or shorts():
            p=subprocess.run([FF,'-v','error','-i',f'{OUT}lightoller_{k}.mp4','-vf',"select='not(mod(n\\,12))',scale=216:384",'-fps_mode','vfr','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;m=216*384*3;I=[Image.frombytes('RGB',(216,384),p[i:i+m]) for i in range(0,len(p),m)];sheet(I,13,f'{R}review/short_{k}.jpg',[f'{i/2:.1f}' for i in range(len(I))],q=88);print(k,len(I))
