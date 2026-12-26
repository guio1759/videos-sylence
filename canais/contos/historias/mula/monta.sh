# monta.sh dir prefixo por_folha : folhas de contato com rótulo
cd $1; rm -f ../$2_*.jpg; ls -v *.jpg | xargs -n ${3:-30} | awk '{print NR" "$0}' | while read n l; do montage -label '%t' $l -tile 6x -geometry 330x+3+3 -pointsize 13 ../$2_$n.jpg; done; ls ../$2_*
