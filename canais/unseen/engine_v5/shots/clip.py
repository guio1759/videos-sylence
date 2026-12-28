#!/usr/bin/env python3
"""python3 clip.py <shot|scene|range> [-w 640] [-o out.mp4]  low-res moving clip with the matching piece of audio/mix.wav.
   Frames are cached by shot fingerprint, so repeating the command only draws what changed."""
import argparse;from lib import *
p=argparse.ArgumentParser();p.add_argument('sel');p.add_argument('-w',type=int,default=640);p.add_argument('-o');a=p.parse_args()
P=Page(a.sel[:3],a.w,a.w*9//16);L=pick(P.shots,a.sel);C=S+'dist/clipcache/';os.makedirs(C,exist_ok=True);lst=[]
ver=hashlib.md5(b''.join(open(R+f,'rb').read() for f in('shots/core.js','sets/post.js','sets/sets.js','chars/char.js','chars/animals.js','chars/poses.js','chars/materials.js'))).hexdigest()[:6]
for s in L:
    fp=P.ev('i=>API.fingerprint(i)',s['id'])+ver;f0,f1=round(s['t0']*24),round(s['t1']*24);o=f"{C}{s['id']}_{a.w}_{fp}.mp4";lst.append(o)
    if os.path.exists(o):continue
    for x in glob.glob(f"{C}{s['id']}_{a.w}_*"):os.remove(x)
    n=24//s['step'];ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(s['step']),'-i','-','-r','24','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-frames:v',str(f1-f0),o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(f0,f1,n):ff.stdin.write(P.raw(s['id'],[f/24],q=.9)[0])
    ff.stdin.close();ff.wait();os.replace(o+'.tmp.mp4',o);print(s['id'],flush=True)
P.close();o=a.o or f'{S}boards/{a.sel}.mp4';t='\n'.join(f"file '{x}'" for x in lst);l=C+f'l{os.getpid()}.txt';open(l,'w').write(t)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-ss',str(round(L[0]['t0']*24)/24),'-t',str(L[-1]['t1']-L[0]['t0']),'-i',R+'audio/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',o],check=True);os.remove(l);print(o)
