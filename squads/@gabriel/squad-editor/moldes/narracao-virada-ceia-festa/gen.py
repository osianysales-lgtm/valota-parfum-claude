# MOLDE "VIRADA: CEIA OU FESTA" (derivado do COR DA VIRADA) · PETRÓLEO (1º uso: v116 "Você escolheu a cor da roupa da virada", 02/12/2026)
# Derivado do narracao-etiqueta-preco (v114). Cada perfume = uma cor do réveillon (chip "BRANCO = PAZ" no topo, brilho
# da cor no fundo e no piso, fogos na cor), frasco no centro com reflexo, card "LEMBRA O" à esquerda (frasco da grife),
# etiqueta pendurada à direita (frente "QUANTO?" → vira no preço falado), carimbo da piada embaixo. Capa: chamada + 4 bolas
# de cor com "?" (não entrega a lista). CTA do grupo no meio. Fim: 4 frascos com a cor embaixo + "A CULPA FOI DO PERFUME".
# Uso: VEL=1.75 python3 moldes/narracao-cor-da-virada/gen.py output/vN/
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

S = dict(capa=0, ceia=I(25, 'Então'), p1=I(47, 'Por'), p2=I(74, 'Agora'), p3=I(99, 'E'), cta=I(124, 'Aliás'),
         festa=I(157, 'Já'), p4=I(178, 'Então'), p5=I(201, 'Agora'), p6=I(221, 'E'), fim=I(249, 'Então'))
ORD = ['capa', 'ceia', 'p1', 'p2', 'p3', 'cta', 'festa', 'p4', 'p5', 'p6', 'fim']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}
K = dict(sufocar=I(19, 'sufocar'), link=I(133, 'link'), grupo=I(140, 'grupo'), orig=I(146, 'árabe'), loja=I(149, 'loja'),
         preco=I(154, 'preço'), falso=I(151, 'confiança'), gosto=I(256, 'pelo'), assunto=I(264, 'vira'), carnaval=I(268, 'até'),
         lugar=I(252, 'lugar'))

COR = dict(ceia='#F4F1EA', festa='#FFC93C')
SEC = [dict(k='ceia', emo='🏠', txt='CEIA EM CASA', hex=COR['ceia'], pil='tudo fechado + sogra do lado', tp=I(32, 'com'),
            car='PERFUME EDUCADO', tc=I(45, 'ser'), cor='cre'),
       dict(k='festa', emo='🎉', txt='FESTA', hex=COR['festa'], pil='o perfume pode falar alto', tp=I(164, 'aí'),
            car='NINGUÉM RECLAMA', tc=I(175, 'ninguém'), cor='ama')]
def PF(k, oc, gosto, img, nome, marca, preco, tn, lembra, grife, gnome, flip, car):
    return dict(k=k, cor=oc, emo='🏠' if oc == 'ceia' else '🎉', rot='CEIA' if oc == 'ceia' else 'FESTA', ped=gosto, img=img, nome=nome,
                marca=marca, preco=preco, tn=tn, lembra=lembra, grife=grife, gnome=gnome, flip=flip, car=car)
PERF = [
 PF('p1', 'ceia', 'DOCE LEVE', 'white', 'ODYSSEY WHITE EDITION', 'ARMAF', '247', I(55, 'Odyssey'), I(59, 'lembra'), 'swy', 'STRONGER WITH YOU',
    I(68, 'duzentos'), [('SEM PESAR', I(64, 'sem'), 'cre')]),
 PF('p2', 'ceia', 'FRESCO', 'waha', 'KHAMRAH WAHA', 'LATTAFA', '237', I(80, 'Khamrah'), I(86, 'lembra'), 'lebeau', 'LE BEAU LE PARFUM',
    I(94, 'duzentos'), [('BANHO TOMADO', I(82, 'é'), 'cre')]),
 PF('p3', 'ceia', 'AMADEIRADO', 'iconic', 'CLUB DE NUIT ICONIC', 'ARMAF', '260', I(103, 'Club'), I(107, 'lembra'), 'bleu', 'BLEU DE CHANEL',
    I(121, 'duzentos'), [('NÃO INVADE O PRATO', I(113, 'sem'), 'cre')]),
 PF('p4', 'festa', 'DOCE', 'bourbon', 'ASAD BOURBON', 'LATTAFA', '147', I(182, 'Asad'), I(184, 'lembra'), 'tmw', 'THE MOST WANTED',
    I(196, 'cento'), [('BALADEIRO DE VERDADE', I(190, 'é'), 'ama')]),
 PF('p5', 'festa', 'FRESCO', 'hawas', 'HAWAS', 'RASASI', '170', I(205, 'Hawas'), I(206, 'lembra'), 'invaqua', 'INVICTUS AQUA',
    I(218, 'cento'), [('ESPALHA ATÉ NA AREIA', I(211, 'espalha'), 'ama')]),
 PF('p6', 'festa', 'AMADEIRADO', 'glory', 'OUD FOR GLORY', 'LATTAFA', '166', I(228, 'Oud'), I(232, 'lembra'), 'ofg', 'OUD FOR GREATNESS',
    I(244, 'cento'), [('CHEGA ANTES DE VOCÊ', I(238, 'chega'), 'ama')]),
]
for p in PERF:
    t1 = FIMC[p['k']]
    p['hex'] = COR[p['cor']]
    p['car'] = [dict(txt=c[0], t0=c[1], t1=(p['car'][i + 1][1] if i + 1 < len(p['car']) else t1), cor=c[2]) for i, c in enumerate(p['car'])]

