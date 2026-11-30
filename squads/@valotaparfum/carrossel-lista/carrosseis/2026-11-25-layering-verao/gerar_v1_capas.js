// Carrossel "DRINKS DE VERÃO" · layering pro calor · 25/11/2026
// Conceito novo (regra 24/11: capa nunca igual às anteriores): BAR DE LAYERING = cardápio de drinks.
// Cada combinação de 2 perfumes vira um drink: receita (1º o fresco, 2º o que segura) + sabor + frase leiga.
// Fundo PETRÓLEO (último post do feed em 25/11 = "Presente de Natal" creme). Só Montserrat.
// node gerar.js            → saida/01..07.png (1080x1440)
// node gerar.js capas      → saida/capa-A.png, capa-B.png, capa-C.png (3 opções lado a lado pra ela escolher)
const puppeteer = require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/puppeteer');
const fs = require('fs'), path = require('path');
const A = __dirname;
const b64 = (f) => 'data:image/png;base64,' + fs.readFileSync(path.resolve(A, f)).toString('base64');
const dims = f => { const b = fs.readFileSync(path.resolve(A, f)); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; };
const FONTE = b64('../../../carrossel-tweet/fonts/Montserrat-VariableFont_wght.ttf').replace('image/png', 'font/ttf');
const AVATAR = b64('../../../carrossel-tweet/avatar.png');

const PET = '#0F2E33', NOITE = '#0A1F23', LUZ = '#1A4A52', CREME = '#F2E8D8', AMBAR = '#D49A4E', AMARELO = '#FFC93C';
const FAM = { bergamota: '#B8BC5C', menta: '#7DBFB3', rosa: '#E6AEB9', ambar: AMBAR, algodao: '#DCD6E2', pimenta: '#9C452A', cedro: '#6B4430' };

// ---------- frascos (José confere antes de mandar) ----------
const F = {};
for (const n of ['9am', 'mil', 'fak', 'man', 'yt', 'may', 'cdnw']) F[n] = { src: b64('frascos/' + n + '.png'), ...dims('frascos/' + n + '.png') };
const ING = {};
for (const n of ['limao', 'menta', 'framboesa', 'coco', 'maca', 'lavanda', 'laranja', 'manga', 'lichia', 'rosa'])
  if (fs.existsSync(path.join(A, 'ing', n + '.png'))) ING[n] = { src: b64('ing/' + n + '.png'), ...dims('ing/' + n + '.png') };

const frasco = (n, h, cx, base, rot = 0, z = 3) => {
  const p = F[n], w = Math.round(h * p.w / p.h);
  return `<div class="abs" style="left:${cx - w / 2}px;top:${base - h}px;width:${w}px;height:${h}px;z-index:${z};transform:rotate(${rot}deg);transform-origin:50% 100%">
    <div class="abs" style="left:8%;right:8%;bottom:-18px;height:36px;border-radius:50%;background:rgba(0,0,0,.55);filter:blur(14px)"></div>
    <img class="abs" src="${p.src}" style="inset:0;width:100%;height:100%;filter:drop-shadow(0 22px 26px rgba(0,0,0,.5))"></div>`;
};
const ing = (n, w, x, y, rot = 0, z = 4, op = 1) => ING[n] ? `<img class="abs" src="${ING[n].src}" style="left:${x}px;top:${y}px;width:${w}px;z-index:${z};opacity:${op};transform:rotate(${rot}deg);filter:drop-shadow(0 14px 16px rgba(0,0,0,.45))">` : '';

