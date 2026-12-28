#!/usr/bin/env python3
"""python3 render.py [shot|scene|range|all] [-p processes] [--force] [--vertical] [--plan] [--size 960x540]
   Final 1920x1080 (or 1080x1920) pictures -> out/shots/<shot>.mp4 (H.264 crf 16, 24 fps). Resumable at any moment, out-of-order chunks.
   Every shot has a fingerprint (evaluated motion + camera + light + texts + version of the runtime files): finished shots with the same fingerprint are skipped, changed ones are drawn again.
   A process claims a chunk with a lock file, so several render.py may run together."""
import argparse;from multiprocessing import Process;from lib import *
p=argparse.ArgumentParser();p.add_argument('sel',nargs='?',default='all');p.add_argument('-p',type=int,default=2);p.add_argument('--force',action='store_true');p.add_argument('--vertical',action='store_true');p.add_argument('--plan',action='store_true');p.add_argument('--stamp',action='store_true',help='draw nothing: accept the finished pictures as up to date (only after a change that cannot alter a picture)');p.add_argument('--size',help='e.g. 960x540: review pictures in out/960x540/, the final ones in out/shots/ are not touched');p.add_argument('-c',type=int,default=24,help='pictures per chunk')
a=p.parse_args();V='_v' if a.vertical else '';O=S+(f'out/{a.size}/' if a.size else 'out/shots/');F=S+(f'frames/{a.size}/' if a.size else 'frames/');os.makedirs(O,exist_ok=True);os.makedirs(F,exist_ok=True);W,H=map(int,a.size.split('x')) if a.size else (1080,1920) if a.vertical else (1920,1080)
STATIC=sorted(f for f in glob.glob(R+'sets/out/*')+glob.glob(R+'sets/tex/*') if os.path.isfile(f))+[S+'fell.ttf']
def ver(sc,cast):
    """what the picture depends on besides the shot itself: every module esbuild put into the bundle (core, sets, chars, three, kit_bed.js, helpers imported from other scenes), geometry and textures of the sets, the font, and the characters of the shot.
       The scene file itself is not in the list: what it does is covered by API.fingerprint (evaluated motion, light, camera, text, geometry, materials, drawn canvases)"""
    h=hashlib.md5()
    for f in sorted(x for x in json.load(open(f'{S}dist/{sc}.meta.json'))['inputs'] if x not in('entry.js',sc+'.js')):h.update(open(os.path.join(S,f),'rb').read())
    for f in STATIC+[f'{R}chars/out/{c}.glb' for c in cast]:h.update(open(f,'rb').read())
    return h.hexdigest()[:8]
