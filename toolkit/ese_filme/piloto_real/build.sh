#!/bin/bash
# amostra 16:9: usa o kit do estadio3d com W/H trocados
R=/home/claude/videos-sylence; Q=/home/claude/e3d; P=$Q/pub; D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p $P/fonts $P/logos
cp $R/assets/fonts/Anton-Regular.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf $P/fonts/; for k in CAP CAM BAH CFC CRU FLU GRE MIR RBB SAN VAS VIT SAO PAL FLA COR; do cp $R/assets/logos/$k.png $P/logos/; done; cp $R/assets/logos_hd/{COR,FLA,PAL,SAO,RMA}.png $P/logos/
sed -e 's/W = 1080, H = 1920, SAFE = {[^}]*}/W = 1920, H = 1080, SAFE = { x0: 96, x1: 1824, y0: 54, y1: 1026, capY: 975, capW: 1300 }/' -e "s/y = SAFE.capY, size = 84/y = SAFE.capY, size = 74/" -e 's/createLinearGradient(0, 0, 0, 620)/createLinearGradient(0, 0, 0, 330)/; s/fillRect(0, 0, W, 620)/fillRect(0, 0, W, 330)/' -e 's/st: 15, a: u, max: 900/st: 14, a: u, max: 1300/' $R/toolkit/estadio3d/kit.js > $Q/kit.js
cp $D/cena.js $D/../sim.json $Q/; cp $D/dados.json $Q/caps.json; cd $Q && npx esbuild cena.js --bundle --alias:kit=./kit.js --outfile=pub/b.js --log-level=warning && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > pub/index.html