// ---------- base visual ----------
const CSS = `
@font-face{font-family:M;src:url(${FONTE}) format('truetype');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;overflow:hidden;position:relative;background:${PET};font-family:M,sans-serif;color:${CREME}}
.abs{position:absolute}
.kick{font-weight:600;font-size:30px;letter-spacing:9px;color:${AMBAR};text-transform:uppercase}
.chip{display:inline-flex;align-items:center;gap:12px;padding:12px 26px 12px 18px;border-radius:40px;font-weight:700;font-size:30px;color:${NOITE}}
.chip i{display:block;width:20px;height:20px;border-radius:50%;background:${NOITE};opacity:.35}
`;
const fundo = (sol = true) => `
<div class="abs" style="inset:0;background:radial-gradient(ellipse 900px 1000px at 50% 48%, ${LUZ} 0%, ${PET} 55%, ${NOITE} 100%)"></div>
${sol ? `<div class="abs" style="inset:0;background:radial-gradient(circle 520px at 96% 4%, rgba(255,201,60,.30) 0%, rgba(212,154,78,.12) 40%, rgba(212,154,78,0) 75%)"></div>` : ''}
<svg class="abs" width="1080" height="1440" style="inset:0;opacity:.13">
  ${[0, 1, 2, 3].map(k => `<path d="M-20 ${1250 + k * 34} q 67.5 -22 135 0 t 135 0 t 135 0 t 135 0 t 135 0 t 135 0 t 135 0 t 135 0 t 135 0" fill="none" stroke="${FAM.menta}" stroke-width="3"/>`).join('')}
</svg>
<svg class="abs" width="1080" height="1440" style="inset:0;opacity:.07;mix-blend-mode:screen"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1080" height="1440" filter="url(#g)"/></svg>`;
// moldura de cardápio (filete duplo âmbar)
const moldura = `<div class="abs" style="inset:38px;border:2.5px solid ${AMBAR};border-radius:28px;opacity:.9;z-index:1"></div>
<div class="abs" style="inset:52px;border:1px solid rgba(212,154,78,.45);border-radius:18px;z-index:1"></div>`;
const assina = (y = 1342) => `<div class="abs" style="left:0;right:0;top:${y}px;display:flex;align-items:center;justify-content:center;gap:24px;z-index:6;font-size:32px;letter-spacing:.5px;color:${CREME}">
  <i style="display:block;width:90px;height:2px;background:linear-gradient(90deg,rgba(212,154,78,0),${AMBAR})"></i><b style="font-weight:800">@valota<span style="font-weight:400">parfum</span></b><i style="display:block;width:90px;height:2px;background:linear-gradient(90deg,${AMBAR},rgba(212,154,78,0))"></i></div>`;
const doc = corpo => `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${corpo}</body></html>`;

// ---------- conteúdo ----------
const DRINKS = [
  { nome: 'Mergulho<br>de manhã', curto: 'Mergulho de manhã',
    a: { f: '9am', h: 600, nome: '9am Dive', casa: 'Afnan', lembra: null },
    b: { f: 'mil', h: 540, nome: 'Club de Nuit Milestone', casa: 'Armaf', lembra: 'Millésime Impérial', lcasa: 'Creed' },
    ings: [['limao', 230, 70, 860, -14], ['menta', 250, 790, 840, 12], ['framboesa', 170, 840, 1000, 0]],
    sabor: [['limão', 'bergamota'], ['hortelã', 'menta'], ['frutas vermelhas', 'rosa'], ['mar', 'algodao']],
    frase: 'Cheiro de quem deu um mergulho cedinho e passou o <b>dia inteiro fresquinho</b>.' },
  { nome: 'Noite<br>quente', curto: 'Noite quente',
    a: { f: 'fak', h: 540, nome: 'Fakhar Black', casa: 'Lattafa', lembra: 'Y EDP', lcasa: 'YSL' },
    b: { f: 'man', h: 470, nome: 'Odyssey Mandarin Sky', casa: 'Armaf', lembra: 'Scandal Pour Homme', lcasa: 'Jean Paul Gaultier' },
    ings: [['maca', 210, 60, 880, -10], ['lavanda', 190, 70, 700, -22, 2], ['laranja', 230, 800, 880, 8]],
    sabor: [['maçã', 'pimenta'], ['lavanda', 'algodao'], ['tangerina', 'ambar'], ['caramelo', 'cedro']],
    frase: 'A maçã com lavanda corta o docinho da tangerina, então fica <b>gostoso na noite de calor</b> sem enjoar.' },
  { nome: 'Drink<br>de praia', curto: 'Drink de praia',
    a: { f: '9am', h: 600, nome: '9am Dive', casa: 'Afnan', lembra: null },
    b: { f: 'yt', h: 590, nome: 'Yara Tous', casa: 'Lattafa', lembra: null },
    ings: [['limao', 210, 60, 900, -12], ['menta', 220, 70, 700, -18, 2], ['manga', 170, 820, 820, 10], ['coco', 260, 760, 1000, 0]],
    sabor: [['limão', 'bergamota'], ['hortelã', 'menta'], ['manga', 'ambar'], ['coco', 'algodao']],
    frase: 'Limão e hortelã por cima de manga e coco, <b>igual drink gelado de quiosque</b>.' },
  { nome: 'Rosé<br>gelado', curto: 'Rosé gelado',
    a: { f: 'may', h: 600, nome: 'Mayar', casa: 'Lattafa', lembra: 'Angel Nova', lcasa: 'Mugler' },
    b: { f: 'cdnw', h: 560, nome: 'Club de Nuit Woman', casa: 'Armaf', lembra: 'Coco Mademoiselle', lcasa: 'Chanel' },
    ings: [['lichia', 170, 70, 920, -10], ['framboesa', 150, 120, 1040, 8], ['rosa', 210, 800, 860, 12], ['laranja', 170, 850, 1020, 0]],
    sabor: [['lichia', 'rosa'], ['framboesa', 'pimenta'], ['laranja', 'ambar'], ['rosa', 'rosa']],
    frase: 'A lichia e a framboesa deixam o clássico chique <b>mais leve pro calor</b>.' },
];

