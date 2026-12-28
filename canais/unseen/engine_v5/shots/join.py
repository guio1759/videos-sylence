#!/usr/bin/env python3
"""python3 join.py [scene|all] [960x540] : out/shots/*.mp4 (video copied, never encoded again) + audio/mix.wav -> out/<scene>.mp4 or out/film.mp4 ; prints loudness and A/V length"""
from lib import *
A=[x for x in sys.argv[1:] if 'x' not in x];Z=([x for x in sys.argv[1:] if 'x' in x]+['shots'])[0]
sel=A[0] if A else 'all';TL=json.load(open(R+'audio/timeline.json'));L=[]
for j in glob.glob(f'{S}out/{Z}/s*.json'):
    n=os.path.basename(j)[:-5]
    if '_v' in n or not(sel=='all' or n.startswith(sel)):continue
    d=json.load(open(j));L.append((d['t0'],d['t1'],n,d['frames']))
L.sort();gap=[f'{a[2]} > {b[2]}: {b[0]-a[1]:+.3f}' for a,b in zip(L,L[1:]) if abs(a[1]-b[0])>.02]
if gap:print('GAPS',gap)
X={subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=extradata_hash','-show_data_hash','md5','-of','csv=p=0',f'{S}out/{Z}/{x[2]}.mp4'],capture_output=True,text=True).stdout for x in L};assert len(X)==1,'shots were encoded with different x264 settings: render the odd ones again with --force'
t0=round(L[0][0]*24)/24;N=sum(x[3] for x in L);assert gap or N==round(L[-1][1]*24)-round(L[0][0]*24),'frame count'
l=S+'out/.list.txt';open(l,'w').write(''.join(f"file '{Z}/{x[2]}.mp4'\n" for x in L));o=S+f"out/{'film' if sel=='all' else sel}{'' if Z=='shots' else '_'+Z}.mp4";t=o[:-4]+'.tmp.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-ss',f'{t0:.6f}','-t',f'{N/24:.6f}','-i',R+'audio/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',t],check=True);os.replace(t,o)
q=subprocess.run(['ffmpeg','-hide_banner','-i',o,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr;print(o,f'{N} frames {N/24:.2f} s',re.findall(r'I:\s+(-?[\d.]+ LUFS)',q)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+ dBFS)',q)[-1],os.path.getsize(o)//1000000,'MB')
