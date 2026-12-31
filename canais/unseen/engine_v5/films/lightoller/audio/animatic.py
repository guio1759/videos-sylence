"""text cards + mix -> animatic.mp4"""
import json,os,subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont
A='/home/claude/filme/audio/'; T=json.load(open(A+'timeline.json')); S={b['id']:b for s in json.load(open(A+'../story/script.json'))['scenes'] for b in s['beats']}; CU=json.load(open(A+'cues.json'))['cues']; B={b['id']:b for b in T['beats']}
D='/home/claude/work/cards'; os.makedirs(D,exist_ok=True); fp=lambda s,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
COL={'NARRATOR':(235,235,235),'ada':(255,205,120),'knight':(130,190,255),'crawford':(160,230,160)}; ev=[]
for b in T['beats']:
    ev.append((b['t0'],'beat',b['id'],None)); s=b['speech']
    if s: ev+= [(s['t0'],'say',b['id'],None),(s['t1'],'hold',b['id'],None)]
for c in CU:
    if c['type']=='fx' and not c['id'].startswith('f09_tick'): t=c.get('t',B[c['beat']]['t0']+c.get('offset',0)) if 'beat' in c else c['t']; ev.append((max(0,t),'fx',None,c))
ev.sort(key=lambda e:e[0]); fr=[]; cur=None; st='beat'; fxs=[]
def card(i,b,st,fx):
    im=Image.new('RGB',(960,540),(18,20,26)); d=ImageDraw.Draw(im); x=S[b['id']]; s=b['speech']; who=s['speaker'] if s else 'ACTION'
    d.text((30,20),f"{b['id']}   {b['set']} / {b['state']}   {b['t0']:.1f}-{b['t1']:.1f}s",font=fp(17),fill=(140,145,155)); d.text((30,52),who.upper(),font=fp(22,1),fill=COL.get(who,(255,120,120))); y=88
    if s:
        for l in textwrap.wrap(s['text'],52): d.text((30,y),l,font=fp(27,1 if st=='say' else 0),fill=COL.get(who) if st=='say' else (95,98,105)); y+=36
    y=max(y+14,270)
    for l in textwrap.wrap(x['action'],92)[:7]: d.text((30,y),l,font=fp(16),fill=(165,170,180)); y+=22
    y=460
    for c in fx[-3:]: d.text((30,y),f"* {c['file'].split('/')[-1][:-4]}: {c['anchor']}",font=fp(16),fill=(255,150,110)); y+=22
    f=f'{D}/{i:04d}.png'; im.save(f); return f
for k,(t,ty,bi,c) in enumerate(ev):
    if ty=='beat': cur=B[bi]; st='beat'
    elif ty in('say','hold'): st=ty
    else: fxs.append((t,c))
    e=ev[k+1][0] if k+1<len(ev) else T['total']; F0,F1=round(t*24),round(e*24)
    if F1>F0 and cur: fr.append((card(k,cur,st,[c for u,c in fxs if t-u<1.2]),(F1-F0)/24))
open(D+'/l.txt','w').write(''.join(f"file '{f}'\nduration {d:.5f}\n" for f,d in fr)+f"file '{fr[-1][0]}'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',D+'/l.txt','-i',A+'mix.wav','-vf','fps=24,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','24','-c:a','aac','-b:a','192k','-t',str(T['total']),A+'animatic.mp4'],check=True)