# brilho no fundo por cena: ceia = creme calmo, festa = dourado
TINT = dict(capa='#D49A4E', ceia=COR['ceia'], p1=COR['ceia'], p2=COR['ceia'], p3=COR['ceia'], cta='#D49A4E',
            festa=COR['festa'], p4=COR['festa'], p5=COR['festa'], p6=COR['festa'], fim='#D49A4E')

# fogos: só na capa (lado FESTA), na festa e no fim; a ceia fica calma
rng = random.Random(117)
G, V, B = '#FFC93C', '#F0473C', '#4FC8DE'
FOGOS = [(0.55, 860, 700, G, 0.8), (1.2, 960, 1640, V, 0.8)]
FOGOS += [(S['festa'] + 0.1, 180, 640, G, 1.0), (S['festa'] + 0.5, 900, 620, V, 1.0), (S['festa'] + 0.9, 540, 1650, B, 1.0),
          (S['festa'] + 1.3, 170, 1620, G, 0.9), (S['festa'] + 1.7, 920, 1640, V, 0.9)]
for p in PERF[3:]:
    FOGOS += [(p['tn'] + 0.05, 170, 690, G, 0.9), (p['tn'] + 0.45, 920, 1620, V, 0.85), (p['flip'] + 0.1, 900, 640, B, 0.75)]
fc = [G, V, B, '#F4F1EA']
for j in range(8):
    FOGOS.append((K['lugar'] + 0.05 + j * 0.34, [180, 900, 540, 260, 820, 140, 950, 400][j], [700, 680, 1640, 1600, 1620, 760, 760, 1700][j], fc[j % 4], 1.0))
FOGOS = [dict(t=round(t, 3), x=x, y=y, c=c, s=s, seed=rng.randint(1, 99999)) for t, x, y, c, s in sorted(FOGOS)]

NOTAS_CENA = {'capa': ['baunilha', 'lavanda', 'bergamota', 'acafrao', 'toranja', 'maca', 'pimenta_rosa', 'tonka'],
              'ceia': ['baunilha', 'cardamomo', 'bergamota', 'toranja', 'lavanda', 'tonka'],
              'p1': ['cardamomo', 'pimenta_rosa', 'toranja', 'abacaxi', 'ambar', 'salvia'],
              'p2': ['bergamota', 'gengibre', 'salvia', 'tonka', 'limao', 'baunilha'],
              'p3': ['toranja', 'limao', 'gengibre', 'noz_moscada', 'madeira', 'bergamota'],
              'cta': ['baunilha', 'lavanda', 'bergamota', 'chocolate', 'toranja', 'gengibre'],
              'festa': ['mel', 'chocolate', 'canela', 'acafrao', 'maca', 'ameixa'],
              'p4': ['lavanda', 'pimenta_rosa', 'chocolate', 'baunilha', 'ambar', 'madeira', 'canela'],
              'p5': ['maca', 'bergamota', 'limao', 'canela', 'agua', 'ameixa', 'cardamomo', 'patchouli'],
              'p6': ['acafrao', 'noz_moscada', 'lavanda', 'oud', 'patchouli'],
              'fim': ['baunilha', 'lavanda', 'bergamota', 'acafrao', 'toranja', 'maca', 'oud', 'abacaxi', 'agua']}
for k, v in NOTAS_CENA.items():
    for x in v: assert os.path.exists(P + f'notas/{x}.png'), 'falta nota ' + x
SLOTS = [(120, 300, 150, 0), (960, 330, 140, 0), (300, 600, 130, 0), (840, 560, 140, 0), (80, 900, 160, 0), (1000, 880, 150, 0),
         (160, 1250, 150, 0), (930, 1240, 150, 0), (560, 1700, 170, 0), (640, 250, 130, 0), (420, 1180, 120, 0),
         (60, 560, 240, 1), (1020, 1080, 230, 1), (90, 1620, 250, 1), (990, 1680, 240, 1), (980, 220, 220, 1)]
