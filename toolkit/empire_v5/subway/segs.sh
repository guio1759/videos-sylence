for k in "$@"; do a=$((k*900)); b=$((a+900)); [ $b -gt 14943 ] && b=14943; python3 rend.py video $a $b seg/$k.tmp.mp4 2>>seg/err.log && mv seg/$k.tmp.mp4 seg/$k.mp4; done
