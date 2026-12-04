// Choke: shrinks the alpha by N px (min filter), then softens with a light blur. Fixes a 1px light outline from a white background.
// node encolher.js in.png out.png [N=1] [blur=0.5]
const s = require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async () => {
  const [inp, out, nn = '1', bl = '0.5'] = process.argv.slice(2); const N = +nn;
  const { data, info } = await s(inp).ensureAlpha().raw().toBuffer({ resolveWithObject: true }); const W = info.width, H = info.height;
  let a = new Uint8Array(W * H); for (let i = 0; i < W * H; i++) a[i] = data[i * 4 + 3];
  for (let k = 0; k < N; k++) { const b = new Uint8Array(a); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let m = a[y * W + x];
    for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) { const xx = x + dx, yy = y + dy; m = Math.min(m, (xx < 0 || yy < 0 || xx >= W || yy >= H) ? 0 : a[yy * W + xx]); } b[y * W + x] = m; } a = b; }
  const c = +bl > 0.3 ? await s(Buffer.from(a), { raw: { width: W, height: H, channels: 1 } }).blur(+bl).extractChannel(0).raw().toBuffer() : Buffer.from(a);
  const o = Buffer.from(data); for (let i = 0; i < W * H; i++) o[i * 4 + 3] = Math.min(c[i], data[i * 4 + 3]);
  await s(o, { raw: { width: W, height: H, channels: 4 } }).png().toFile(out); console.log(out);
})();
