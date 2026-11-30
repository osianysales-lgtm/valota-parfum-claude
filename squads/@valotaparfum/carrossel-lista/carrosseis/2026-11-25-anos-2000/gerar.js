// Carrossel "O CHEIRO DOS ANOS 2000 · e onde cada um foi parar" · 25/11/2026
// Conceito novo (regra 24/11: capa nunca igual às anteriores): CD GRAVADO DOS ANOS 2000.
// Cada perfume = uma FAIXA (capinha de CD com o frasco no encarte branco + CD-R escrito à mão saindo da capinha).
// O Malbec é a FAIXA BÔNUS (virou top 3 do mundo, Euromonitor 2026 c/ dados de 2025) = gatilho pra ir até o fim.
// Base CREME (o carrossel agendado antes, layering de verão, é petróleo). Montserrat + Caveat Brush só na letra de caneta do CD.
// Frascos = fotos oficiais (Beleza na Web, Natura, Época) em fundo branco, SEM recorte (ficam no encarte branco).
// node gerar.js         → saida/02..10.png (faixas + final)
// node gerar.js capas   → saida/capa-A.png, capa-B.png, capa-C.png (3 opções pra ela escolher; a escolhida vira 01.png)
const puppeteer = require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/puppeteer');
const fs = require('fs'), path = require('path');
const A = __dirname;
const b64 = (f, mime = 'image/png') => `data:${mime};base64,` + fs.readFileSync(path.resolve(A, f)).toString('base64');
const dims = f => { const b = fs.readFileSync(path.resolve(A, f)); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; };
const MONT = b64('../../../carrossel-tweet/fonts/Montserrat-VariableFont_wght.ttf', 'font/ttf');
const MONTI = b64('../../../carrossel-tweet/fonts/Montserrat-Italic-VariableFont_wght.ttf', 'font/ttf');
const CANETA = b64(process.env.HOME + '/Library/Fonts/CaveatBrush-Regular.ttf', 'font/ttf');
const AVATAR = b64('../../../carrossel-tweet/avatar.png');

const PET = '#0F2E33', NOITE = '#0A1F23', LUZ = '#1A4A52', CREME = '#F2E8D8', AMBAR = '#D49A4E', AMARELO = '#FFC93C';
const FAM = { // [fundo, texto] da cartela oficial
  bergamota: ['#B8BC5C', NOITE], menta: ['#7DBFB3', NOITE], rosa: ['#E6AEB9', NOITE], ambar: [AMBAR, NOITE],
  algodao: ['#DCD6E2', NOITE], pimenta: ['#9C452A', CREME], cedro: ['#6B4430', CREME], amarelo: [AMARELO, NOITE], petroleo: [PET, CREME],
};

const F = {};
for (const n of ['hugo', 'kaiak', 'ferrari', '212', 'egeo', 'polo', 'xs', 'malbec'])
  F[n] = { src: b64('frascos/' + n + '-t.png'), ...dims('frascos/' + n + '-t.png') };

