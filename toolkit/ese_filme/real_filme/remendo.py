"""re-renderiza só as frases pedidas (por cena ou id) e cola por cima dos blocos. python3 remendo.py torre -> lista de trechos"""
import json,sys
S=json.load(open('/home/claude/e3d/dados.json'))['segs'];q=sys.argv[1:]
R=[]
for i,s in enumerate(S):
    if s['c'] in q or s['id'] in q:
        a=round((s['a']-.1)*30)/30;b=round((S[i+1]['a']-(2.6 if S[i+1]['cap'] else 0)+.3)*30)/30
        if R and a<=R[-1][1]+.01: R[-1][1]=b
        else: R.append([a,b])
for a,b in R: print(f"{a:.4f} {b:.4f}")