NOTAS = []
for k in ORD:
    lst = NOTAS_CENA[k]; off = rng.randrange(len(lst))
    for j, (x, y, s, d) in enumerate(SLOTS):
        NOTAS.append(dict(k=k, img=lst[(j + off) % len(lst)], x=x + rng.randint(-30, 30), y=y + rng.randint(-30, 30),
                          s=round(s * rng.uniform(.88, 1.12)), d=d, r=rng.randint(-25, 25), ph=round(rng.uniform(0, 6.28), 2)))

AR = {f[:-4]: png_ar(P + 'frascos/' + f) for f in os.listdir(P + 'frascos') if f.endswith('.png')}

# legenda (≤ 24–30 caracteres, nome inteiro numa linha, destaque nos nomes)
NOMES = {'odyssey', 'white', 'edition', 'stronger', 'with', 'you', 'hawas', 'le', 'beau', 'parfum', 'club', 'nuit', 'iconic',
         'bleu', 'chanel', 'khamrah', 'waha', 'asad', 'bourbon', 'the', 'most', 'wanted', 'invictus', 'aqua', 'oud', 'for', 'glory', 'greatness'}
def nome(i): return NW[i] in NOMES
grupos, cur = [], []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    meio_nome = cur and nome(i) and nome(cur[-1]) and len(cand) <= 30
    comeca_nome = cur and nome(i) and not nome(cur[-1]) and len(cand) > 16
    if cur and not meio_nome and (comeca_nome or len(cand) > 24 or re.search(r'[.?!,:]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
CON = {'da', 'do', 'de', 'dos', 'o', 'a', 'no', 'na', 'e', 'com', 'pra', 'pro', 'um', 'uma', 'por', 'que', 'em', 'meu', 'das', 'se',
       'eu', 'sem', 'ao', 'os', 'seu', 'uns', 'ela', 'nao', 'so'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not nome(grupos[k][-1]) and not re.search(r'[.?!,:]$', W[grupos[k][-1]]['word']):
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.6, 3),
        'p': [{'w': re.sub(r'[.,?!:]$', '', W[j]['word']), 'h': nome(j)} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
for l in LEG:
    if len(' '.join(x['w'] for x in l['p'])) > 30: print('  ⚠ legenda longa:', ' '.join(x['w'] for x in l['p']))

# efeitos (volumes baixos: SFX ≥ 12 dB abaixo da voz, conferir com o medidor)
FX = [(0.05, 'vidro_tilintar', .22), (K['sufocar'], 'carimbo', .22)]
for o in SEC:
    FX += [(S[o['k']] - 0.05, 'whoosh_rapido', .09), (S[o['k']] + 0.1, 'impact_grave', .045), (o['tp'], 'pop_leve', .14), (o['tc'], 'carimbo', .22)]
for p in PERF:
    FX += [(S[p['k']] - 0.05, 'whoosh_rapido', .09), (p['tn'] - 0.02, 'impact_grave', .045), (p['tn'] + 0.05, 'shine_brilho', .14),
           (p['lembra'] + 0.05, 'whoosh_suave', .06), (p['lembra'] + 0.35, 'pop_leve', .14), (p['flip'], 'caixa_registradora', .2)]
    for c in p['car']: FX.append((c['t0'], 'carimbo', .22))
FX += [(S['cta'] - 0.05, 'whoosh_rapido', .09), (K['link'], 'ding_notificacao', .22), (K['grupo'], 'pop_leve', .14), (K['orig'], 'pop_leve', .14),
       (K['loja'], 'pop_leve', .14), (K['preco'], 'pop_leve', .14), (K['falso'], 'carimbo', .22),
       (S['fim'] - 0.05, 'whoosh_rapido', .09), (K['lugar'], 'vidro_tilintar', .2), (K['assunto'], 'carimbo', .24), (K['carnaval'], 'plim_brilho_magico', .12)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

FILA = ['white', 'waha', 'iconic', 'bourbon', 'hawas', 'glory']
D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, AR=AR, PERF=PERF, SEC=SEC, ORD=ORD, FILA=FILA, COR=COR, TINT=TINT, FOGOS=FOGOS)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
json.dump({'narracao': {'file': f'narracao_{SUF}_limpa.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_arabe_luxo.mp3', 'volume': 0.12}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx), '| notas', len(NOTAS), '| fogos', len(FOGOS))
for k in ORD: print(f'  {k:5s} {S[k]:7.2f} → {FIMC[k]:7.2f}  ({FIMC[k] - S[k]:.2f} s)')
