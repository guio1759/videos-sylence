# bundle of the Sundowner test page (ydemo.html), independent of b.sh
cd /home/claude/filme/sets && NODE_PATH=/home/claude/v5/node_modules nice /home/claude/v5/node_modules/.bin/esbuild ydemo.js --bundle --format=iife --outfile=ydemo.bundle.js --log-level=error
