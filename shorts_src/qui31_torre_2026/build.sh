#!/bin/bash
R=/home/claude/videos-sylence; H="$(dirname "$(readlink -f "$0")")"; E=/home/claude/e3d; N=$(basename $H); P=/home/claude/pub_$N; mkdir -p $P/fonts $P/logos $E/$N
cp $R/assets/fonts/Anton-Regular.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf $P/fonts/; cp $R/assets/logos/{NOV,VIT,FLA,PAL,BOT,INT}.png $P/logos/; cp $R/assets/logos_hd/{FLA,PAL}.png $P/logos/; cp -r $H/fotos $P/; cp $R/toolkit/estadio3d/captura.js $E/
cp $R/toolkit/estadio3d/torre.js $H/cena.js $H/dados.json $E/$N/
cd $E/$N && ../node_modules/.bin/esbuild cena.js --bundle --outfile=$P/b.js --log-level=warning --loader:.json=json && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > $P/index.html