FILE=dict(kitten='vic',cub='bear')
def plan(sc):
    P=Page(sc);L=[]
    for s in pick(P.shots,a.sel if a.sel!='all' else sc):
        fp=P.ev('i=>API.fingerprint(i)',s['id']);act=P.ev('()=>Object.keys(API.ctx().actors).map(k=>API.ctx().actors[k].id)');s['fp']=fp+ver(sc,sorted({FILE.get(x,x) for x in act}));s['F']=list(range(round(s['t0']*24),round(s['t1']*24),24//s['step']));L.append(s)
    P.close();return L
def done(s):
    j=f"{O}{s['id']}{V}.json";return not a.force and os.path.exists(j) and os.path.exists(j[:-4]+'mp4') and json.load(open(j))['fp']==s['fp']
def alive(l):
    try:return b'render.py' in open(f'/proc/{int(open(l).read())}/cmdline','rb').read()# a number alone is not enough: after a reboot it can belong to another program
    except Exception:return False
def claim(l):
    try:f=os.open(l,os.O_CREAT|os.O_EXCL|os.O_WRONLY);os.write(f,str(os.getpid()).encode());os.close(f);return True
    except FileExistsError:
        if not alive(l):
            try:os.remove(l)
            except OSError:pass
            return claim(l)
        return False
def encode(s,d):
    n=24//s['step'];N=round(s['t1']*24)-round(s['t0']*24);t=f"{O}.{s['id']}{V}.{os.getpid()}.mp4"
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','16','-g','48','-r','24','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',t],stdin=subprocess.PIPE)
    for i in range(N):ff.stdin.write(open(f"{d}{s['F'][i//n]:05d}.jpg",'rb').read())
    ff.stdin.close()
    if ff.wait():raise SystemExit('ffmpeg '+s['id'])
    k=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',t],capture_output=True,text=True).stdout.strip().strip(','))
    assert k==N,(s['id'],k,N);os.replace(t,f"{O}{s['id']}{V}.mp4");json.dump(dict(fp=s['fp'],frames=N,t0=s['t0'],t1=s['t1'],ms=s.get('ms')),open(f"{O}{s['id']}{V}.json",'w'))
    for x in glob.glob(d+'*'):os.remove(x)
    os.rmdir(d);print('DONE',s['id'],flush=True)
def work(sc,L,k):
    P=None
    for s in (L if k%2==0 else L[::-1]):
        if done(s):continue
        d=f"{F}{s['id']}{V}_{s['fp']}/";os.makedirs(d,exist_ok=True);ch=[s['F'][i:i+a.c] for i in range(0,len(s['F']),a.c)];T=[]
        for c in (ch if k%2==0 else ch[::-1]):
            m=[f for f in c if not os.path.exists(f'{d}{f:05d}.jpg')]
            if not m or not claim(f'{d}{c[0]:05d}.lock'):continue
            P=P or Page(sc,W,H,rebuild=False);P.tidy(s['id'])
            for f in m:
                if s.get('dead'):break
                t=time.time();b=P.raw(s['id'],[f/24],q=.95)[0];o=f'{d}{f:05d}.jpg'
                if not os.path.isdir(d):s['dead']=1;break
                open(o+f'.{os.getpid()}','wb').write(b);os.replace(o+f'.{os.getpid()}',o);T.append(time.time()-t)
            try:os.remove(f'{d}{c[0]:05d}.lock')
            except OSError:pass
        if T:s['ms']=round(sorted(T)[len(T)//2]*1000);print(s['id'],len(T),'pictures, median',s['ms'],'ms',flush=True)
        if os.path.isdir(d) and all(os.path.exists(f'{d}{f:05d}.jpg') for f in s['F']) and claim(d+'enc.lock'):encode(s,d)
    if P:P.close()
if __name__=='__main__':
    for sc in ([x for x in scenes() if x<'s90'] if a.sel=='all' else [a.sel[:3]]):
        if not a.size and not a.plan:
            from freeze import changed;c=changed()
            if c:sys.exit('STOPPED before '+sc+': frozen files were changed: '+' '.join(c)+'  (put them back, or python3 freeze.py make)')
        L=plan(sc)
        if a.stamp:
            for s in L:
                j=f"{O}{s['id']}{V}.json"
                if os.path.exists(j):d=json.load(open(j));d['fp']=s['fp'];json.dump(d,open(j,'w'))
            print(sc,'stamped');continue
        todo=[s for s in L if not done(s)];print(sc,len(L),'shots,',len(todo),'to do,',sum(len(s['F']) for s in todo),'pictures:',' '.join(s['id'] for s in todo),flush=True)
        for s in L:
            for d in glob.glob(f"{F}{s['id']}{V}_*"):
                if re.fullmatch(re.escape(f"{F}{s['id']}{V}_")+r'[0-9a-f]+',d) and not d.endswith(s['fp']):subprocess.run(['rm','-rf',d])# stale pictures of an older version of this shot
        if a.plan or not todo:continue
        while any(not done(s) for s in todo):
            Q=[Process(target=work,args=(sc,todo,k)) for k in range(a.p)];[q.start() for q in Q];[q.join() for q in Q]
            if any(q.exitcode for q in Q):print('a worker stopped, continuing',flush=True);a.force=False
            a.force=False
