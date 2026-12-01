// Gera a camada da MÃO (canvas 1080x1920 RGBA) por quadro da linha do tempo, com o frasco vencedor saindo junto.
// Uso: node make_mao.js   (na pasta mao/)  → ../track/%05d.png
const sharp = require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
const fs = require('fs');
const D = JSON.parse(fs.readFileSync('../dados.json'));
const BB = JSON.parse(fs.readFileSync('../../frascos-torneio/bbox.json'));
const FR = '../../frascos-torneio/final/';
const SS = { A: 24.15, C: 54.5, D: 75.1 };
const SH = 0.92, Z = 1.06, CAPX = 565, BASE = 1420, HB = 470;      // mesma geometria do template (passo A)
const CAPY = BASE - HB * Z;
const W = 1080, H = 1920;

async function prepTake(nm) {
  const tk = D.TAKES[nm], dir = 'src' + nm, files = fs.readdirSync(dir).filter(f => f.endsWith('.png')).sort();
  const ox = CAPX - SH * tk.cap[0], oy = CAPY - SH * tk.cap[1];
  const out = [];
  // centroide da pele por quadro
  const frames = [];
  for (const f of files) {
    const { data } = await sharp(`${dir}/${f}`).removeAlpha().raw().toBuffer({ resolveWithObject: true });
    let n = 0, sx = 0, sy = 0, maxY = -1;
    for (let y = 0; y < 1100; y += 2) for (let x = 0; x < W; x += 2) {
      const i = (y * W + x) * 3, r = data[i], g = data[i + 1], b = data[i + 2];
      if (g - Math.max(r, b) < 25 && r > b + 8 && r > 40) { n++; sx += x; sy += y; }
      if (r > 60 && r - g > 10 && g >= b && r - b > 18 && g - Math.max(r, b) < 0) { if (y > maxY) maxY = y; }
    }
    let fx0 = W, fx1 = -1;
    if (maxY > 0) for (let y = Math.max(0, maxY - 150); y <= maxY; y += 2) for (let x = 0; x < W; x += 2) {
      const i = (y * W + x) * 3, r = data[i], g = data[i + 1], b = data[i + 2];
      if (r > 60 && r - g > 10 && g >= b && r - b > 18 && g - Math.max(r, b) < 0) { if (x < fx0) fx0 = x; if (x > fx1) fx1 = x; } }
    frames.push({ f, data, n, maxY, fx0, fx1, cx: n ? sx / n : null, cy: n ? sy / n : null, tc: SS[nm] + (frames.length) / 30 });
  }
  // quadro de referência = início da subida
  let iSobe = frames.findIndex(fr => fr.tc >= tk.sobe); if (iSobe < 0) iSobe = frames.length - 1;
  const ref = frames[iSobe];
  fs.mkdirSync('canvas' + nm, { recursive: true });
  for (let k = 0; k < frames.length; k++) {
    const fr = frames[k], src = fr.data;
    let dxs = 0, dys = 0;
    if (fr.tc >= tk.sobe && fr.n > 200 && ref.n > 200 && fr.fx1 > 0) { dxs = (fr.fx0 + fr.fx1) / 2 - (ref.fx0 + ref.fx1) / 2; dys = fr.maxY - ref.maxY; }
    const bb = [tk.bb[0] - 45 + dxs, tk.bb[1] - 45 + dys, tk.bb[2] + 45 + dxs, tk.bb[3] + 10 + dys];
    // 1) matte: verde absoluto E verde relativo (pele esverdeada pela TV fica; sombra verde-escura sai)
    const HH = 1104, A = new Float32Array(W * HH);
    const capBaixo = tk.cap[1] + 130 + dys;
    for (let y = 0; y < HH; y++) for (let x = 0; x < W; x++) {
      const i = (y * W + x) * 3, r = src[i], g = src[i + 1], b = src[i + 2];
      const mx = Math.max(r, b), gd = g - mx, gn = gd / (g + 1);
      const aAbs = gd < 35 ? 1 : gd > 130 ? 0 : (130 - gd) / 95;
      const aRel = gn < 0.22 ? 1 : gn > 0.50 ? 0 : (0.50 - gn) / 0.28;
      const a = Math.min(aAbs, aRel);
      if (a <= 0.02) continue;
      // abaixo da tampa, na área do frasco, só pele quente (tira vidro, anel prateado e rótulo)
      if (x >= bb[0] && x <= bb[2] && y > capBaixo && y <= bb[3] && !(r > b + 15 && r > 70)) continue;
      // na área do frasco dela, o que não tem tom de pele (tampa azul, preta, prata) sai
      if (x >= bb[0] && x <= bb[2] && y >= bb[1] && y <= bb[3] && !(r > b + 10 && r >= g - 25)) continue;
      A[y * W + x] = a;
    }
    // o frasco dela = região bem escura ligada ao corpo do frasco (tampa preta + vidro), achada por inundação
    {
      const esc = (p) => { const i = p * 3; return Math.max(src[i], src[i + 1], src[i + 2]) < 38 || (src[i + 1] - Math.max(src[i], src[i + 2]) > 6 && src[i + 1] < 120); };
      const vis = new Uint8Array(W * HH), st = [];
      const sx = Math.round((tk.bb[0] + tk.bb[2]) / 2 + dxs);
      for (let yy = Math.round(capBaixo); yy < Math.min(HH - 2, Math.round(capBaixo) + 200); yy += 8) for (let xx = sx - 40; xx <= sx + 40; xx += 8) {
        const p = yy * W + xx; if (xx > 0 && xx < W && yy > 0 && esc(p) && !vis[p]) { vis[p] = 1; st.push(p); } }
      while (st.length) { const p = st.pop(), x = p % W, y = (p / W) | 0;
        if (x < bb[0] - 20 || x > bb[2] + 20 || y < bb[1] - 30) continue;
        for (const q of [p - 1, p + 1, p - W, p + W]) if (q >= 0 && q < W * HH && !vis[q] && esc(q)) { vis[q] = 1; st.push(q); } }
      // tira a região + 2 px em volta (a borda da tampa)
      for (let y = 2; y < HH - 2; y++) for (let x = 2; x < W - 2; x++) { const p = y * W + x; if (!A[p]) continue;
        let k = vis[p]; for (let d = -2; d <= 2 && !k; d++) k = vis[p + d] || vis[p + d * W];
        if (k) { const i = p * 3; if (!(src[i] > src[i + 2] + 15 && src[i] > 70)) A[p] = 0; } }
    }
    // 2) só o que está ligado à mão (maior região): tira o rótulo, reflexos e manchas soltas
    const lab = new Int32Array(W * HH), pilha = new Int32Array(W * HH); let nl = 0, melhor = 0, melhorTam = 0;
    for (let p0 = 0; p0 < W * HH; p0++) {
      if (A[p0] < 0.5 || lab[p0]) continue;
      nl++; let sp = 0, tam = 0; pilha[sp++] = p0; lab[p0] = nl;
      while (sp) { const p = pilha[--sp]; tam++; const x = p % W, y = (p / W) | 0;
        if (x > 0 && !lab[p - 1] && A[p - 1] >= 0.5) { lab[p - 1] = nl; pilha[sp++] = p - 1; }
        if (x < W - 1 && !lab[p + 1] && A[p + 1] >= 0.5) { lab[p + 1] = nl; pilha[sp++] = p + 1; }
        if (y > 0 && !lab[p - W] && A[p - W] >= 0.5) { lab[p - W] = nl; pilha[sp++] = p - W; }
        if (y < HH - 1 && !lab[p + W] && A[p + W] >= 0.5) { lab[p + W] = nl; pilha[sp++] = p + W; } }
      if (tam > melhorTam) { melhorTam = tam; melhor = nl; }
    }
    // mantém a região da mão + a franja suave encostada nela (dilata o rótulo 3 px)
    const keep = new Uint8Array(W * HH);
    if (melhorTam > 1500) for (let p = 0; p < W * HH; p++) if (lab[p] === melhor) keep[p] = 1;
    const keep2 = new Uint8Array(W * HH);
    for (let y = 0; y < HH; y++) for (let x = 0; x < W; x++) { let k = 0;
      for (let dy = -3; dy <= 3 && !k; dy++) for (let dx = -3; dx <= 3; dx++) { const yy = y + dy, xx = x + dx;
        if (yy >= 0 && yy < HH && xx >= 0 && xx < W && keep[yy * W + xx]) { k = 1; break; } }
      keep2[y * W + x] = k; }
    for (let p = 0; p < W * HH; p++) if (!keep2[p]) A[p] = 0;
    // 3) borda: encolhe 1 px (min 3x3) e suaviza (média 3x3) — some o halo verde
    const E = new Float32Array(W * HH), S = new Float32Array(W * HH);
    for (let y = 1; y < HH - 1; y++) for (let x = 1; x < W - 1; x++) { let m = 1;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const v = A[(y + dy) * W + x + dx]; if (v < m) m = v; }
      E[y * W + x] = m; }
    for (let y = 2; y < HH - 2; y++) for (let x = 2; x < W - 2; x++) { let sm = 0;
      for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) sm += E[(y + dy) * W + x + dx];
      S[y * W + x] = Math.min(1, (sm / 25) * 1.08); }
    // a mão entra pelo topo do quadro: mantém a borda de cima cheia (é o corte da câmera)
    for (let x = 0; x < W; x++) S[x] = S[W + x] = S[2 * W + x] = Math.max(S[3 * W + x], 0);
    const M = Buffer.alloc(W * H * 4);
    for (let y = 0; y < HH; y++) for (let x = 0; x < W; x++) {
      const a = S[y * W + x]; if (a < 0.02) continue;
      const i = (y * W + x) * 3, o = (y * W + x) * 4, r = src[i], g = src[i + 1], b = src[i + 2];
      // 4) cor: nas bordas tira a mistura com o verde do fundo; depois tira o verde que a TV jogou na pele
      const R = r, G = g, Bb = b;
      const gg = Math.min(G, 0.5 * (R + Bb) + 4);
      M[o] = Math.min(255, R * 1.0); M[o + 1] = Math.min(255, gg * 0.95); M[o + 2] = Math.min(255, Bb * 0.92); M[o + 3] = Math.round(255 * a);
    }
    const scaled = await sharp(M, { raw: { width: W, height: H, channels: 4 } }).resize(Math.round(W * SH), Math.round(H * SH)).png().toBuffer();
    const left = Math.round(ox), top = Math.round(oy);
    const cw = Math.min(Math.round(W * SH), W - left), chh = Math.min(Math.round(H * SH), H - top);
    const crop = await sharp(scaled).extract({ left: 0, top: 0, width: cw, height: chh }).png().toBuffer();
    await sharp({ create: { width: W, height: H, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0 } } })
      .composite([{ input: crop, left, top }]).png().toFile(`canvas${nm}/${String(k).padStart(3, '0')}.png`);
    out.push({ tc: fr.tc, dx: dxs * SH, dy: dys * SH, temMao: fr.n > 200, maxY: fr.maxY, fx: (fr.fx0 + fr.fx1) / 2 });
  }
  // depois da subida, se o rastreio se perder, continua o movimento (o frasco sai da tela junto com a mão)
  for (let k = 0; k < out.length; k++) {
    const o = out[k];
    if (o.tc < tk.sobe) continue;
    const ok = o.maxY > 90 && k > 0 && (o.dy !== out[k-1].dy || o.tc < tk.sobe + 0.05);
    if (!ok && k >= 2) {
      // mão sumiu: o frasco acelera na direção em que ela ia e some em 3 quadros (não fica voando sozinho)
      const perdido = (out[k-1].perdido || 0) + 1;
      const vy = Math.min(out[k-1].dy - out[k-2].dy, -110), vx = (out[k-1].dx - out[k-2].dx) * (perdido === 1 ? 2.5 : 1);
      o.dx = out[k-1].dx + vx; o.dy = out[k-1].dy + vy; o.perdido = perdido; o.op = Math.max(0, 1 - perdido / 3);
    }
  }
  return out;
}

