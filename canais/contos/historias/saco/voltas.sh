cd /home/claude/saco; until [ -f mix3.ok ]; do sleep 3; done
xargs -P 2 -L 1 sh -c 'PLANO=short$0.json W=1080 H=1920 node cap3x.js fshort3 video $1 $2 sseg/s$0_$(printf %05d $1).mkv >> rs3.log 2>&1' < sh3.txt
for i in 1 2 3 4 5 6 7 8; do python3 fshort.py junta $i >> auto3.log 2>&1 && echo ok > sg3_$i.ok; done; echo ok > sg3.ok
