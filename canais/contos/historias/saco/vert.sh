# vert.sh n -> folha vertical do short n (1 quadro a cada 1,5 s)
cd /home/claude/saco; T=$(python3 -c "
import json; q=json.load(open('short$1.json'))['q'][:-48]; print(','.join(f'{x:.3f}' for x in [q[2]]+q[36::36]))"); rm -rf v$1; mkdir v$1
cat > v$1/r.js <<J
const fs=require('fs');let s=fs.readFileSync('/home/claude/saco/cap2.js','utf8');s=s.replace("for (const t of a.split(','))","let z=0; for (const t of a.split(','))").replace("\`\${b}_\${(+t).toFixed(2).padStart(7, '0')}.jpg\`","\`\${b}/\${String(z++).padStart(3,'0')}_\${(+t).toFixed(1)}.jpg\`");fs.writeFileSync('/home/claude/saco/v$1/c.js',s);
J
node v$1/r.js; W=360 H=640 node v$1/c.js pub frames $T v$1 > v$1/log 2>&1; montage -label '%t' v$1/*.jpg -tile 10x -geometry 196x+2+2 -pointsize 11 /tmp/v$1.jpg; tail -1 v$1/log
