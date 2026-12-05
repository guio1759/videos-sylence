// uso: node captura.js <pagina> <dur_s> <saida.mp4> [fps] [so_frames t1,t2]
const { chromium } = require('playwright'); const { spawn } = require('child_process'); const http = require('http'); const fs = require('fs'); const path = require('path');
const [pg, dur, out, fpsA, only] = process.argv.slice(2); const FPS = +(fpsA || 30);
const srv = http.createServer((q, r) => { const f = path.join(__dirname, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  const ct = f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : f.endsWith('.ttf') ? 'font/ttf' : 'application/octet-stream'; r.writeHead(200, { 'Content-Type': ct }); fs.createReadStream(f).pipe(r); }).listen(+(process.env.PORT || 8765));
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('console', m => console.log('PAGE', m.text())); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto("http://localhost:" + (process.env.PORT || 8765) + "/" + pg); await p.waitForFunction('window.ready === true', null, { timeout: 60000 });
  await p.evaluate(() => document.fonts.ready);
  if (only) { for (const t of only.split(',')) { await p.evaluate(t => window.renderAt(t), +t); await p.screenshot({ path: `${out}_${t}.jpg`, type: 'jpeg', quality: 85 }); } await b.close(); srv.close(); return; }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', out]);
  const N = Math.round(+dur * FPS); const t0 = Date.now(); const ST = Math.round(+(process.env.START || 0) * FPS);
  for (let i = 0; i < N; i++) { await p.evaluate(t => window.renderAt(t), (ST + i) / FPS); const buf = await p.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) console.log('frame', i, '/', N, ((Date.now() - t0) / 1000 / (i + 1)).toFixed(3), 's/frame'); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); srv.close(); console.log('ok', out);
})();
