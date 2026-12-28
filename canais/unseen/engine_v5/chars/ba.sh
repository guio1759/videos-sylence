cd /home/claude/filme/chars; rm -f b.done; for k in ducat mary muirhead; do python3 build_char.py $k $@; done > b.log 2>&1; touch b.done
