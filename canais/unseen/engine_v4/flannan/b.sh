cd /home/claude/v5 && cat util.js scenes.js tail.js shots.js > all.js && npx esbuild all.js --bundle --format=iife --outfile=bundle.js 2>&1 | grep -A6 -i error | head -30
echo '<body style="margin:0"><script src="bundle.js"></script>' > index.html