// ---------------- conteúdo (fatos conferidos 25/11, fontes na legenda/roteiro) ----------------
const FAIXAS = [
  { n: 'hugo', faixa: '01', ano: '1995', lista: 'Hugo', nome: 'HUGO', marca: 'Hugo Boss', caneta: 'Hugo ★ 95',
    notas: [['maçã verde', 'bergamota'], ['lavanda', 'algodao'], ['pinheiro', 'cedro']],
    usava: 'o primo que voltou de viagem com ele na mala',
    selo: ['VOLTOU', 'REPAGINADO'], cor: 'menta',
    hoje: 'em 2021 ganhou versão nova, o <b>Hugo Man</b>, e o frasco de cantil continua.' },
  { n: 'kaiak', faixa: '02', ano: '1996', lista: 'Kaiak', nome: 'KAIAK', marca: 'Natura', caneta: 'Kaiak!!',
    notas: [['limão', 'bergamota'], ['bergamota', 'bergamota'], ['brisa do mar', 'menta']],
    usava: 'a sala inteira depois da educação física',
    selo: ['AINDA NO', 'TOPO'], cor: 'amarelo',
    hoje: 'virou a linha de perfume <b>mais vendida da Natura</b>.' },
  { n: 'ferrari', faixa: '03', ano: '1999', lista: 'Ferrari Black', nome: 'FERRARI BLACK', marca: 'Ferrari', caneta: 'Ferrari ★',
    notas: [['maçã', 'bergamota'], ['canela', 'pimenta'], ['baunilha', 'ambar']],
    usava: 'quem nunca teve uma Ferrari, mas tinha o perfume',
    selo: ['AINDA', 'À VENDA'], cor: 'amarelo',
    hoje: 'foi o <b>1º perfume da Ferrari</b> e hoje se chama Scuderia Ferrari Black.' },
  { n: '212', faixa: '04', ano: '1999', lista: '212 Men', nome: '212 MEN', marca: 'Carolina Herrera', caneta: '212 (o prata)',
    notas: [['toranja', 'bergamota'], ['gengibre', 'pimenta'], ['sândalo', 'cedro']],
    usava: 'o cara do topete duro de gel',
    selo: ['O FILHO', 'BOMBOU'], cor: 'rosa',
    hoje: 'o original ainda vende, mas quem fez barulho depois foi o <b>212 VIP Men</b>, de 2011.' },
  { n: 'egeo', faixa: '05', ano: '2002', lista: 'Egeo', nome: 'EGEO', marca: 'O Boticário', caneta: 'Egeo · penta!',
    notas: [['lavanda', 'algodao'], ['baunilha', 'ambar'], ['âmbar', 'ambar']],
    usava: 'quem comemorou o penta já cheiroso',
    selo: ['VIROU UMA', 'FAMÍLIA'], cor: 'rosa',
    hoje: 'tem Egeo de <b>chocolate</b>, de <b>cogumelo</b> e muito mais.' },
  { n: 'polo', faixa: '06', ano: '2005', lista: 'Polo Black', nome: 'POLO BLACK', marca: 'Ralph Lauren', caneta: 'Polo Black ♥',
    notas: [['manga', 'ambar'], ['tangerina', 'bergamota'], ['patchouli', 'cedro']],
    usava: 'quem ia pra balada de gola polo levantada',
    selo: ['AINDA NA', 'ATIVA'], cor: 'amarelo',
    hoje: 'mais de 20 anos depois, continua à venda <b>no site da própria marca</b>.' },
  { n: 'xs', faixa: '07', ano: '2005', lista: 'Black XS', nome: 'BLACK XS', marca: 'Paco Rabanne', caneta: 'Black XS ✗✗',
    notas: [['limão', 'bergamota'], ['praliné', 'ambar'], ['canela', 'pimenta']],
    usava: 'o emo que jurava que nem ligava pra perfume',
    selo: ['MUDOU', 'TUDO'], cor: 'pimenta',
    hoje: 'a marca virou só <b>Rabanne</b>, o frasco mudou e os fãs juram que a fórmula também.' },
  { n: 'malbec', faixa: 'BÔNUS', ano: '2004', nome: 'MALBEC', marca: 'O Boticário', caneta: 'Malbec do pai',
    notas: [['madeira', 'cedro'], ['especiarias', 'pimenta'], ['vinho', 'pimenta']],
    usava: 'o pai, o tio, o padrinho e todo noivo da época',
    selo: ['TOP 3', 'DO MUNDO'], cor: 'amarelo', bonus: true,
    hoje: 'em 2025 foi o <b>3º perfume masculino que mais vendeu no mundo</b>.' },
];

