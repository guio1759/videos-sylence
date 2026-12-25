#!/bin/bash
# monta /home/claude/e3d/pub (precisa: npm i three@0.170 esbuild em /home/claude/e3d)
R=/home/claude/videos-sylence; P=/home/claude/e3d/pub; H="$(dirname "$(readlink -f "$0")")"; rm -rf $P; mkdir -p $P/fonts $P/logos
cp $R/assets/fonts/Anton-Regular.ttf $R/assets/fonts/Caveat-Bold.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf $P/fonts/; cp /usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf $P/fonts/
for k in PAL NFO BOT SAN; do cp $R/assets/logos/$k.png $P/logos/; done; cp -r $H/fotos $P/
cp $R/toolkit/estadio3d/kit.js /home/claude/e3d/kit.js; cp $H/cena.js /home/claude/e3d/; cp $H/dados.json /home/claude/e3d/caps.json
cd /home/claude/e3d && npx esbuild cena.js --bundle --alias:kit=./kit.js --outfile=pub/b.js --log-level=warning && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > pub/index.html
