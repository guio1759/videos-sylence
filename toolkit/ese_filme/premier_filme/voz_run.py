import sys,os,json,hashlib,re,difflib,unicodedata,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+"/../../shorts_v3",H+"/../../common"]
from roteiro import S,NUM,MUS; import gvoz,musicas; from voz import squeeze
SR=24000;A="/home/claude/ese/audio/";os.makedirs(A+"seg",exist_ok=True);PRE=2.3;TEMPO=1.05
W0=[]
t=0.0;parts=[];segs=[]
for s in S:
    k=A+"seg/"+s["id"]+"_"+hashlib.md5(f"{s['tx']}{s['r']}{TEMPO}".encode()).hexdigest()[:8]+".wav"
    if not os.path.exists(k):
        open("/tmp/g.wav","wb").write(gvoz.synth_chunk(s["tx"],"Sadaltager",s["r"]))
        subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/g.wav -ac 1 -ar {SR} /tmp/g24.wav",shell=True,check=True)
        a,_=sf.read("/tmp/g24.wav",dtype="float32");a=squeeze(a,.30,.24);sf.write("/tmp/s.wav",a,SR)
        subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/s.wav -af atempo={TEMPO} -ar {SR} {k}",shell=True,check=True)
    b,_=sf.read(k,dtype="float32")
    if s["cap"]: parts.append(np.zeros(int(PRE*SR),np.float32));t+=PRE
    segs.append((t,t+len(b)/SR));parts+=[b,np.zeros(int(s["g"]*SR),np.float32)];t+=len(b)/SR+int(s["g"]*SR)/SR
