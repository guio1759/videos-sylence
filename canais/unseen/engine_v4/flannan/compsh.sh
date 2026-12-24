cd /home/claude/v5
for k in 1 2 3 4 5 6 7 8; do while [ ! -e sh/fr$k/DONE ]; do sleep 15; done; nice python3 sh/comp_v.py $k go > cv$k.log 2>&1; done; touch SH_DONE
