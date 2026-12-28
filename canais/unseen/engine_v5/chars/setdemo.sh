cd /home/claude/filme/chars; sed "s#'./post.js'#'../sets/post.js'#;s#'./sets.js'#'../sets/sets.js'#;s#'../chars/#'./#g;s#'./chars/out/'#'./out/'#;s#base:'./out/'#base:'./out/',bust:1#g;s#'./props.js'#'../sets/props.js'#;s#'./docs.js'#'../sets/docs.js'#;s#'./lib.js'#'../sets/lib.js'#g;s#'./world.js'#'../sets/world.js'#" ../sets/demo.js > setdemo.js; sed -i "s#^const q=new URL#setBase('../sets/');const q=new URL#" setdemo.js
sed -i "1s#^#import*as CH from'./char.js';window.CH=CH;#" setdemo.js
npx esbuild setdemo.js --bundle --format=iife --outfile=setdemo.bundle.js --log-level=error --alias:three=/home/claude/v5/node_modules/three
echo '<body style="margin:0"><script src="setdemo.bundle.js"></script>' > setdemo.html
sed 's#http://127.0.0.1:8141/sets/demo.html#http://127.0.0.1:8161/chars/setdemo.html#' ../sets/hint.py > hint3.py
