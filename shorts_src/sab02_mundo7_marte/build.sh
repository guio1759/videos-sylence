#!/bin/bash
# prévia: node /home/claude/e3d/captura.js /home/claude/pub_sab02_mundo7_marte frames 0,1,2 /tmp/x
R=/home/claude/videos-sylence; H="$(dirname "$(readlink -f "$0")")"; E=/home/claude/e3d; N=$(basename $H); P=/home/claude/pub_$N; mkdir -p $P/{fonts,logos,i} $E/$N; cp $R/assets/fonts/{Anton-Regular,Caveat-Bold}.ttf $P/fonts/; cp $R/assets/logos/*.png $P/logos/; cp $R/assets/logos_hd/*.png $P/logos/; cp $H/i/*.jpg $P/i/; mkdir -p $P/cf; cp $H/cf/*.jpg $P/cf/; cp $R/toolkit/estadio3d/captura.js $E/; cp $H/src/* $E/$N/
cd $E/$N && ../node_modules/.bin/esbuild cena.js --bundle --outfile=$P/b.js --log-level=warning --loader:.json=json && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > $P/index.html
