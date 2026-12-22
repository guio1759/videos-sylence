// node captura.js <pasta_pub> frames 0,1.2,3 saida_prefixo | node captura.js <pasta_pub> video <t0> <t1> saida.mp4
const { chromium } = require('playwright'), { spawn } = require('child_process'), http = require('http'), fs = require('fs'), path = require('path');
const [dir, modo, a, b, c] = process.argv.slice(2);
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : f.endsWith('.png') ? 'image/png' : 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0, async () => {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('console', m => console.log('PAGE', m.text())); p.on('pageerror', e => { console.log('ERR', e.message); });
  await p.goto(`http://localhost:${srv.address().port}/index.html`); await p.waitForFunction('window.ready===true', null, { timeout: 90000 });
  const fr = async (t, dbg) => Buffer.from((await p.evaluate(([t, d]) => { window.renderAt(t, d); return document.querySelector('canvas').toDataURL('image/jpeg', .95); }, [t, dbg])).split(',')[1], 'base64');
  if (modo === 'frames') { for (const t of a.split(',')) fs.writeFileSync(`${b}_${t}.jpg`, await fr(+t, !!process.env.GUIA)); }
  else { const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', c]); const T0 = Date.now(), i0 = Math.round(a * 30), i1 = Math.round(b * 30);
    for (let i = i0; i < i1; i++) { if (!ff.stdin.write(await fr(i / 30))) await new Promise(r => ff.stdin.once('drain', r)); if ((i - i0) % 90 === 0) console.log(i - i0, '/', i1 - i0, ((Date.now() - T0) / 1000 / (i - i0 + 1)).toFixed(2), 's/frame'); } ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
  await br.close(); srv.close(); console.log('ok'); });
