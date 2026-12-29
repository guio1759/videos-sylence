#!/bin/bash
R=/home/claude/videos-sylence; H="$(dirname "$(readlink -f "$0")")"; E=/home/claude/e3d; N=$(basename $H); P=/home/claude/pub_$N; rm -rf $P; mkdir -p $P/fonts $P/logos $E/$N
cp $R/assets/fonts/{Anton-Regular,Caveat-Bold}.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf /usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf $P/fonts/; cp $R/assets/logos/{BOT,VAS,FLA,MUN,CSK}.png $P/logos/ 2>/dev/null; cp $R/assets/logos_hd/*.png $P/logos/; cp -r $H/fotos $P/
cp $R/toolkit/estadio3d/{kit,duelo,raiox}.js $H/cena.js $E/$N/ 2>/dev/null; cp $H/dados.json $E/$N/caps.json
cd $E/$N && ../node_modules/.bin/esbuild cena.js --bundle --alias:kit=./kit.js --outfile=$P/b.js --log-level=warning && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > $P/index.html
