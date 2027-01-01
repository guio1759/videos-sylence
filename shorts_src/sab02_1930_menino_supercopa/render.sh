cd /home/claude/sup; C=/home/claude/videos-sylence/toolkit/estadio3d/captura.js; P=/home/claude/pub_sab02_1930_menino_supercopa; N=$(nproc); T=63.46
for i in $(seq 0 $((N-1))); do a=$(python3 -c "print(round($i*$T/$N*30)/30)"); b=$(python3 -c "print(round(($i+1)*$T/$N*30)/30)"); node $C $P video $a $b p$i.mp4 > r$i.log 2>&1 & done; wait; echo fim > fim.txt
