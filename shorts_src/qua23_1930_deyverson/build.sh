#!/bin/bash
# monta /home/claude/e3d/pub e empacota (precisa: npm i three@0.170 esbuild em /home/claude/e3d)
R=/home/claude/videos-sylence; P=/home/claude/e3d/pub; mkdir -p $P/fonts $P/logos
cp $R/assets/fonts/Anton-Regular.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf $P/fonts/; cp $R/assets/logos_hd/*.png $P/logos/
[ -d "$(dirname "$0")/fotos" ] && cp -r "$(dirname "$0")/fotos" $P/
rm -rf $P/v; [ -d "$(dirname "$0")/v" ] && cp -r "$(dirname "$0")/v" $P/
cp $R/toolkit/estadio3d/kit.js /home/claude/e3d/kit.js; cp "$(dirname "$0")"/cena.js /home/claude/e3d/; cp "$(dirname "$0")"/*.json /home/claude/e3d/caps.json 2>/dev/null
cd /home/claude/e3d && npx esbuild cena.js --bundle --alias:kit=./kit.js --outfile=pub/b.js --log-level=warning && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > pub/index.html
