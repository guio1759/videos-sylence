cd /home/claude/long13
for c in "$@"; do
  for k in 0 1 2 3; do python3 doc.py $c part $k 4 & done; wait
  python3 doc.py $c final 4
done
echo ALLDONE
