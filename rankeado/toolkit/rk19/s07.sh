UA="RankeadoBR/1.0 (https://github.com/guio1759/videos-sylence; contact via GitHub) curl"
for i in $(seq 1 15); do
 for n in "MOTHER_OF_ALL_ASIA_-TOWER_OF_PEACE_01.jpg" "Montemaria_Statue.jpg" "Montemaria_Shrine_Batangas_1.jpg"; do
  h=$(printf '%s' "$n" | md5sum | cut -c1-2)
  for u in "https://upload.wikimedia.org/wikipedia/commons/thumb/${h:0:1}/$h/$n/960px-$n" "https://upload.wikimedia.org/wikipedia/commons/${h:0:1}/$h/$n"; do
   c=$(curl -s -o cand/s07_$n -w "%{http_code}" -A "$UA" "$u"); echo "$i $c $u"
   if [ "$c" = "200" ]; then echo "OK $n"; exit 0; fi; sleep 4
  done
 done; sleep 200
done