// selo da ordem: 1º O FRESCO (menta) · 2º O QUE SEGURA (âmbar)
const rotulo = (p, ordem, cx) => `<div class="abs" style="left:${cx - 240}px;width:480px;top:1040px;text-align:center;z-index:6">
  <div style="display:inline-block;border-radius:30px;padding:9px 22px;background:${ordem === 1 ? FAM.menta : AMBAR};color:${NOITE};font-weight:800;font-size:28px;letter-spacing:1px">${ordem}º · ${ordem === 1 ? 'O FRESCO' : 'O QUE SEGURA'}</div>
  <div style="font-weight:800;font-size:38px;line-height:1.08;margin-top:14px">${p.nome}</div>
  <div style="font-weight:500;font-size:28px;opacity:.85;margin-top:4px">${p.casa}</div>
  ${p.lembra ? `<div style="display:inline-block;margin-top:12px;background:${CREME};color:${NOITE};border-radius:12px;padding:7px 18px;font-size:28px;font-weight:500;white-space:nowrap">lembra o <b style="font-weight:800">${p.lembra}</b></div>` : ''}
</div>`;

const slideDrink = (d, i) => doc(`${fundo()}${moldura}
  <div class="abs kick" style="left:96px;top:104px;z-index:6">Bar de layering · Nº ${i + 1}</div>
  <div class="abs" style="left:92px;top:152px;width:560px;font-weight:900;font-size:104px;line-height:.95;letter-spacing:-3px;z-index:6">${d.nome}</div>
  <div class="abs" style="left:640px;right:96px;top:156px;z-index:6;font-size:32px;line-height:1.3;font-weight:400">${d.frase}</div>
  <div class="abs" style="left:0;right:0;top:404px;z-index:6;text-align:center;font-size:30px;font-weight:600;white-space:nowrap">
    <span class="kick" style="font-size:26px;letter-spacing:6px;margin-right:10px">Sabor</span>
    ${d.sabor.map(([t, c]) => `<span style="color:${FAM[c]};font-size:26px;vertical-align:3px">●</span> ${t}`).join('&nbsp;&nbsp;&nbsp;')}</div>
  ${frasco(d.a.f, Math.round(d.a.h * .88), 320, 1010, -4)}
  ${frasco(d.b.f, Math.round(d.b.h * .88), 760, 1010, 4)}
  <div class="abs" style="left:510px;top:720px;width:62px;height:62px;border-radius:50%;background:${AMARELO};color:${NOITE};font-weight:900;font-size:48px;line-height:60px;text-align:center;z-index:7;box-shadow:0 8px 20px rgba(0,0,0,.4)">+</div>
  ${d.ings.map(([n, w, x, y, r, z]) => { const h = ING[n] ? w * ING[n].h / ING[n].w : 0; return ing(n, w, x, Math.min(y, 1030 - h), r, z); }).join('')}
  ${rotulo(d.a, 1, 305)}${rotulo(d.b, 2, 770)}
  ${assina(1352)}`);

