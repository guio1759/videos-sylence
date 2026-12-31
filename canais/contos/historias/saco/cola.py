# v3: base = full4.mkv (v2 já com a cena inserida) + remendos pat5/
import json,subprocess
J=json.load(open('tempo_m.json')); FC,FX0,FX1=J['FC'],J['FX0'],J['FX1']; K=FX1-FX0; FB=1920*1080*3//2; P=[]
for l in open('pat5.txt'):
    a,b=map(int,l.split()); f=f'pat5/{a:05d}.mkv'; m=(FC+a-FX0) if a>=FX0 else (a+K if a>=FC else a); P.append((m,m+b-a,f))
le=lambda f:subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',f,'-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE,bufsize=FB*4)
B=le('full4.mkv'); out=subprocess.Popen('ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt yuv420p -s 1920x1080 -r 24 -color_range tv -i - -c:v libx264 -preset ultrafast -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 full.mkv'.split(),stdin=subprocess.PIPE,bufsize=FB*4)
ab={}; n=0
while True:
    d=B.stdout.read(FB)
    if len(d)<FB: break
    for a,b,f in P:
        if a<=n<b:
            if f not in ab: ab[f]=le(f)
            q=ab[f].stdout.read(FB); assert len(q)==FB,(n,f); d=q
    out.stdin.write(d); n+=1
out.stdin.close(); out.wait(); print('quadros',n,n/24)
