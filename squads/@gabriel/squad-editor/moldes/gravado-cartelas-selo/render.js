// v100 — renderiza a camada (overlay.html, fundo transparente) e compõe sobre base.mp4
// Prévia:  node render.js previa 0.5 55 105 118 147 178   → qd/previa_<t>.jpg
// Final:   node render.js final "<saida.mp4>"
const path = require('path'), fs = require('fs'), { spawn, spawnSync } = require('child_process');
const ROOT = path.resolve(__dirname, '../..');
const puppeteer = require(path.join(ROOT, 'node_modules/puppeteer'));
const AMB = JSON.parse(fs.readFileSync(path.join(ROOT, '.ambiente.json')));
const FF = 'ffmpeg', FPS = 30;
const TL = JSON.parse(fs.readFileSync(path.join(__dirname, 'timeline.json')));
const SFX = path.join(ROOT, 'biblioteca_audio/efeitos/carimbo.mp3');

(async () => {
  const [modo, ...args] = process.argv.slice(2);
  const browser = await puppeteer.launch({ executablePath: AMB.navegador, headless: 'new', args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'overlay.html'));
  await page.evaluate(tl => window.setTL(tl), TL);
  await page.evaluate(() => Promise.all(['700 56px Mont', '800 56px Mont', '500 44px Mont', '600 22px Mont', '31px Anton', '800 19px Figtree', '700 34px Bodoni', 'italic 300 25px Mont', '300 46px Mont'].map(f => document.fonts.load(f))));
  await page.evaluate(() => Promise.all(['bergamota','gengibre','salvia','framboesa','rooibos','camurca','nozmoscada','cedro','cashmeran','madeiraambar'].map(n => { const i = new Image(); i.src = 'notas/' + n + '.jpg'; window.__pre = (window.__pre || []).concat(i); return i.decode(); })));
  const client = await page.target().createCDPSession();
  await client.send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
  const shot = async () => Buffer.from((await client.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true })).data, 'base64');

  if (modo === 'previa') {
    for (const t of args.map(Number)) {
      await page.evaluate(t => window.render(t), t);
      const png = path.join(__dirname, `qd/_ov.png`);
      fs.writeFileSync(png, await shot());
      spawnSync(FF, ['-v', 'error', '-y', '-ss', String(t), '-i', path.join(__dirname, 'base.mp4'), '-i', png, '-filter_complex', '[0:v][1:v]overlay,scale=540:-2', '-frames:v', '1', path.join(__dirname, `qd/previa_${t}.jpg`)]);
    }
    await browser.close(); return;
  }

  const out = args[0];
  const N = Math.round(TL.fim * FPS);
  const selos = TL.ev.filter(e => e.tipo === 'selo' && e.som);
  const ins = ['-y', '-v', 'error', '-stats', '-i', path.join(__dirname, 'base.mp4'), '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-'];
  selos.forEach(() => ins.push('-i', SFX));
  let fc = '[0:v][1:v]overlay=format=auto:eof_action=pass,format=yuv420p[v]';
  const mix = ['[0:a]'];
  selos.forEach((e, k) => { const ms = Math.round(e.s * 1000); fc += `;[${k + 2}:a]volume=0.32,adelay=${ms}|${ms}[s${k}]`; mix.push(`[s${k}]`); });
  fc += `;${mix.join('')}amix=inputs=${mix.length}:duration=first:dropout_transition=0,volume=${mix.length}[a]`;
  const enc = spawn(FF, [...ins, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high', '-r', String(FPS),
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => enc.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  let prevKey = null, prevBuf = null, caps = 0;
  for (let i = 0; i < N; i++) {
    const key = await page.evaluate(t => window.render(t), i / FPS);
    if (key !== prevKey) { prevBuf = await shot(); prevKey = key; caps++; }
    if (!enc.stdin.write(prevBuf)) await new Promise(r => enc.stdin.once('drain', r));
  }
  enc.stdin.end();
  await done; await browser.close();
  console.log(`quadros ${N} · capturas ${caps}`);
})().catch(e => { console.error(e); process.exit(1); });
