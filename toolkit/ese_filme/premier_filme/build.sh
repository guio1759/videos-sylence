#!/bin/bash
# monta /home/claude/e2d (npm i esbuild world-atlas topojson-client). Antes: roteiro.py -> voz_run.py (dados.json), sim.py + tabela.py (temp.json)
R=/home/claude/videos-sylence; Q=/home/claude/e2d; P=$Q/pub; D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p $P/{fonts,logos,bg}
cp $R/assets/fonts/{Anton-Regular,Caveat-Bold}.ttf /usr/share/fonts/opentype/inter/Inter-Black.otf $P/fonts/; cp $D/logos/*.png $P/logos/; cp $R/assets/logos_hd/{FLA,PAL}.png $P/logos/; cp $D/bg/* $P/bg/; cp $D/../real_filme/abertura/bola.png $P/bg/; cp $D/../real_filme/fotos/allianz.jpg $P/bg/
cp $D/{base.js,cena.js,cine.js,dados.json,temp.json,cred.json} $Q/; sed 's/export const W = 1080, H = 1920;/export const W = 1920, H = 1080;/' $R/toolkit/boneco/rig.js > $Q/rig.js
sed 's/width: 1080, height: 1920/width: 1920, height: 1080/' $R/toolkit/estadio3d/captura.js > $Q/captura.js; cd $Q && npx esbuild cena.js --bundle --outfile=pub/b.js --log-level=warning && echo '<!doctype html><meta charset=utf8><body><script src=b.js></script>' > pub/index.html