// 02 · CARDÁPIO (índice dos 4 drinks + regra da casa)
const cardapio = () => doc(`${fundo()}${moldura}
  <div class="abs kick" style="left:0;right:0;top:110px;text-align:center;z-index:6">Bar de layering</div>
  <div class="abs" style="left:0;right:0;top:160px;text-align:center;font-weight:900;font-size:112px;letter-spacing:-3px;z-index:6">Cardápio</div>
  <div class="abs" style="left:0;right:0;top:300px;text-align:center;font-weight:400;font-size:34px;z-index:6;opacity:.92">2 perfumes que viram 1 cheiro novo</div>
  <div class="abs" style="left:110px;right:110px;top:400px;z-index:6;display:flex;flex-direction:column;gap:34px">
  ${DRINKS.map((d, i) => `<div style="display:flex;align-items:center;gap:30px">
      <div style="display:flex;align-items:flex-end;gap:4px;width:170px;justify-content:center;height:150px">
        <img src="${F[d.a.f].src}" style="height:${d.a.f === 'mil' || d.a.f === 'fak' ? 128 : 146}px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.5))">
        <img src="${F[d.b.f].src}" style="height:${['mil', 'fak', 'man', 'cdnw'].includes(d.b.f) ? 128 : 146}px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.5))"></div>
      <div style="flex:1">
        <div style="display:flex;align-items:baseline;gap:16px"><span style="font-weight:800;font-size:28px;color:${AMBAR}">Nº ${i + 1}</span>
          <span style="font-weight:900;font-size:46px;letter-spacing:-1px">${d.curto}</span>
          <span style="flex:1;border-bottom:3px dotted rgba(212,154,78,.6);transform:translateY(-10px)"></span></div>
        <div style="font-size:30px;font-weight:500;opacity:.9;margin-top:6px">${d.a.nome} <b style="color:${AMARELO}">+</b> ${d.b.nome}</div>
      </div></div>`).join('')}
  </div>
  <div class="abs" style="left:110px;right:110px;top:1150px;z-index:6;background:${CREME};color:${NOITE};border-radius:22px;padding:26px 36px;text-align:center">
    <div style="font-weight:800;font-size:26px;letter-spacing:6px;color:${FAM.pimenta}">REGRA DA CASA</div>
    <div style="font-weight:700;font-size:38px;line-height:1.2;margin-top:8px">Primeiro o mais fresco,<br>depois o que segura</div></div>
  ${assina(1352)}`);

