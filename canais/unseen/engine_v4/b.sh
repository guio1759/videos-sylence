cat base.js sets.js tail.js shots.js > all.js; npx esbuild all.js --bundle --format=iife --outfile=bundle.js 2>&1 | grep -A6 -i error | head -20
