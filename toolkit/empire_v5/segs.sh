# bash segs.sh k1 k2 ... : renderiza os blocos de 900 quadros
for k in "$@"; do a=$((k*900)); b=$((a+900)); [ $b -gt 14693 ] && b=14693; python3 rend.py video $a $b seg/$k.tmp.mp4 2>/dev/null && mv seg/$k.tmp.mp4 seg/$k.mp4; done
