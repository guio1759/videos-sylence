cd /home/claude/v4; while [ ! -e fr/DONE ]; do sleep 5; done
rm -f fr/002_*; python3 rend.py 0 1 tl.json fr 1920 1080; touch fr/DONE2
sleep 1; for k in 1 2 3 4 5 6; do python3 rend_v.py 0 2 sh/tl$k.json sh/fr$k 1080 1920 & python3 rend_v.py 1 2 sh/tl$k.json sh/fr$k 1080 1920 & wait; touch sh/fr$k/DONE; done
