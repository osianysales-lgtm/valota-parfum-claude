// tira fundo branco das fotos de nota: flood-fill do branco ligado à borda + borda suave + tira o branco da franja
const sharp = require(process.cwd() + '/node_modules/sharp');
const [,, src, dst, modo, fade] = process.argv;
(async () => {
  const { data, info } = await sharp(src).resize(640, 640, { fit: 'inside' }).removeAlpha().raw().toBuffer({ resolveWithObject: true });
  const W = info.width, H = info.height, N = W * H;
  const d = new Float32Array(N);
  for (let i = 0; i < N; i++) d[i] = 255 - Math.min(data[3 * i], data[3 * i + 1], data[3 * i + 2]);
  const a = new Float32Array(N);
  if (modo === 'escuro') { for (let i = 0; i < N; i++) a[i] = Math.min(1, Math.max(0, (d[i] - 10) / 90)); }
  else {
    const LIM = 28, bg = new Uint8Array(N), q = [];
    for (let x = 0; x < W; x++) { q.push(x, (H - 1) * W + x) } for (let y = 0; y < H; y++) { q.push(y * W, y * W + W - 1) }
    while (q.length) { const i = q.pop(); if (bg[i] || d[i] > LIM) continue; bg[i] = 1; const x = i % W, y = (i / W) | 0;
      if (x > 0) q.push(i - 1); if (x < W - 1) q.push(i + 1); if (y > 0) q.push(i - W); if (y < H - 1) q.push(i + W) }
    if (modo === 'buracos') { // ilhas brancas internas grandes também viram fundo
      const vis = new Uint8Array(N);
      for (let s0 = 0; s0 < N; s0++) { if (bg[s0] || vis[s0] || d[s0] > LIM) continue; const comp = [], st = [s0]; vis[s0] = 1;
        while (st.length) { const i = st.pop(); comp.push(i); const x = i % W, y = (i / W) | 0;
          for (const j of [x > 0 ? i - 1 : -1, x < W - 1 ? i + 1 : -1, y > 0 ? i - W : -1, y < H - 1 ? i + W : -1]) if (j >= 0 && !vis[j] && !bg[j] && d[j] <= LIM) { vis[j] = 1; st.push(j) } }
        if (comp.length > 60) for (const i of comp) bg[i] = 1 } }
    for (let i = 0; i < N; i++) a[i] = bg[i] ? 0 : 1;
    // borda suave: perto do fundo, alpha segue a "não-brancura"
    for (let i = 0; i < N; i++) if (!bg[i]) { const x = i % W, y = (i / W) | 0; let viz = 0;
      for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) { const xx = x + dx, yy = y + dy; if (xx >= 0 && yy >= 0 && xx < W && yy < H && bg[yy * W + xx]) viz = 1 }
      if (viz) a[i] = Math.min(1, Math.max(0, (d[i] - 6) / 70)) }
  }
  // borda da foto: some suave (foto que encosta na borda não fica com corte reto)
  if (fade) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const ex = (x - W / 2) / (W / 2), ey = (y - H / 2) / (H / 2), r = Math.sqrt(ex * ex + ey * ey);
    const k = Math.min(1, Math.max(0, (1.1 - r) / 0.28)); a[y * W + x] *= k * k * (3 - 2 * k) }
  const out = Buffer.alloc(N * 4);
  for (let i = 0; i < N; i++) { const al = a[i];
    for (let c = 0; c < 3; c++) { let v = data[3 * i + c]; if (al > 0.02 && al < 1) v = (v - (1 - al) * 255) / al; out[4 * i + c] = Math.max(0, Math.min(255, Math.round(v))) }
    out[4 * i + 3] = Math.round(al * 255) }
  await sharp(out, { raw: { width: W, height: H, channels: 4 } }).trim({ threshold: 0 }).png().toFile(dst);
})();