// ---------------- CSS base ----------------
const CSS = `
@font-face{font-family:'Montserrat';src:url('${MONT}') format('truetype');font-weight:100 900;font-style:normal}
@font-face{font-family:'Montserrat';src:url('${MONTI}') format('truetype');font-weight:100 900;font-style:italic}
@font-face{font-family:'Caneta';src:url('${CANETA}') format('truetype')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;overflow:hidden;position:relative;background:${CREME};font-family:'Montserrat',sans-serif;color:${NOITE}}
.abs{position:absolute}
.pill{display:inline-flex;align-items:center;gap:14px;padding:12px 26px;border-radius:999px;background:${PET};color:${CREME};font-weight:800;font-size:30px;letter-spacing:5px}
.chip{display:inline-flex;align-items:center;padding:10px 24px;border-radius:999px;font-weight:800;font-size:30px;letter-spacing:.5px}
.rot{font-weight:800;font-size:26px;letter-spacing:5px;color:#9C452A}
`;
// papel creme com grão + vinheta suave
const papel = (fundo = CREME, escuro = false) => `
<div class="abs" style="inset:0;background:${fundo}"></div>
<svg class="abs" width="1080" height="1440" style="inset:0;opacity:${escuro ? .16 : .22};mix-blend-mode:multiply">
 <filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .3  0 0 0 0 .25  0 0 0 .55 0"/></filter>
 <rect width="1080" height="1440" filter="url(#gr)"/></svg>
<div class="abs" style="inset:0;background:radial-gradient(ellipse 900px 1100px at 50% 45%, rgba(0,0,0,0) 55%, rgba(60,40,20,${escuro ? .35 : .16}) 100%)"></div>`;

// CD-R (prata com brilho de arco-íris) com letra de caneta
const cd = (d, x, y, texto, rot = 0, tam = 0, txRot = -8, txPos = { l: 54, t: 22 }) => `
<div class="abs" style="left:${x}px;top:${y}px;width:${d}px;height:${d}px;transform:rotate(${rot}deg);z-index:1">
 <div class="abs" style="inset:0;border-radius:50%;box-shadow:0 26px 40px rgba(40,25,10,.28),0 4px 10px rgba(40,25,10,.2);
   background:
    radial-gradient(circle at 50% 50%, rgba(0,0,0,0) 0 ${d * .085}px, rgba(255,255,255,.0) ${d * .085}px),
    conic-gradient(from 20deg, #e9e9ec, #f7f7f9 8%, #cfd3d8 16%, #f4f1ff 24%, #d9f2ef 30%, #f6f6f6 38%, #c9cdd2 50%, #fbf4e6 58%, #e7f0ff 66%, #f6f6f6 74%, #cfd3d8 86%, #f2ecff 93%, #e9e9ec);"></div>
 <div class="abs" style="inset:0;border-radius:50%;background:radial-gradient(circle at 50% 50%, transparent 0 ${d * .18}px, rgba(255,255,255,.55) ${d * .18}px ${d * .19}px, transparent ${d * .19}px ${d * .47}px, rgba(160,165,172,.6) ${d * .47}px ${d * .5}px)"></div>
 <div class="abs" style="left:${d / 2 - d * .075}px;top:${d / 2 - d * .075}px;width:${d * .15}px;height:${d * .15}px;border-radius:50%;background:${CREME};box-shadow:inset 0 2px 5px rgba(0,0,0,.25)"></div>
 <div class="abs" style="left:${txPos.l}%;top:${txPos.t}%;width:${d * .44}px;transform:rotate(${txRot}deg);font-family:'Caneta';font-size:${tam || d * .1}px;line-height:1;color:#141414;text-align:center">${texto}</div>
</div>`;

// capinha de CD (acrílico) com o frasco no encarte branco
const capinha = (n, s, x, y, z = 3, rot = 0) => {
  const p = F[n]; const area = s * .84; let h = area, w = h * p.w / p.h; if (w > area * .92) { w = area * .92; h = w * p.h / p.w; }
  return `<div class="abs" style="left:${x}px;top:${y}px;width:${s}px;height:${s}px;z-index:${z};transform:rotate(${rot}deg)">
  <div class="abs" style="inset:0;border-radius:8px;box-shadow:0 34px 50px rgba(40,25,10,.30),0 6px 14px rgba(40,25,10,.22)"></div>
  <div class="abs" style="left:${s * .055}px;top:0;right:0;bottom:0;background:#fff;border-radius:0 6px 6px 0"></div>
  <img class="abs" src="${p.src}" style="left:${s * .055 + (s * .945 - w) / 2}px;top:${(s - h) / 2 + s * .015}px;width:${w}px;height:${h}px">
  <div class="abs" style="left:0;top:0;bottom:0;width:${s * .075}px;border-radius:8px 0 0 8px;background:linear-gradient(90deg,#2a2d31,#55595f 45%,#2f3236);"></div>
  <div class="abs" style="left:${s * .075}px;top:0;bottom:0;width:6px;background:linear-gradient(90deg,rgba(0,0,0,.25),rgba(0,0,0,0))"></div>
  <div class="abs" style="inset:0;border-radius:8px;border:2px solid rgba(255,255,255,.65);background:linear-gradient(125deg,rgba(255,255,255,.42) 0%,rgba(255,255,255,.08) 22%,rgba(255,255,255,0) 40%,rgba(255,255,255,0) 72%,rgba(255,255,255,.18) 86%,rgba(255,255,255,0) 100%)"></div>
  </div>`;
};

