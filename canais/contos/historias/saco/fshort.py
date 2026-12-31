# acabamento dos shorts: som (voz+efeitos do filme, narração nova, música), legenda palavra a palavra, cartela final
import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/saco'); from shorts import *
V=sf.read('/home/claude/saco/stemV.wav',dtype='float32')[0]; B=sf.read('/home/claude/saco/stemB.wav',dtype='float32')[0]; NV=subprocess.run(['ffmpeg','-v','error','-i','/home/claude/saco/voz/n48.wav','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; NV=np.frombuffer(NV,np.float32).copy()
rm=lambda x:np.sqrt((x**2).mean())+1e-7
def hh(x): c=int(round(x*100)); return f'{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}'
def som(i):
    q,P,A,t,T=linha(i); N=int(T*SR); v=np.zeros(N,np.float32); b=np.zeros(N,np.float32); k=int(.025*SR)
    def cola(d,x,at,g=1.):
        x=x.copy()*g; x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); j=int(at*SR); m=min(len(x),N-j); d[j:j+m]+=x[:m]
    for c in A:
        n=int(c[3]*SR)
        if c[0]=='F': j=int(c[1]*SR); cola(v,V[j:j+n],c[2]); cola(b,B[j:j+n],c[2])
        else:
            j=int(c[1]*SR); y=NV[j:j+n]; y=np.tanh(y*(.10/rm(y[np.abs(y)>.01]))*1.05); cola(v,y,c[2]); u=0
            for ca,cb,dd in c[4]: L=(dd or c[3]-u); j=int(ca*SR); cola(b,B[j:j+int(L*SR)],c[2]+u,.55); u+=L
    nome,off=S[i]['mus']; x=subprocess.run(['ffmpeg','-v','error','-ss',str(off),'-i',f'/home/claude/musica/{nome}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; x=np.resize(np.frombuffer(x,np.float32),N).copy(); x=x/rm(x)*.045; x[:SR]*=np.linspace(.4,1,SR); f=int(.8*SR); x[-f:]*=np.linspace(1,0,f)
    env=np.sqrt(np.convolve(v**2,np.ones(4410)/4410,'same')); cv=lambda a:np.convolve(np.where(env>.012,a,1.).astype(np.float32),np.ones(8000)/8000,'same'); bg=x*cv(.42)+b*cv(.55); g=np.ones(N,np.float32); w_=int(.5*SR)
    for a in range(0,N,w_):
        if rm(v[a:a+w_])>.02: s_=20*np.log10(rm(v[a:a+w_])/rm(bg[a:a+w_])); g[a:a+w_]=10**(-max(0,min(14,10-s_))/20)
    g=np.convolve(np.pad(g,9000,mode='edge'),np.ones(9000)/9000,'same')[9000:-9000].astype(np.float32); sf.write(f'/home/claude/saco/s{i}.wav',np.tanh(v+bg*g),SR)
    subprocess.run(f'ffmpeg -nostdin -v error -y -i /home/claude/saco/s{i}.wav -af "highpass=f=40,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=180,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 /home/claude/saco/s{i}n.wav',shell=True,check=True)
    # legenda
    H='''[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: L,Anton,168,&H00FFFFFF,&H00FFFFFF,&H00140810,&H90000000,0,0,0,0,100,100,1,0,1,12,5,5,40,40,0,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'''
    FORTE={'saco','homem','apito','corda','irmão','bia','téo','dá','dado','deu','carrega','dez','você','ouvindo','puxa','papa-figo','trás','sumiu','saiu','cascudo'}; P=sorted(P,key=lambda p:p[1]); ev=''
    for a,(tx,t0,t1) in enumerate(P):
        fim=min(P[a+1][1] if a+1<len(P) else t1+.35,t1+.45,t); fim=max(fim,t0+.10)
        lim=re.sub(r'[.,…:;!?"]+$','',tx) if not tx.endswith(('?','!')) else tx; cor='\\\\c&H0AD6FF&'.replace('\\\\','\\') if nz(tx) in {nz(z) for z in FORTE}-set() else ''
        ev+=f'Dialogue: 0,{hh(t0)},{hh(fim)},L,,0,0,0,,{{\\pos(540,1385){cor}\\fscx86\\fscy86\\t(0,70,\\fscx100\\fscy100)}}{lim.upper()}\n'
    open(f'/home/claude/saco/s{i}.ass','w').write(H+ev); return t,T
def junta(i):
    t,T=som(i); F='/home/claude/w/videos-sylence/assets/fonts/Anton-Regular.ttf'; nq=len(json.load(open(f'/home/claude/saco/short{i}.json'))['q'])-47; open(f'/home/claude/saco/ls{i}.txt','w').write(''.join(f"file '/home/claude/saco/sseg/s{i}_{a:05d}.mkv'\n" for a in range(0,nq,120)))
    dt=lambda tx,y,sz,c:f",drawtext=fontfile={F}:text='{tx}':fontsize={sz}:fontcolor={c}:borderw=9:bordercolor=black:x=(w-tw)/2:y={y}:enable='gte(t,{t:.2f})'"
    vf=f"tpad=stop_mode=clone:stop_duration=3,format=yuv420p,ass=/home/claude/saco/s{i}.ass:fontsdir=/home/claude/w/videos-sylence/assets/fonts,drawbox=x=0:y=0:w=iw:h=ih:color=black@.55:t=fill:enable='gte(t,{t:.2f})'"+dt('A HISTÓRIA COMPLETA',780,104,'white')+dt('TÁ NO CANAL',920,150,'0xFFD60A')+dt('Música - Kevin MacLeod (incompetech.com) CC BY 4.0',1740,34,'white@0.8').replace('borderw=9','borderw=3')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',f'/home/claude/saco/ls{i}.txt','-i',f'/home/claude/saco/s{i}n.wav','-vf',vf,'-t',f'{T:.2f}','-c:v','libx264','-preset','medium','-crf','19','-maxrate','6500k','-bufsize','12000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',f'/home/claude/saco/Saco_short{i}.mp4'],check=True); print(i,round(T,1))
if __name__=='__main__':
    for i in map(int,sys.argv[2:] or '12345678'): (junta if sys.argv[1]=='junta' else som)(i); print('ok',i)
