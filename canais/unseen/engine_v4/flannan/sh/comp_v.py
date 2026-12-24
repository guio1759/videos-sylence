import sys; sys.path.insert(0,"."); sys.path.insert(0,"/home/claude/v5")
import os,sys,json,re; k=int(sys.argv[1]); os.environ['TLF']=f'sh/tl{k}.json'; sys.path.insert(0,'sh')
import comp as C,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFilter
from story6 import SH
q=SH[k]; W,H=1080,1920; C.W,C.H=W,H; C.FR=f'sh/fr{k}'; TL=C.TL; S=TL['shots']; TOT=TL['total']
yy,xx=np.mgrid[0:H,0:W]; vg=(1-.2*np.clip(((xx/W-.5)**2*3+(yy/H-.5)**2*3),0,1)**1.3)[...,None].astype(np.float32); G=[np.rot90(g).copy() for g in C.G]
syl=lambda w:max(1,len(re.findall(r'[aeiouy]+',w.lower())))+(1.1 if re.search(r'[.,?]$',w) else 0)
CH=[]
for v in TL['voice']:
    ws=v['t'].split(); tot=sum(map(syl,ws)); a=0; cur=[]; t0=v['s']
    for i,w in enumerate(ws):
        cur.append(w); a+=syl(w); e=v['s']+v['d']*a/tot
        if re.search(r'[.,?]$',w) and len(cur)>1 or len(' '.join(cur))>19 or i==len(ws)-1: CH.append((t0,e,' '.join(cur))); cur=[]; t0=e
CRD={}
THB=Image.open('flannan_thumb.jpg').convert('RGB').resize((900,506),Image.LANCZOS)
SRC="Photo: JJM / geograph.org.uk, CC BY-SA 2.0   ·   Music: "+f'"{q["m"].replace("_"," ")}" Kevin MacLeod, CC BY 4.0'
CRD0={'p_anna':'Nils Strindberg / Grenna Museum, CC BY-SA 4.0','p_lovers':'Gösta Florman, public domain','p_crash2':'Tekniska museet, CC BY 2.0','p_ekholm':'Tekniska museet, CC BY 2.0','p_grave':'Holger Ellgaard, CC BY-SA 3.0','p_map':'Map: Johan Elisson, CC BY-SA 3.0','bath':'Tekniska museet, CC BY 2.0','devs':'Strindberg / Tekniska museet, CC BY 2.0'}
def frame(t):
    i=next((j for j,s in enumerate(S) if t<s['b']-1e-6),len(S)-1); s=S[i]; im=C.fr(i,t-s['a'])
    if im.size!=(W,H): im=im.resize((W,H),Image.BICUBIC)
    a=1-C.sm(2.5,2.9,t)
    if a>0:
        sz=150
        while C.ft(sz).getlength(q['h'])>W*.88: sz-=4
        im=C.label(im,q['h'],a,(W/2,H*.15),sz,"mm",14)
    c=next((c for c in CH if c[0]-.03<=t<c[1]-.03),None)
    if c: im=C.label(im,c[2],1,(W/2,H*.735),86 if C.ft(86).getlength(c[2])<W*.86 else 70,"mm",11)
    if s['n'] in CRD: im=C.label(im,CRD[s['n']],.85,(W/2,H*.82),30,"mm",6)
    if t>TOT-3.2:
        a2=C.sm(TOT-3.2,TOT-2.7,t); bb=Image.new('RGB',(W,H),(8,8,8)); im=Image.blend(im,bb,.55*a2); tb=Image.new('RGB',(916,522),(240,236,226)); tb.paste(THB,(8,8)); im=im.copy(); 
        if a2>0: im.paste(Image.blend(Image.new('RGB',tb.size,(0,0,0)),tb,a2),((W-916)//2,int(H*.36)))
    if t>TOT-3: im=C.label(im,"THE UNSEEN STORY",C.sm(TOT-3,TOT-2.5,t),(W/2,H*.15),92,"mm",13); im=C.label(im,SRC,.9*C.sm(TOT-3,TOT-2.5,t),(W/2,H*.845),27,"mm",6)
    return np.clip(np.asarray(im).astype(np.float32)*vg+G[int(t*12)%8],0,255).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[2]=="prev":
        n=9; c=Image.new("RGB",(270*n,480))
        for j in range(n): c.paste(Image.fromarray(frame([0,1.2][j] if j<2 else TOT*(j-1)/7.3)).resize((270,480)),(j*270,0))
        c.save(f"pv{k}.jpg",quality=88); sys.exit()
    C.SEC=[(S[0]['n'],q['m'],0)]; C.audio(f"s{k}.wav")
    p=subprocess.Popen(f"ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -i s{k}.wav -af loudnorm=I=-14:TP=-1.2 -ar 44100 -c:v libx264 -preset medium -b:v 6000k -maxrate 9000k -bufsize 14M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest out/flannan_short{k}_{q['k']}.mp4".split(),stdin=subprocess.PIPE)
    for j in range(int(TOT*24)): p.stdin.write(frame(j/24).tobytes())
    p.stdin.close(); p.wait()
