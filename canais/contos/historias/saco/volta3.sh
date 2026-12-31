cd /home/claude/saco; until tail -1 rs.log | grep -q FIM; do sleep 3; done
xargs -P 2 -L 1 sh -c 'W=1920 H=1080 node cap2.js final3 video $0 $1 pat3/$(printf %05d $0).mkv >> pat3.log 2>&1' < pat3.txt; echo ok > p3.ok
python3 mix.py longo > mixa.log 2>&1; cp mixn.wav mixn_m.wav; python3 mix.py filme > mixb.log 2>&1; cp mixn_m.wav mixn.wav; echo ok > mix3.ok
bash fim.sh Saco_LONGO_v3.mp4 > fim.log 2>&1; echo ok > fim3.ok
