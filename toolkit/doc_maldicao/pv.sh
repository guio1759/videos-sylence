# preview no fim de cada cena (85%)
c=$1; python3 - $c <<'PY'
import json,sys,subprocess
c=sys.argv[1]; j=json.load(open(f'/home/claude/long13/{c}/words.json')); s=j['segs']
ts=[a+0.85*((s[i+1][0] if i+1<len(s) else j['total'])-a) for i,(a,b) in enumerate(s)]
subprocess.run(['python3','doc.py',c,'prev']+[f'{t:.2f}' for t in ts])
PY
