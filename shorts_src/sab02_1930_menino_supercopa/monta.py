"""insere a pausa do replay depois da frase 5 e gera dados.json (prep.py)."""
import json,os,subprocess,numpy as np,soundfile as sf
A="/home/claude/sup/a"; H=os.path.dirname(os.path.abspath(__file__)); K=1.06; P=2.7*K
if not os.path.exists(A+"/orig.wav"): os.rename(A+"/narr.wav",A+"/orig.wav")
x,sr=sf.read(A+"/orig.wav"); x=x.mean(1) if x.ndim>1 else x; d=json.load(open(A+"/w2.json")); c=d["segs"][5][1]+.12
x=np.concatenate([x[:int(c*sr)],np.zeros(int(P*sr)),x[int(c*sr):]]); sf.write(A+"/narr.wav",x,sr)
m=lambda t:round(t+(P if t>c else 0),3); d["segs"]=[[m(a),m(b)] for a,b in d["segs"]]
for w in d["words"]: w["t0"]=m(w["t0"])
json.dump(d,open(A+"/words.json","w"),ensure_ascii=False)
subprocess.run(["python3",H+"/../../toolkit/estadio3d/prep.py",A,H,str(K)],check=True)
D=json.load(open(H+"/dados.json")); D["meta"]={"replay":[round(c/K,3),round((c+P)/K,3)]}; json.dump(D,open(H+"/dados.json","w"),ensure_ascii=False); print(D["meta"],D["segs"])
