// v107 — renderiza a camada (overlay.html, fundo transparente) e compõe sobre base.mp4 (o áudio já vem pronto na base)
// Prévia:  node render.js previa 0.5 5 9 …   → qd/previa_<t>.jpg
// Final:   node render.js final "<saida.mp4>"
const path = require('path'), fs = require('fs'), { spawn, spawnSync } = require('child_process');
const ROOT = '/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor';
const puppeteer = require(path.join(ROOT, 'node_modules/puppeteer'));
const AMB = JSON.parse(fs.readFileSync(path.join(ROOT, '.ambiente.json')));
const FF = 'ffmpeg', FPS = 30;
const TL = JSON.parse(fs.readFileSync(path.join(__dirname, 'timeline.json')));
(async () => {
  const [modo, ...args] = process.argv.slice(2);
  const browser = await puppeteer.launch({ executablePath: AMB.navegador, headless: 'new', args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'overlay.html'));
  await page.evaluate(() => Promise.all(['800 66px Mont', '700 46px Mont', 'italic 500 42px Mont', 'italic 800 42px Mont', '600 19px Mont', 'italic 400 27px Mont'].map(f => document.fonts.load(f))));
  await page.evaluate(tl => window.setTL(tl), TL);
  const client = await page.target().createCDPSession();
  await client.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
  const shot = async () => Buffer.from((await client.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true })).data, 'base64');
  if (modo === 'previa') {
    for (const t of args.map(Number)) {
      await page.evaluate(t => window.render(t), t);
      const png = path.join(__dirname, 'qd/_ov.png'); fs.writeFileSync(png, await shot());
      spawnSync(FF, ['-v', 'error', '-y', '-ss', String(t), '-i', path.join(__dirname, 'base.mp4'), '-i', png, '-filter_complex', '[0:v][1:v]overlay,scale=540:-2', '-frames:v', '1', path.join(__dirname, `qd/previa_${t}.jpg`)]);
    }
    await browser.close(); return;
  }
  const out = args[0], N = Math.round(TL.fim * FPS);
  const enc = spawn(FF, ['-y', '-v', 'error', '-stats', '-i', path.join(__dirname, 'base.mp4'), '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-filter_complex', '[0:v][1:v]overlay=format=auto:eof_action=pass,format=yuv420p[v]', '-map', '[v]', '-map', '0:a',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-profile:v', 'high', '-r', String(FPS), '-c:a', 'copy', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => enc.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  let prevKey = null, prevBuf = null, caps = 0;
  for (let i = 0; i < N; i++) {
    const key = await page.evaluate(t => window.render(t), i / FPS);
    if (key !== prevKey) { prevBuf = await shot(); prevKey = key; caps++; }
    if (!enc.stdin.write(prevBuf)) await new Promise(r => enc.stdin.once('drain', r));
  }
  enc.stdin.end(); await done; await browser.close();
  console.log(`quadros ${N} · capturas ${caps}`);
})().catch(e => { console.error(e); process.exit(1); });
