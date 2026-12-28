#!/usr/bin/env python3
"""python3 sheets.py film.mp4 outprefix [every seconds .5] : contact sheets, 6 columns, 60 frames per sheet, time code and shot id burnt in"""
from lib import *;from PIL import ImageDraw,ImageFont
f,o=sys.argv[1:3];e=float(sys.argv[3]) if len(sys.argv)>3 else .5;w,h=480,270
Z=sys.argv[4] if len(sys.argv)>4 else 'shots';SH=sorted((d['t0'],d['t1'],os.path.basename(j)[:-5]) for j in glob.glob(f'{S}out/{Z}/s*.json') for d in [json.load(open(j))])
FN=ImageFont.truetype([x for x in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if 'Bold' in x and 'Sans' in x][0],20)
p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f"select='not(mod(n\\,{round(e*24)}))',scale={w}:{h}",'-fps_mode','vfr','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);I=[];n=k=0;OFF=next((round(x[0]*24)/24 for x in SH if x[2].startswith(os.path.basename(f)[:3])),0) if re.match(r's\d\d',os.path.basename(f)) else 0
def flush():
    global I,k
    if I:k+=1;c=Image.new('RGB',(w*6,h*((len(I)+5)//6)));[c.paste(m,(i%6*w,i//6*h)) for i,m in enumerate(I)];c.save(f'{o}_{k:02d}.jpg',quality=88);I=[]
while True:
    b=p.stdout.read(w*h*3)
    if len(b)<w*h*3:break
    m=Image.frombytes('RGB',(w,h),b);t=OFF+n*e;n+=1;s=next((x[2] for x in SH if x[0]-.021<=t+1e-6<x[1]-.021),'?');d=ImageDraw.Draw(m);x=f'{int(t//60)}:{t%60:04.1f}  {s}';q=d.textbbox((0,0),x,font=FN);d.rectangle((0,0,q[2]+10,q[3]+6),fill=(0,0,0));d.text((5,2),x,font=FN,fill=(255,230,80));I.append(m)
    if len(I)==60:flush()
flush();print(n,'frames',k,'sheets')
