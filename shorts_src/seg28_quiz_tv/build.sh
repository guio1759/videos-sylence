#!/bin/bash
# monta /home/claude/e3d_$1 (1 pasta por vídeo, para renderizar em paralelo)
R=/home/claude/videos-sylence; H="$(dirname "$(readlink -f "$0")")"; E=/home/claude/e3d; N=$(basename $H); P=/home/claude/pub_$N; rm -rf $P; mkdir -p $P/fonts $P/logos $E/$N
cp $R/assets/fonts/Anton-Regular.ttf $R/assets/fonts/Caveat-Bold.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf /usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf $P/fonts/
for k in FLA GRE BEN PAL COR VIT CAM BAH SAO MID ATM VAS CEL; do [ -f $R/assets/logos_hd/$k.png ] && cp $R/assets/logos_hd/$k.png $P/logos/ || cp $R/assets/logos/$k.png $P/logos/; done; [ -d $H/fotos ] && cp -r $H/fotos $P/
cp $R/toolkit/estadio3d/{kit,palco_tv,emblema}.js $H/cena.js $E/$N/; cp $H/dados.json $E/$N/caps.json
cd $E/$N && ../node_modules/.bin/esbuild cena.js --bundle --alias:kit=./kit.js --outfile=$P/b.js --log-level=warning && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > $P/index.html
