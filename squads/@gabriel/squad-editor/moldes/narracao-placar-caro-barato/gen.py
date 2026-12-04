# MOLDE NARRAÇÃO "PLACAR CARO × BARATO" · PETRÓLEO (1º uso: v119 "caro × barato pra cada ocasião", 02/12/2026)
# Ref.: reel DfaPRuQuCV_ (talking head, 11 pares caro × barato por ocasião). Pedido: "mais legal, mais criativo, chamativo".
# Visual: petróleo aveludado + faixa dourada + poeira + notas flutuando. Cada par = 1 cena com corte lateral:
#   CARO (esquerda) = foto da grife num card branco + nome + preço que é RISCADO no "vira"
#   selo "VIRA" no meio · BARATO (direita) = frasco recortado no piso com reflexo + nome + preço âmbar (ou "SÓ IMPORTADO")
#   PLACAR "ECONOMIA ACUMULADA R$" embaixo, que rola a cada preço barato (+R$ sobe do placar).
# Título fixo (2 linhas, y 252): "O CARO E O BARATO DO SEU DIA" + pílula da ocasião (ENCONTRO · BALADA · TRABALHO · PRA TUDO).
# CTA do grupo no meio (print marcas/valota-parfum/grupo-whatsapp.png → grupo.png). Fim: placar grande + frascos + carimbo.
# Uso: VEL=1.75 python3 moldes/narracao-placar-caro-barato/gen.py output/vN/
# Precisa na pasta: palavras_1x.json + narracao_175_limpa.wav + roteiro.txt + fontes/ + frascos/*.png (baratos) + caros/*.jpg + notas/*.png + grupo.png
import json, re, unicodedata, os, sys, struct, random
M = os.path.dirname(os.path.abspath(__file__)) + '/'
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75')); SUF = str(int(round(VEL * 100)))
ADI = 0.08
W = json.load(open(P + 'palavras_1x.json'))['palavras']
W = [dict(word=w['word'], start=w['start'] / VEL, end=w['end'] / VEL) for w in W]
ROT = open(P + 'roteiro.txt').read().split()
assert len(ROT) == len(W), (len(ROT), len(W))
for w, r in zip(W, ROT): w['word'] = r
def n(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
NW = [n(w['word']) for w in W]
def I(i, palavra=None):
    if palavra is not None: assert NW[i] == n(palavra), f'índice {i} é "{W[i]["word"]}", não "{palavra}"'
    return round(max(0, W[i]['start'] - ADI), 3)
def png_ar(p):
    with open(p, 'rb') as f: f.read(16); w, h = struct.unpack('>II', f.read(8))
    return round(w / h, 4)
FIM = round(W[-1]['end'], 3); END = round(FIM + 1.8, 3)

# ---------------- pares ----------------
# k, ocasião, caro(img, nome, marca, preço, t nome, t preço), barato(img, nome, marca, preço|None, t nome, t preço), t "vira", carimbo
PARES = [
 dict(k='p1', oc='ENCONTRO', s=I(29, 'No'),
      c=('dior', 'DIOR HOMME PARFUM', 'DIOR', 2272, I(32, 'Dior'), I(35, 'de')), v=I(41, 'vira'),
      b=('obsidian', 'OBSIDIAN', 'RAYHAAN', 215, I(43, 'Obsidian'), I(46, 'por'))),
 dict(k='p2', oc='ENCONTRO', s=I(51, 'e'),
      c=('bal', "BAL D'AFRIQUE", 'BYREDO', 1231, I(53, 'Bal'), I(57, 'de')), v=I(62, 'vira'),
      b=('belgravia', 'BELGRAVIA', 'MAISON ASRAR', 574, I(64, 'Belgravia'), I(68, 'por'))),
 dict(k='p3', oc='ENCONTRO', s=I(73, 'Já'),
      c=('angels', "ANGELS' SHARE", 'KILIAN', 1949, I(75, 'Angels'), I(79, 'de')), v=I(83, 'vira'),
      b=('sotr', 'S*X ON THE ROCKS', 'BIDAYA', 244, I(85, 'On'), I(90, 'por')),
      car=('O NOME JÁ DIZ TUDO', I(95, 'e'))),
 dict(k='p4', oc='BALADA', s=I(109, 'Agora'),
      c=('naxos', 'NAXOS', 'XERJOFF', 1359, I(113, 'Naxos'), I(116, 'de')), v=I(122, 'vira'),
      b=('italia', 'ITALIA', 'RAYHAAN', 399, I(124, 'Italia'), I(127, 'por'))),
 dict(k='p5', oc='BALADA', s=I(130, 'enquanto'),
      c=('ani', 'ANI', 'NISHANE', 1208, I(132, 'Ani'), I(135, 'de')), v=I(140, 'vira'),
      b=('ghost', 'SPECTRE GHOST', 'FRENCH AVENUE', 313, I(142, 'Spectre'), I(147, 'por'))),
 dict(k='p6', oc='BALADA', s=I(152, 'E'),
      c=('br540', 'BACCARAT ROUGE 540', 'MFK · EXTRAIT', 3792, I(154, 'Baccarat'), I(158, 'de')), v=I(164, 'vira'),
      b=('amber', 'AMBER ROUGE', 'ORIENTICA', 484, I(166, 'Amber'), I(170, 'por')),
      car=('SOBRA PRO CAMAROTE', I(175, 'ou'))),
 dict(k='p7', oc='TRABALHO', s=I(222, 'Já'),
      c=('castley', 'CASTLEY', 'PARFUMS DE MARLY', 1900, I(226, 'Castley'), I(231, 'de')), v=I(235, 'tem'),
      b=('onyx', 'ONYX SILVER', 'KHADLAJ', None, I(237, 'Onyx'), I(237, 'Onyx') + 0.7)),
 dict(k='p8', oc='TRABALHO', s=I(241, 'e'),
      c=('lexclusif', "BLEU L'EXCLUSIF", 'CHANEL', 1799, I(243, 'Bleu'), I(247, 'de')), v=I(252, 'tem'),
      b=('capri', 'ITALIA CAPRI', 'RAYHAAN', None, I(254, 'Italia'), I(258, 'só')),
      car=('AINDA NÃO CHEGOU NO BRASIL', I(263, 'quase'))),
 dict(k='p9', oc='TRABALHO', s=I(269, 'Mas'),
      c=('vibrato', 'VIBRATO', 'SOSPIRO', 1521, I(271, 'Vibrato'), I(274, 'de')), v=I(279, 'vira'),
      b=('murade', 'MURADE', 'RASASI', 270, I(281, 'Murade'), I(284, 'por')),
      car=('LANÇAMENTO 2026', I(291, 'lançamento'))),
 dict(k='p10', oc='PRA TUDO', s=I(297, 'E'),
      c=('imagination', 'IMAGINATION', 'LOUIS VUITTON', 3400, I(304, 'Imagination'), I(308, 'de')), v=I(314, 'vira'),
      b=('kobra', 'HAWAS KOBRA', 'RASASI', 205, I(316, 'Hawas'), I(320, 'por'))),
 dict(k='p11', oc='PRA TUDO', s=I(325, 'enquanto'),
      c=('smw', 'SILVER MOUNTAIN WATER', 'CREED', 2346, I(327, 'Silver'), I(332, 'de')), v=I(338, 'vira'),
      b=('sillage', 'CLUB DE NUIT SILLAGE', 'ARMAF', 165, I(340, 'Club'), I(346, 'por'))),
]
S = dict(capa=0, cta=I(182, 'E'), fim=I(353, 'No'))
for p in PARES: S[p['k']] = p['s']
ORD = ['capa', 'p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'cta', 'p7', 'p8', 'p9', 'p10', 'p11', 'fim']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}
for p in PARES:
    if p.get('car'): p['car'] = dict(txt=p['car'][0], t0=p['car'][1])
TOTAL = sum(p['c'][3] - p['b'][3] for p in PARES if p['b'][3])
assert TOTAL == 16209, TOTAL
# pílula da ocasião no título (troca na palavra da ocasião)
OC = [(I(29, 'No'), 'ENCONTRO'), (I(110, 'pra'), 'BALADA'), (S['cta'], ''), (I(222, 'Já'), 'TRABALHO'), (I(298, 'pra'), 'PRA TUDO'), (S['fim'], 'PLACAR FINAL')]
K = dict(ocasiao=I(2, 'ocasião'), carissimo=I(11, 'caríssimo'), arabe=I(18, 'árabe'), fracao=I(22, 'fração'),
         link=I(191, 'link'), grupo=I(198, 'grupo'), orig=I(204, 'árabe'), loja=I(207, 'loja'), preco=I(212, 'preço'), falso=I(215, 'sem'),
         nove=I(357, 'nove'), dezesseis=I(363, 'dezesseis'), ninguem=I(367, 'ninguém'), so=I(376, 'só'))
CHIPS = [('ENCONTRO', I(2, 'ocasião')), ('BALADA', I(2) + 0.25), ('TRABALHO', I(2) + 0.5), ('PRA TUDO', I(2) + 0.75)]

# ---------------- notas do fundo ----------------
NOTAS_CENA = {'capa': ['baunilha', 'rosa', 'bergamota', 'lavanda', 'ambar', 'toranja'],
              'p1': ['lavanda', 'ambar', 'madeira', 'baunilha'], 'p2': ['bergamota', 'rosa', 'jasmim', 'madeira'],
              'p3': ['canela', 'baunilha', 'tonka', 'ambar'], 'p4': ['limao', 'lavanda', 'ambar', 'bergamota'],
              'p5': ['limao', 'baunilha', 'tonka', 'madeira'], 'p6': ['jasmim', 'ambar', 'madeira', 'baunilha'],
              'cta': ['baunilha', 'rosa', 'toranja', 'lavanda'], 'p7': ['lavanda', 'canela', 'baunilha', 'madeira'],
              'p8': ['toranja', 'madeira', 'ambar', 'limao'], 'p9': ['bergamota', 'limao', 'ambar', 'madeira'],
              'p10': ['limao', 'toranja', 'canela', 'ambar'], 'p11': ['bergamota', 'limao', 'madeira', 'ambar'],
              'fim': ['baunilha', 'rosa', 'bergamota', 'lavanda', 'ambar', 'toranja', 'canela', 'jasmim']}
for k, v in NOTAS_CENA.items():
    for x in v: assert os.path.exists(P + f'notas/{x}.png'), 'falta nota ' + x
SLOTS = [(110, 420, 130, 0), (980, 430, 130, 0), (540, 330, 110, 0), (70, 1180, 140, 0), (1010, 1170, 140, 0), (540, 1700, 160, 0),
         (220, 1650, 130, 0), (870, 1660, 130, 0), (60, 760, 220, 1), (1030, 820, 210, 1), (100, 1550, 230, 1), (980, 1520, 230, 1)]
rng = random.Random(119)
NOTAS = []
for k in ORD:
    lst = NOTAS_CENA[k]; off = rng.randrange(len(lst))
    for j, (x, y, s, d) in enumerate(SLOTS):
        NOTAS.append(dict(k=k, img=lst[(j + off) % len(lst)], x=x + rng.randint(-25, 25), y=y + rng.randint(-25, 25),
                          s=round(s * rng.uniform(.88, 1.12)), d=d, r=rng.randint(-25, 25), ph=round(rng.uniform(0, 6.28), 2)))

AR = {f[:-4]: png_ar(P + 'frascos/' + f) for f in os.listdir(P + 'frascos') if f.endswith('.png')}
def jpg_ar(p):
    import subprocess
    o = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', p], capture_output=True, text=True).stdout
    w = int(re.search(r'pixelWidth: (\d+)', o).group(1)); h = int(re.search(r'pixelHeight: (\d+)', o).group(1))
    return round(w / h, 4)
ARC = {f[:-4]: jpg_ar(P + 'caros/' + f) for f in os.listdir(P + 'caros') if f.endswith('.jpg')}
for p in PARES:
    assert p['c'][0] in ARC, 'falta caros/' + p['c'][0] + '.jpg'
    assert p['b'][0] in AR, 'falta frascos/' + p['b'][0] + '.png'

# ---------------- legenda ----------------
NOMES = {'dior', 'homme', 'parfum', 'obsidian', 'rayhaan', 'bal', 'dafrique', 'byredo', 'belgravia', 'maison', 'asrar', 'angels', 'share',
         'kilian', 'on', 'the', 'rocks', 'bidaya', 'naxos', 'xerjoff', 'italia', 'ani', 'nishane', 'spectre', 'ghost', 'french', 'avenue',
         'baccarat', 'rouge', '540', 'extrait', 'amber', 'orientica', 'castley', 'parfums', 'marly', 'onyx', 'silver', 'khadlaj', 'bleu',
         'chanel', 'lexclusif', 'capri', 'vibrato', 'sospiro', 'murade', 'rasasi', 'imagination', 'louis', 'vuitton', 'hawas', 'kobra',
         'mountain', 'water', 'creed', 'club', 'nuit', 'sillage', 'armaf'}
def nome(i):
    if NW[i] == 'de' and i > 0 and NW[i - 1] in ('club', 'parfums', 'bleu'): return True
    if NW[i] in ('on', 'the') and not (i + 2 < len(NW) and 'rocks' in NW[i:i + 3]): return False
    return NW[i] in NOMES
grupos, cur = [], []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    meio_nome = cur and nome(i) and nome(cur[-1]) and len(cand) <= 30
    comeca_nome = cur and nome(i) and not nome(cur[-1]) and len(cand) > 16
    if cur and not meio_nome and (comeca_nome or len(cand) > 24 or re.search(r'[.?!,:]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
CON = {'da', 'do', 'de', 'dos', 'o', 'a', 'no', 'na', 'e', 'com', 'pra', 'pro', 'pros', 'um', 'uma', 'por', 'que', 'em', 'meu', 'das', 'pelo',
       'esses', 'nao', 'mais', 'se', 'te', 'eu', 'esse', 'sem', 'ao', 'os', 'seus', 'sua', 'nas', 'uns', 'nesses', 'seu'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not nome(grupos[k][-1]) and not re.search(r'[.?!,:]$', W[grupos[k][-1]]['word']):
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.6, 3),
        'p': [{'w': re.sub(r'[.,?!:]$', '', W[j]['word']), 'h': nome(j)} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
for l in LEG:
    if len(' '.join(x['w'] for x in l['p'])) > 30: print('  ⚠ legenda longa:', ' '.join(x['w'] for x in l['p']))

# ---------------- efeitos + trilha ----------------
FX = [(0.05, 'vidro_tilintar', .28)] + [(t, 'pop_leve', .22) for _, t in CHIPS] + \
     [(K['carissimo'], 'caixa_registradora', .26), (K['arabe'], 'shine_brilho', .22), (K['fracao'], 'carimbo', .32)]
for p in PARES:
    FX += [(S[p['k']] - 0.05, 'whoosh_rapido', .28), (p['c'][4], 'pop_leve', .24), (p['c'][5], 'click_ui', .2),
           (p['v'], 'riser_curto', .2), (p['v'] + 0.15, 'carimbo', .26), (p['b'][4], 'impact_grave', .24), (p['b'][4] + 0.05, 'shine_brilho', .2)]
    if p['b'][3]: FX += [(p['b'][5], 'caixa_registradora', .26), (p['b'][5] + 0.5, 'ding_acerto', .2)]
    else: FX.append((p['b'][5], 'buzzer_erro', .14))
    if p.get('car'): FX.append((p['car']['t0'], 'carimbo', .32))
FX += [(S['cta'] - 0.05, 'whoosh_rapido', .28), (K['link'], 'ding_notificacao', .3), (K['grupo'], 'pop_leve', .26), (K['orig'], 'pop_leve', .24),
       (K['loja'], 'pop_leve', .24), (K['preco'], 'pop_leve', .24), (K['falso'], 'carimbo', .3),
       (S['fim'] - 0.05, 'whoosh_rapido', .28), (K['dezesseis'], 'caixa_registradora', .3), (K['dezesseis'] + 0.6, 'plim_brilho_magico', .24),
       (K['so'], 'carimbo', .34)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

FILA = [p['b'][0] for p in PARES]
D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, AR=AR, ARC=ARC, PARES=PARES, ORD=ORD, FILA=FILA, OC=OC, CHIPS=CHIPS, TOTAL=TOTAL)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
NARR = f'narracao_{SUF}_limpa.wav' if os.path.exists(P + f'narracao_{SUF}_limpa.wav') else f'narracao_{SUF}.wav'
json.dump({'narracao': {'file': NARR, 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_arabe_luxo.mp3', 'volume': 0.13}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx), '| notas', len(NOTAS), '| narração', NARR)
for k in ORD: print(f'  {k:5s} {S[k]:7.2f} → {FIMC[k]:7.2f}  ({FIMC[k] - S[k]:.2f} s)')