// 07 · SEGUIR (todo carrossel dela fecha com lâmina de seguir; sem número de seguidores)
const seguir = () => {
  const fr = (n, h, cx) => { const p = F[n]; const w = Math.round(h * p.w / p.h); return `<img class="abs" src="${p.src}" style="height:${h}px;left:${cx - w / 2}px;top:${1300 - h}px;z-index:5;filter:drop-shadow(0 12px 14px rgba(0,0,0,.55))">`; };
  return doc(`${fundo()}${moldura}
  <div class="abs kick" style="left:0;right:0;top:110px;text-align:center;z-index:6">A saideira</div>
  <div class="abs" style="left:0;right:0;top:160px;text-align:center;font-weight:900;font-size:96px;line-height:1;letter-spacing:-2px;z-index:6">Segue a<br>Valota Parfum</div>
  <div class="abs" style="left:0;right:0;top:372px;text-align:center;font-weight:400;font-size:38px;z-index:6">pra mais dicas e achados de perfumaria</div>
  <div class="abs" style="left:0;right:0;top:470px;display:flex;flex-direction:column;align-items:center;z-index:6">
    <div style="position:relative;width:230px;height:230px">
      <div style="width:230px;height:230px;border-radius:50%;background:url(${AVATAR}) center 30%/cover;border:5px solid ${CREME};box-shadow:0 14px 36px rgba(0,0,0,.55)"></div>
      <div style="position:absolute;left:50%;bottom:-28px;transform:translateX(-50%);width:64px;height:64px;border-radius:50%;background:${AMBAR};border:5px solid ${CREME};display:flex;align-items:center;justify-content:center">
        <svg width="28" height="28" viewBox="0 0 30 30" stroke="${NOITE}" stroke-width="5.5" stroke-linecap="round"><path d="M15 3v24M3 15h24"/></svg></div></div>
    <div style="margin-top:50px;font-size:46px;font-weight:800">@valotaparfum</div>
    <div style="margin-top:22px;background:${AMBAR};color:${NOITE};font-size:40px;font-weight:800;padding:16px 110px;border-radius:14px;box-shadow:0 10px 26px rgba(0,0,0,.45)">Seguir</div></div>
  ${fr('9am', 250, 170)}${fr('mil', 215, 300)}${fr('fak', 225, 425)}${fr('man', 195, 560)}${fr('yt', 245, 680)}${fr('may', 255, 800)}${fr('cdnw', 225, 920)}
  ${assina(1352)}`);
};

// ---------- 3 CAPAS (mostrar lado a lado; ela escolhe) ----------
const TIT = 'DRINKS<br>DE VERÃO', SUB = 'perfumes pra misturar no calor';
// A · CARDÁPIO: moldura de menu, título central, fileira de frascos no balcão com frutas
const capaA = () => doc(`${fundo()}${moldura}
  <div class="abs kick" style="left:0;right:0;top:118px;text-align:center;z-index:6">Bar de layering · Valota Parfum</div>
  <div class="abs" style="left:0;right:0;top:175px;text-align:center;font-weight:900;font-size:158px;line-height:.92;letter-spacing:-5px;z-index:6">DRINKS<br><span style="color:${AMARELO}">DE VERÃO</span></div>
  <div class="abs" style="left:0;right:0;top:500px;display:flex;align-items:center;justify-content:center;gap:26px;z-index:6">
    <i style="display:block;width:110px;height:2px;background:linear-gradient(90deg,rgba(212,154,78,0),${AMBAR})"></i>
    <span style="font-weight:400;font-size:44px">${SUB}</span>
    <i style="display:block;width:110px;height:2px;background:linear-gradient(90deg,${AMBAR},rgba(212,154,78,0))"></i></div>
  ${frasco('9am', 520, 250, 1220, -6)}${frasco('yt', 540, 560, 1240, 0, 4)}${frasco('mil', 470, 840, 1220, 6)}
  ${ing('limao', 230, 40, 1080, -14, 5)}${ing('menta', 240, 120, 940, -20, 2)}${ing('coco', 270, 760, 1130, 6, 5)}${ing('manga', 160, 900, 980, 14, 2)}
  ${assina(1352)}`);
// B · BRINDE: dois frascos inclinados se tocando (tim-tim), título editorial no topo, lockup fino
const capaB = () => doc(`${fundo()}
  <div class="abs" style="left:0;right:0;top:120px;display:flex;align-items:center;justify-content:center;gap:28px;z-index:6">
    <i style="display:block;width:150px;height:2px;background:linear-gradient(90deg,rgba(212,154,78,0),${AMBAR})"></i>
    <span style="font-weight:300;font-size:46px;letter-spacing:22px;margin-right:-22px">LAYERING</span>
    <i style="display:block;width:150px;height:2px;background:linear-gradient(90deg,${AMBAR},rgba(212,154,78,0))"></i></div>
  <div class="abs" style="left:0;right:0;top:196px;text-align:center;font-weight:900;font-size:150px;line-height:.92;letter-spacing:-5px;z-index:6">${TIT}</div>
  <div class="abs" style="left:0;right:0;top:500px;text-align:center;font-weight:500;font-size:44px;z-index:6">${SUB}</div>
  <div class="abs" style="left:540px;top:640px;width:0;height:0;z-index:2;box-shadow:0 0 220px 120px rgba(255,201,60,.28)"></div>
  <svg class="abs" width="200" height="140" style="left:440px;top:560px;z-index:6" viewBox="0 0 200 140" stroke="${AMARELO}" stroke-width="7" stroke-linecap="round" fill="none">
    <path d="M100 18v34M52 34l20 26M148 34l-20 26M24 80l32 6M176 80l-32 6"/></svg>
  ${frasco('9am', 620, 300, 1290, 9, 3)}${frasco('yt', 600, 790, 1290, -9, 4)}
  ${ing('limao', 240, 30, 1100, -12, 5)}${ing('menta', 260, 50, 960, -24, 2)}${ing('coco', 280, 780, 1110, 6, 5)}
  ${assina(1352)}`);