a=np.concatenate(parts);sf.write(A+"raw.wav",a/np.abs(a).max()*.9,SR)
subprocess.run(f"ffmpeg -loglevel error -y -i {A}raw.wav -af 'highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=3,equalizer=f=150:t=q:w=1:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80' -ar 44100 {A}narr.wav && ffmpeg -loglevel error -y -i {A}narr.wav -ar 16000 -ac 1 /tmp/n16.wav",shell=True,check=True)
CJ=A+"whisper.json";WC=json.load(open(CJ)) if os.path.exists(CJ) else {}
x,_=sf.read("/tmp/n16.wav",dtype="float32");m=None
n=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode())
out=[];TR=[]
for s,(a0,b0) in zip(S,segs):
    y=x[max(0,int((a0-.1)*16000)):int((b0+.15)*16000)]
    ck=hashlib.md5(y.tobytes()).hexdigest()
    if ck not in WC:
        if m is None:
            from faster_whisper import WhisperModel
            m=WhisperModel("small",device="cpu",compute_type="int8")
        sg,_=m.transcribe(y,language="pt",word_timestamps=True,initial_prompt="Futebol, Premier League, Flamengo, Palmeiras, Hull, Coventry, Bournemouth, Brentford, Sunderland, Nottingham Forest, Newcastle, Wanderley, Opta.",beam_size=1)
        WC[ck]=[(w.word.strip(),w.start) for q in sg for w in q.words];json.dump(WC,open(CJ,"w"))
    H_=[(w,t0+a0-.1) for w,t0 in WC[ck]];TR.append((s["id"]," ".join(w for w,_ in H_)))
    def al(T):
        tt=[None]*len(T)
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[n(q) for q in T],[n(w) for w,_ in H_],autojunk=False).get_opcodes():
            if op=="equal" or (op=="replace" and i2-i1==j2-j1):
                for q in range(i2-i1): tt[i1+q]=max(a0,H_[j1+q][1])
        tt[0]=tt[0] if tt[0] is not None else a0
        ln=[len(q)+1 for q in T];k=0
        while k<len(T):
            if tt[k] is None:
                e=next((q for q in range(k,len(T)) if tt[q] is not None),len(T));te=tt[e] if e<len(T) else b0;tot=sum(ln[k-1:e]);c=ln[k-1]
                for q in range(k,e): tt[q]=tt[k-1]+(te-tt[k-1])*c/tot;c+=ln[q]
                k=e
            else:k+=1
        for q in range(1,len(tt)): tt[q]=max(tt[q],tt[q-1]+.03)
        return tt
    F=s["tx"].split();tf=al(F)                      # tempos das palavras FALADAS (gatilhos)
    # legenda: troca números e herda o tempo da 1ª palavra falada do trecho
    tx=s["tx"];mk=[]
    pos=[];p=0
    for w in F: q=tx.index(w,p);pos.append(q);p=q+len(w)
    reps=[]
    for u,v in NUM:
        for g in re.finditer(r"(?<!\w)"+re.escape(u),tx):
            if not any(g.start()<e and b<g.end() for b,e,_ in reps): reps.append((g.start(),g.end(),v))
    reps.sort();L=[];i=0;c=0
    tm=lambda o: tf[max(k for k in range(len(F)) if pos[k]<=o)]
    for b,e,v in reps+[(len(tx),len(tx),"")]:
        for g in re.finditer(r"\S+",tx[c:b]): L.append([g.group(),tm(c+g.start())])
        vs=v.split();t0=tm(b) if b<len(tx) else 0;t1=tm(max(b,e-1)) if b<len(tx) else 0
        for k,w in enumerate(vs): L.append([w,t0+(t1-t0)*k/max(1,len(vs))])
        c=e
        if L and vs and c<len(tx) and tx[c] in ".,!?:": 
            g=re.match(r"[.,!?:]+",tx[c:]);L[-1][0]+=g.group();c+=len(g.group())
    for k in range(1,len(L)): L[k][1]=max(L[k][1],L[k-1][1]+.02)
    caps=[];cc=[]
    for k,(w,tt) in enumerate(L):
        cc.append([w.upper().rstrip(".,:"),round(tt,3),w[-1] in ".,!?:"]);nx=L[k+1][0] if k+1<len(L) else None
        tam=sum(len(q[0])+1 for q in cc);fim_=w[-1] in ".!?"
        placar=nx is not None and ((w[0].isdigit() and nx.lower()=='a') or (w.lower()=='a' and nx[0].isdigit()))
        if placar: continue
        if nx is None or fim_ or (w[-1] in ",:" and tam>6) or (tam+len(nx)>27 and tam>5) or len(cc)==6:
            if nx is None and caps and tam<5 and len(caps[-1])<4 and not fim_: caps[-1]+=cc
            else: caps.append(cc)
            cc=[]
    k=1
    while k<len(caps):
        if len(caps[k])==1 and not caps[k-1][-1][2] and len(caps[k][0][0])<=14 and sum(len(q[0])+1 for q in caps[k-1]+caps[k])<=32: caps[k-1]+=caps.pop(k)
        else: k+=1
    ST=set("O A OS AS UM UMA DO DA DOS DAS NO NA NOS NAS EM PRA PRO DE E É QUE ELE SE COM OU AO POR SEU JÁ NUM PELA MAIS É".split())
    for k in range(len(caps)-1):                       # artigo/preposição nunca fica pendurado no fim da legenda
        while len(caps[k])>1 and caps[k][-1][0] in ST and not caps[k][-1][2]: caps[k+1].insert(0,caps[k].pop())
    caps=[[[w,tq] for w,tq,_ in q] for q in caps]
    out.append(dict(id=s["id"],c=s["c"],p=s["p"],cap=s["cap"],a=round(a0,3),b=round(b0,3),w=[[w,round(q,3)] for w,q in zip(F,tf)],caps=[[c for c in q if c[0]] for q in caps]))
json.dump(dict(segs=out,total=round(t,2),musicas=[m[1] for m in MUS],credmus=musicas.credito([m[1] for m in MUS])),open(H+"/dados.json","w"),ensure_ascii=False)
print("total",t)
for (i,q),s in zip(TR,S):
    r=difflib.SequenceMatcher(None,n(q),n(s["tx"])).ratio()
    if r<.86: print(i,round(r,2),"|",q,"|",s["tx"])
for o in out: print(o["id"]," | ".join(" ".join(x[0] for x in y) for y in o["caps"]))
