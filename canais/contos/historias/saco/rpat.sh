cd /home/claude/saco
python3 - <<'P' > pat.txt
import math
c=lambda x:math.ceil(x*24-1e-6)
R=[(0,2.58),(65.24,71.89),(125.8,130.45),(141.97,145.61),(151.64,159.67),(181.89,189.59),(274.87,286.78),(339.51,341.64),(399.35,405.62),(422.93,433.32),(439.28,443.28),(465.21,488.93),(488.93,494.33)]
for a,b in R:
    i,j=c(a),c(b)
    while i<j: k=min(j,i+120); print(i,k); i=k
P
xargs -P 2 -L 1 sh -c 'f=pat/$(printf %05d $0).mkv; [ -f $f ] || W=1920 H=1080 node cap2.js final2 video $0 $1 $f >> pat.log 2>&1' < pat.txt; echo ok > pat.ok
