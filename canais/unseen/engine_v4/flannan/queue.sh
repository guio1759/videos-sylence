cd /home/claude/v5
while pgrep -f "python3 rend.py" >/dev/null; do sleep 20; done
for i in $(python3 -c "
import json;S=json.load(open('tl.json'))['shots'];print(' '.join('%03d'%i for i,s in enumerate(S) if s['n'] in('peg_one','pegs2','peg_close')))"); do rm -f fr/${i}_*; done
python3 rend.py 0 2 tl.json fr 1920 1080 & python3 rend.py 1 2 tl.json fr 1920 1080 & wait
touch fr/DONE
for k in 1 2 3 4 5 6 7 8; do python3 rend_v.py 0 2 sh/tl$k.json sh/fr$k 720 1280 & python3 rend_v.py 1 2 sh/tl$k.json sh/fr$k 720 1280 & wait; touch sh/fr$k/DONE; done
touch sh/ALLDONE