// selo/adesivo de preço de loja de CD (status de hoje)
const selo = (l1, l2, cor, x, y, rot = 8, w = 360) => {
  const [bg, tx] = FAM[cor];
  const fs = Math.min(60, Math.floor((w - 56) / (Math.max(l1.length, l2.length) * 0.74)));
  return `<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;z-index:6;transform:rotate(${rot}deg);background:${bg};color:${tx};border-radius:22px;padding:22px 26px 24px;
   box-shadow:0 14px 26px rgba(40,25,10,.25);text-align:center">
   <div style="font-weight:800;font-size:26px;letter-spacing:5px;opacity:.85">E HOJE?</div>
   <div style="font-weight:900;font-size:${fs}px;line-height:1.02;margin-top:10px;letter-spacing:-1px;white-space:nowrap">${l1}<br>${l2}</div></div>`;
};

const assina = `<div class="abs" style="right:80px;top:92px;font-weight:700;font-size:28px;letter-spacing:.5px;opacity:.75">@valotaparfum</div>`;

// ---------------- lâmina de faixa ----------------
function faixaHTML(f, i) {
  const notas = f.notas.map(([t, c]) => `<span class="chip" style="background:${FAM[c][0]};color:${FAM[c][1]}">${t}</span>`).join('');
  const pillTxt = f.bonus ? `★ FAIXA BÔNUS` : `FAIXA ${f.faixa}`;
  const pillBg = f.bonus ? `background:${AMARELO};color:${NOITE}` : '';
  return `${papel()}
  ${assina}
  <div class="abs" style="left:80px;top:80px"><span class="pill" style="${pillBg}">${pillTxt}</span></div>
  <div class="abs rot" style="left:84px;top:170px">LANÇADO EM</div>
  <div class="abs" style="left:72px;top:196px;font-weight:900;font-size:200px;line-height:1;letter-spacing:-8px;color:${PET}">${f.ano}</div>
  ${selo(f.selo[0], f.selo[1], f.cor, 640, 150, 7)}
  ${cd(470, 470, 432, f.caneta, 14, 52, -14, { l: 50, t: 18 })}
  ${capinha(f.n, 540, 80, 410)}
  <div class="abs" style="left:80px;right:80px;top:990px">
    <div style="display:flex;align-items:baseline;gap:22px;flex-wrap:wrap">
      <div style="font-weight:900;font-size:${f.nome.length > 10 ? 78 : 92}px;line-height:1;letter-spacing:-2px">${f.nome}</div>
      <div style="font-weight:600;font-size:36px;opacity:.8">${f.marca}</div>
    </div>
    <div style="display:flex;gap:14px;margin-top:24px;align-items:center;flex-wrap:wrap"><span class="rot" style="margin-right:6px">CHEIRO DE</span>${notas}</div>
    <div style="margin-top:28px;font-size:34px;line-height:1.28;font-weight:500"><b style="font-weight:800">Quem usava:</b> ${f.usava}</div>
    <div style="margin-top:14px;font-size:34px;line-height:1.28;font-weight:500"><b style="font-weight:800">Hoje:</b> ${f.hoje.replace(/<b>/g, '<b style="font-weight:800">')}</div>
  </div>`;
}

