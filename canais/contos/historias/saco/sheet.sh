# sheet.sh dir de ate saida
cd /home/claude/saco/$1; ls -v *.jpg | awk -F_ -v a=$2 -v b=$3 '$1+0>=a && $1+0<b' | xargs -I{} echo {} | tr '\n' ' ' | xargs sh -c 'montage -label "%t" "$@" -tile 6x -geometry 330x+2+2 -pointsize 12 /tmp/'$4'.jpg' x
