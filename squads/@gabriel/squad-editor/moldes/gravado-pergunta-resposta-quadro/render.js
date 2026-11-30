// v107b — vidro de verdade: cada quadro da base.mp4 vira fundo da página e o backdrop-filter desfoca o vídeo atrás dos painéis.
// Prévia:  node render.js previa 0.5 5.6 9 …   → qd/previa_<t>.jpg (540 px)
// Final:   node render.js final "<saida.mp4>"   (extrai quadros para quadros/, compõe no Chrome, junta o áudio da base)
const path = require('path'), fs = require('fs'), { spawn, spawnSync } = require('child_process');
const ROOT = '/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor';
const puppeteer = require(path.join(ROOT, 'node_modules/puppeteer'));
const AMB = JSON.parse(fs.readFileSync(path.join(ROOT, '.ambiente.json')));
const FF = 'ffmpeg', FPS = 30, D = __dirname;
const TL = JSON.parse(fs.readFileSync(path.join(D, 'timeline.json')));
(async () => {
  const [modo, ...args] = process.argv.slice(2);
  const browser = await puppeteer.launch({ executablePath: AMB.navegador, headless: 'new', protocolTimeout: 600000, args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(D, 'overlay.html'));
  await page.evaluate(() => Promise.all(['800 70px Mont', '300 44px Mont', '700 46px Mont', 'italic 500 41px Mont', 'italic 800 41px Mont', '700 15px Mont', 'italic 400 27px Mont'].map(f => document.fonts.load(f))));
  await page.evaluate(tl => window.setTL(tl), TL);
  const cdp = await page.target().createCDPSession();
  const shot = async () => Buffer.from((await cdp.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true })).data, 'base64');
  if (modo === 'previa') {
    fs.mkdirSync(path.join(D, 'qd'), { recursive: true });
    for (const t of args.map(Number)) {
      const jpg = path.join(D, 'qd/_bg.jpg');
      spawnSync(FF, ['-v', 'error', '-y', '-ss', String(t), '-i', path.join(D, 'base.mp4'), '-frames:v', '1', '-q:v', '2', jpg]);
      await page.evaluate(s => window.setBG(s), 'file://' + jpg + '?' + Date.now());
      await page.evaluate(t => window.render(t), t);
      const png = path.join(D, 'qd/_ov.png'); fs.writeFileSync(png, await shot());
      spawnSync(FF, ['-v', 'error', '-y', '-i', png, '-vf', 'scale=540:-2', path.join(D, `qd/previa_${t}.jpg`)]);
    }
    await browser.close(); return;
  }
  const out = args[0];
  const QD = path.join(D, 'quadros');
  const esperado = Math.round(TL.fim * FPS);
  if (!fs.existsSync(QD) || Math.abs(fs.readdirSync(QD).filter(f => f.endsWith('.jpg')).length - esperado) > 2) {
    fs.rmSync(QD, { recursive: true, force: true }); fs.mkdirSync(QD);
    spawnSync(FF, ['-v', 'error', '-i', path.join(D, 'base.mp4'), '-q:v', '2', path.join(QD, 'q%05d.jpg')], { stdio: 'inherit' });
  }
  const tmp = out.replace(/\.mp4$/, '.renderizando.mp4');
  const N = fs.readdirSync(QD).filter(f => f.endsWith('.jpg')).length;
  const enc = spawn(FF, ['-y', '-v', 'error', '-stats', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-', '-i', path.join(D, 'base.mp4'),
    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', String(FPS),
    '-c:a', 'copy', '-shortest', '-movflags', '+faststart', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => enc.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c))));
  for (let i = 0; i < N; i++) {
    await page.evaluate(s => window.setBG(s), 'file://' + path.join(QD, `q${String(i + 1).padStart(5, '0')}.jpg`));
    await page.evaluate(t => window.render(t), i / FPS);
    const buf = await shot();
    if (!enc.stdin.write(buf)) await new Promise(r => enc.stdin.once('drain', r));
  }
  enc.stdin.end(); await done; await browser.close();
  fs.renameSync(tmp, out);
  fs.rmSync(QD, { recursive: true, force: true });
  console.log(`quadros ${N}`);
})().catch(e => { console.error(e); process.exit(1); });