// ---------------- final (seguir) ----------------
function finalHTML() {
  const ordem = ['hugo', 'kaiak', 'ferrari', '212', 'egeo', 'polo', 'xs', 'malbec'];
  // pilha de capinhas (4 + 4) como a coleção de CDs na estante
  let pilha = '';
  ordem.forEach((n, i) => { const col = i % 4, lin = Math.floor(i / 4); pilha += capinha(n, 200, 92 + col * 232, 900 + lin * 232, 3, (i % 2 ? 2 : -2)); });
  return `${papel()}
  <div class="abs" style="left:80px;right:80px;top:110px;text-align:center">
    <div class="rot" style="color:#9C452A">FIM DO CD</div>
    <div style="font-weight:900;font-size:84px;line-height:1.02;letter-spacing:-2px;margin-top:18px">Manda pra quem<br>usava um desses</div>
    <div style="font-weight:500;font-size:38px;line-height:1.3;margin-top:26px">e segue a <b style="font-weight:800">Valota Parfum</b> pra mais<br>dicas e achados de perfumaria</div>
  </div>
  <div class="abs" style="left:150px;right:150px;top:560px;background:#fff;border-radius:34px;padding:34px 36px;display:flex;align-items:center;gap:28px;box-shadow:0 18px 40px rgba(40,25,10,.16)">
    <div style="width:132px;height:132px;border-radius:50%;padding:6px;background:linear-gradient(135deg,${AMBAR},${AMARELO},#9C452A);flex:none">
      <img src="${AVATAR}" style="width:120px;height:120px;border-radius:50%;object-fit:cover;border:4px solid #fff;display:block"></div>
    <div style="flex:1"><div style="font-weight:800;font-size:38px">valotaparfum</div><div style="font-weight:500;font-size:30px;opacity:.7;margin-top:4px">Valota Parfum</div></div>
    <div style="background:${PET};color:${CREME};font-weight:800;font-size:32px;padding:20px 34px;border-radius:18px">Seguir</div>
  </div>
  ${pilha}`;
}