(async () => {
  const meta = {};
  for (const nm of ['A', 'C', 'D']) { meta[nm] = await prepTake(nm); console.log('take', nm, meta[nm].length); }
  fs.writeFileSync('meta.json', JSON.stringify(meta));
  // frascos vencedores já no tamanho da tela
  fs.mkdirSync('../track', { recursive: true });
  const blank = '../track/vazio.png';
  await sharp({ create: { width: W, height: H, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0 } } }).png().toFile(blank);
  const N = Math.ceil(D.DUR * 30);
  const cacheFr = {};
  async function frascoImg(nome) {
    if (cacheFr[nome]) return cacheFr[nome];
    const b = BB[nome], k = HB * Z / (b[3] - b[1]);
    const img = await sharp(FR + nome + '.png').resize(Math.round(750 * k), Math.round(1000 * k)).png().toBuffer();
    return (cacheFr[nome] = { img, k, b });
  }
  let usados = 0;
  for (let f = 0; f < N; f++) {
    const t = f / 30, nome = `../track/${String(f).padStart(5, '0')}.png`;
    const d = D.duelos.find(d => t >= d.mao_ini && t <= d.sai + 0.05);
    if (!d) { if (!fs.existsSync(nome)) fs.symlinkSync('vazio.png', nome); continue; }
    const tk = D.TAKES[d.take], m = meta[d.take];
    const tc = tk.pega + (t - d.dec);
    let k = Math.round((tc - SS[d.take]) * 30); k = Math.max(0, Math.min(m.length - 1, k));
    const comps = [];
    if (t >= d.sobe) {
      const ven = d.ven === 'L' ? d.esq : d.dir, fi = await frascoImg(ven);
      const left = Math.round(CAPX - ((fi.b[0] + fi.b[2]) / 2) * fi.k + m[k].dx), top = Math.round(CAPY - fi.b[1] * fi.k + m[k].dy);
      // recorta o que sair da tela
      const meta2 = await sharp(fi.img).metadata();
      let l = left, tp = top, ex = { left: 0, top: 0, width: meta2.width, height: meta2.height };
      if (tp < 0) { ex.top = -tp; ex.height += tp; tp = 0; }
      if (l < 0) { ex.left = -l; ex.width += l; l = 0; }
      if (l + ex.width > W) ex.width = W - l;
      if (tp + ex.height > H) ex.height = H - tp;
      const op = m[k].op === undefined ? 1 : m[k].op;
      if (ex.width > 0 && ex.height > 0 && op > 0) {
        let pc = sharp(fi.img).extract(ex);
        if (op < 1) pc = sharp(await pc.png().toBuffer()).ensureAlpha().linear([1, 1, 1, op], [0, 0, 0, 0]);
        comps.push({ input: await pc.png().toBuffer(), left: l, top: tp });
      }
    }
    comps.push({ input: `canvas${d.take}/${String(k).padStart(3, '0')}.png`, left: 0, top: 0 });
    if (fs.existsSync(nome)) fs.unlinkSync(nome);
    await sharp({ create: { width: W, height: H, channels: 4, background: { r: 0, g: 0, b: 0, alpha: 0 } } }).composite(comps).png({ compressionLevel: 3 }).toFile(nome);
    usados++;
  }
  console.log('quadros', N, 'com mão', usados);
})();
