cd /home/claude/filme/chars; export NODE_PATH=/home/claude/v5/node_modules; E=/home/claude/v5/node_modules/.bin/esbuild; [ -x $E ] || E="npx esbuild"
$E demo.js --bundle --format=iife --outfile=demo.bundle.js --log-level=error; [ -n "$1" ] && $E lookdev.js --bundle --format=iife --outfile=look.js --log-level=error; true