// ---------------- capas (3 opções) ----------------
function capaA() { // CD gravado à mão
  return `${papel()}
  <div class="abs" style="left:0;right:0;top:96px;text-align:center">
    <div style="font-weight:800;font-size:44px;letter-spacing:16px;color:${PET}">O CHEIRO DOS</div>
    <div style="font-weight:900;font-size:212px;line-height:.92;letter-spacing:-9px;color:${PET};margin-top:8px">ANOS<br>2000</div>
    <div style="font-weight:600;font-size:46px;margin-top:22px">e onde cada um foi parar</div>
  </div>
  ${cd(560, 452, 690, 'PERFUMES<br>ANOS 2000 ★<br><span style="font-size:.7em">não empresta!!</span>', -10, 60, 6, { l: 48, t: 14 })}
  ${capinha('kaiak', 430, 120, 790, 3, -4)}
  ${selo('7 FAIXAS', '+ BÔNUS', 'amarelo', 640, 1170, -6, 330).replace('E HOJE?', 'TEM')}`;
}
function capaB() { // contracapa com tracklist
  const lista = FAIXAS.map(f => `<div style="display:flex;justify-content:space-between;align-items:baseline;padding:14px 0;border-bottom:2px dashed rgba(242,232,216,.25)">
    <span><b style="font-weight:900;color:${AMARELO};display:inline-block;width:${f.bonus ? 170 : 76}px">${f.bonus ? 'BÔNUS' : f.faixa}</b>${f.bonus ? '<span style="letter-spacing:6px">? ? ?</span>' : (f.lista || f.nome)}</span><span style="opacity:.75">${f.bonus ? '????' : f.ano}</span></div>`).join('');
  return `${papel(PET, true)}
  <div class="abs" style="left:80px;right:80px;top:150px;color:${CREME}">
    <div style="font-weight:900;font-size:90px;line-height:1;letter-spacing:-3px;white-space:nowrap">SE VOCÊ LEMBRA<br>DESSES CHEIROS,</div>
    <div style="font-weight:300;font-size:58px;letter-spacing:1px;margin-top:22px">você já passou dos <b style="font-weight:900;color:${AMARELO}">25</b></div>
  </div>
  <div class="abs" style="left:80px;right:80px;top:480px;background:${LUZ};border-radius:16px;padding:30px 46px;color:${CREME};font-size:40px;font-weight:600;box-shadow:0 30px 60px rgba(0,0,0,.35)">
    <div style="display:flex;justify-content:space-between;font-weight:800;font-size:26px;letter-spacing:6px;opacity:.85;margin-bottom:8px"><span>LADO A · PERFUMES</span><span>LANÇAMENTO</span></div>
    ${lista}
  </div>`;
}
function capaC() { // coletânea "só sucesso"
  const ordem = ['hugo', 'kaiak', 'ferrari', '212', 'egeo', 'polo', 'xs'];
  let fila = '';
  const hs = ordem.map((n, i) => 330 + (i % 2) * 36), ws = ordem.map((n, i) => hs[i] * F[n].w / F[n].h);
  const sob = 18, tot = ws.reduce((a, b) => a + b, 0) - sob * (ordem.length - 1), esc = Math.min(1, 860 / tot);
  let x = 540 - tot * esc / 2;
  ordem.forEach((n, i) => { const h = hs[i] * esc, w = ws[i] * esc;
    fila += `<img class="abs" src="${F[n].src}" style="left:${x}px;top:${1170 - h}px;height:${h}px;z-index:${10 - Math.abs(3 - i)};mix-blend-mode:multiply">`; x += w - sob * esc; });
  return `${papel()}
  <div class="abs" style="left:60px;top:60px;right:60px;bottom:60px;background:#fff;border-radius:6px;box-shadow:0 30px 60px rgba(40,25,10,.25)"></div>
  <div class="abs" style="left:60px;top:60px;right:60px;height:430px;background:linear-gradient(160deg,${PET},${LUZ});border-radius:6px 6px 0 0"></div>
  <div class="abs" style="left:110px;right:110px;top:120px;color:${CREME}">
    <div style="font-weight:800;font-size:38px;letter-spacing:12px;color:${AMARELO}">COLETÂNEA</div>
    <div style="font-weight:900;font-size:92px;line-height:.98;letter-spacing:-3px;margin-top:14px">OS PERFUMES<br>DOS ANOS 2000</div>
  </div>
  <div class="abs" style="left:110px;right:110px;top:530px;font-weight:600;font-size:46px;line-height:1.25">e onde cada um foi parar<br><span style="color:#9C452A;font-weight:800">(o bônus virou top 3 do mundo)</span></div>
  ${fila}
  <div class="abs" style="left:110px;right:110px;top:1200px;height:4px;background:${NOITE};opacity:.85"></div>
  <div class="abs" style="left:110px;right:110px;top:1226px;display:flex;justify-content:space-between;font-weight:800;font-size:30px;letter-spacing:4px"><span>7 FAIXAS + BÔNUS</span><span>@valotaparfum</span></div>
  <div class="abs" style="right:120px;top:680px;width:230px;height:230px;border-radius:50%;background:${AMARELO};color:${NOITE};display:flex;align-items:center;justify-content:center;text-align:center;transform:rotate(12deg);font-weight:900;font-size:33px;line-height:1.05;z-index:20;
    clip-path:polygon(50% 0%,61% 12%,76% 6%,80% 21%,95% 24%,90% 39%,100% 50%,90% 61%,95% 76%,80% 79%,76% 94%,61% 88%,50% 100%,39% 88%,24% 94%,20% 79%,5% 76%,10% 61%,0% 50%,10% 39%,5% 24%,20% 21%,24% 6%,39% 12%)">SÓ<br>SUCESSO!</div>`;
}

// ---------------- render ----------------
(async () => {
  const modo = process.argv[2] || 'tudo';
  fs.mkdirSync(path.join(A, 'saida'), { recursive: true });
  const br = await puppeteer.launch({ headless: 'new', args: ['--no-sandbox'] });
  const pg = await br.newPage(); await pg.setViewport({ width: 1080, height: 1440, deviceScaleFactor: 1 });
  const shot = async (html, nome) => {
    await pg.setContent(`<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${html}</body></html>`, { waitUntil: 'load' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(A, 'saida', nome) }); console.log('ok', nome);
  };
  if (modo === 'capas' || modo === 'tudo') { await shot(capaA(), 'capa-A.png'); await shot(capaB(), 'capa-B.png'); await shot(capaC(), 'capa-C.png'); }
  if (modo !== 'capas') {
    for (let i = 0; i < FAIXAS.length; i++) await shot(faixaHTML(FAIXAS[i], i), String(i + 2).padStart(2, '0') + '.png');
    await shot(finalHTML(), '10.png');
  }
  await br.close();
})();