// C · LETREIRO NEON de bar de praia: título em neon menta/amarelo + frascos no balcão com reflexo
const neon = (t, c, sz) => `<span style="color:#fff;font-weight:800;font-size:${sz}px;letter-spacing:-1px;text-shadow:0 0 6px ${c},0 0 18px ${c},0 0 42px ${c},0 0 80px ${c}">${t}</span>`;
const capaC = () => doc(`${fundo(false)}
  <div class="abs" style="inset:0;background:linear-gradient(180deg,${NOITE} 0%,rgba(10,31,35,0) 55%)"></div>
  <div class="abs" style="left:90px;right:90px;top:110px;height:470px;border:5px solid ${FAM.menta};border-radius:40px;z-index:5;box-shadow:0 0 18px ${FAM.menta},inset 0 0 18px ${FAM.menta},0 0 60px rgba(125,191,179,.5)"></div>
  <div class="abs" style="left:0;right:0;top:150px;text-align:center;z-index:6;line-height:1">
    <div class="kick" style="color:${FAM.menta};font-size:30px">aberto no calor</div>
    <div style="margin-top:22px">${neon('DRINKS', AMARELO, 150)}</div>
    <div style="margin-top:4px">${neon('DE VERÃO', AMARELO, 120)}</div></div>
  <div class="abs" style="left:0;right:0;top:614px;text-align:center;font-weight:500;font-size:44px;z-index:6">${SUB}</div>
  <div class="abs" style="left:0;right:0;top:1180px;height:6px;background:linear-gradient(90deg,rgba(212,154,78,0),${AMBAR},rgba(212,154,78,0));z-index:2"></div>
  <div class="abs" style="left:0;right:0;top:1186px;bottom:0;background:linear-gradient(180deg,rgba(10,31,35,.2),${NOITE});z-index:2"></div>
  ${frasco('mil', 420, 230, 1186, 0)}${frasco('9am', 470, 430, 1186, 0)}${frasco('yt', 470, 640, 1186, 0)}${frasco('may', 470, 850, 1186, 0)}
  ${ing('limao', 200, 40, 1080, -10, 5)}${ing('coco', 240, 820, 1080, 4, 5)}
  ${assina(1352)}`);

const SLIDES = [capaA, cardapio, ...DRINKS.map((d, i) => () => slideDrink(d, i)), seguir];

(async () => {
  const modo = process.argv[2];
  fs.mkdirSync(path.join(A, 'saida'), { recursive: true });
  const br = await puppeteer.launch({ headless: 'new' });
  const pg = await br.newPage();
  await pg.setViewport({ width: 1080, height: 1440 });
  const jobs = modo === 'capas' ? [['capa-A', capaA], ['capa-B', capaB], ['capa-C', capaC]]
    : (modo ? modo.split(',').map(Number) : SLIDES.map((_, i) => i + 1)).map(n => [String(n).padStart(2, '0'), SLIDES[n - 1]]);
  for (const [nome, fn] of jobs) {
    await pg.setContent(fn(), { waitUntil: 'load' });
    await pg.evaluate(() => document.fonts.ready);
    const out = path.join(A, 'saida', nome + '.png');
    await pg.screenshot({ path: out });
    console.log('ok', out);
  }
  await br.close();
})();
