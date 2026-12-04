# MOLDE "COR DA VIRADA" · PETRÓLEO (1º uso: v116 "Você escolheu a cor da roupa da virada", 02/12/2026)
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

S = dict(capa=0, p1=I(20, 'Então'), p2=I(52, 'Agora'), p3=I(83, 'Já'), cta=I(112, 'E'), p4=I(145, 'Só'), fim=I(173, 'Então'))
ORD = ['capa', 'p1', 'p2', 'p3', 'cta', 'p4', 'fim']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}
K = dict(esqueceu=I(12, 'esqueceu'), link=I(121, 'link'), grupo=I(128, 'grupo'), orig=I(134, 'árabe'), loja=I(137, 'loja'),
         preco=I(142, 'preço'), falso=I(139, 'confiança'), meia=I(176, 'meia-noite'), culpa=I(184, 'a'), roupa=I(189, 'e'))

COR = dict(branco='#F4F1EA', amarelo='#FFC93C', azul='#4FC8DE', vermelho='#F0473C')
PERF = [
 dict(k='p1', cor='branco', rot='BRANCO', ped='PAZ', img='white', nome='ODYSSEY WHITE EDITION', marca='ARMAF', preco='247',
      tn=I(27, 'Odyssey'), lembra=I(31, 'lembra'), grife='swy', gnome='STRONGER WITH YOU', flip=I(46, 'duzentos'),
      car=[('DA SOGRA AO TIO DO PAVÊ', I(37, 'agrada'), 'cre')]),
 dict(k='p2', cor='amarelo', rot='AMARELO', ped='DINHEIRO', img='elixir', nome='HAWAS ELIXIR', marca='RASASI', preco='186',
      tn=I(62, 'Hawas'), lembra=I(71, 'lembra'), grife='lemale', gnome='LE MALE ELIXIR', flip=I(78, 'cento'),
      car=[('ATÉ O FRASCO É DOURADO', I(64, 'que'), 'ama')]),
 dict(k='p3', cor='azul', rot='AZUL', ped='SOSSEGO', img='waha', nome='KHAMRAH WAHA', marca='LATTAFA', preco='237',
      tn=I(93, 'Khamrah'), lembra=I(99, 'lembra'), grife='lebeau', gnome='LE BEAU LE PARFUM', flip=I(107, 'duzentos'),
      car=[('FRESQUINHO PRA PRAIA', I(95, 'fresquinho'), 'cre')]),
 dict(k='p4', cor='vermelho', rot='VERMELHO', ped='AMOR', img='bourbon', nome='ASAD BOURBON', marca='LATTAFA', preco='147',
      tn=I(157, 'Asad'), lembra=I(159, 'lembra'), grife='tmw', gnome='THE MOST WANTED', flip=I(167, 'cento'),
      car=[('O MELHOR FICOU PRO FIM', I(152, 'guardei'), 'ama')]),
]
for p in PERF:
    t1 = FIMC[p['k']]
    p['hex'] = COR[p['cor']]
    p['car'] = [dict(txt=c[0], t0=c[1], t1=(p['car'][i + 1][1] if i + 1 < len(p['car']) else t1), cor=c[2]) for i, c in enumerate(p['car'])]

# brilho da cor no fundo, por cena
TINT = dict(capa='#D49A4E', p1=COR['branco'], p2=COR['amarelo'], p3=COR['azul'], cta='#D49A4E', p4=COR['vermelho'], fim='#D49A4E')

# fogos: (t, x, y, cor, tamanho)
rng = random.Random(116)
FOGOS = [(0.15, 190, 760, '#FFC93C', 1.0), (0.7, 900, 700, COR['vermelho'], 0.9), (1.35, 540, 1650, COR['azul'], 1.0),
         (2.0, 160, 1640, COR['branco'], 0.85), (2.6, 930, 1600, '#FFC93C', 0.95)]
for p in PERF:
    a = S[p['k']]
    FOGOS += [(p['tn'] + 0.05, 170, 690, p['hex'], 0.9), (p['tn'] + 0.45, 920, 1620, p['hex'], 0.85), (p['flip'] + 0.1, 900, 640, p['hex'], 0.75)]
FOGOS += [(S['cta'] + 0.2, 900, 1650, '#FFC93C', 0.8)]
fc = [COR['branco'], COR['amarelo'], COR['azul'], COR['vermelho']]
for j in range(9):
    FOGOS.append((K['meia'] + 0.05 + j * 0.32, [180, 900, 540, 260, 820, 140, 950, 400, 700][j], [700, 680, 1640, 1600, 1620, 760, 760, 1700, 1700][j], fc[j % 4], 1.0))
FOGOS = [dict(t=round(t, 3), x=x, y=y, c=c, s=s, seed=rng.randint(1, 99999)) for t, x, y, c, s in sorted(FOGOS)]

NOTAS_CENA = {'capa': ['baunilha', 'lavanda', 'bergamota', 'chocolate', 'toranja', 'gengibre', 'pimenta_rosa', 'tonka'],
              'p1': ['cardamomo', 'pimenta_rosa', 'toranja', 'abacaxi', 'ambar', 'salvia'],
              'p2': ['lavanda', 'chocolate', 'baunilha', 'tonka', 'bergamota', 'mel'],
              'p3': ['bergamota', 'gengibre', 'salvia', 'tonka', 'limao', 'baunilha'],
              'cta': ['baunilha', 'lavanda', 'bergamota', 'chocolate', 'toranja', 'gengibre'],
              'p4': ['lavanda', 'pimenta_rosa', 'chocolate', 'baunilha', 'ambar', 'madeira', 'canela'],
              'fim': ['baunilha', 'lavanda', 'bergamota', 'chocolate', 'toranja', 'gengibre', 'pimenta_rosa', 'abacaxi', 'mel']}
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
NOMES = {'odyssey', 'white', 'edition', 'stronger', 'with', 'you', 'hawas', 'elixir', 'le', 'male', 'beau', 'parfum',
         'khamrah', 'waha', 'asad', 'bourbon', 'the', 'most', 'wanted'}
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
FX = [(0.05, 'vidro_tilintar', .22), (K['esqueceu'], 'carimbo', .26)]
for p in PERF:
    FX += [(S[p['k']] - 0.05, 'whoosh_rapido', .09), (p['tn'] - 0.02, 'impact_grave', .045), (p['tn'] + 0.05, 'shine_brilho', .14),
           (p['lembra'], 'whoosh_suave', .06), (p['lembra'] + 0.3, 'pop_leve', .14), (p['flip'], 'caixa_registradora', .2)]
    for c in p['car']: FX.append((c['t0'], 'carimbo', .22))
FX += [(S['cta'] - 0.05, 'whoosh_rapido', .09), (K['link'], 'ding_notificacao', .22), (K['grupo'], 'pop_leve', .14), (K['orig'], 'pop_leve', .14),
       (K['loja'], 'pop_leve', .14), (K['preco'], 'pop_leve', .14), (K['falso'], 'carimbo', .22),
       (S['fim'] - 0.05, 'whoosh_rapido', .09), (K['meia'], 'vidro_tilintar', .2), (K['culpa'], 'carimbo', .24), (K['roupa'], 'plim_brilho_magico', .12)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

FILA = ['white', 'elixir', 'waha', 'bourbon']
D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, AR=AR, PERF=PERF, ORD=ORD, FILA=FILA, COR=COR, TINT=TINT, FOGOS=FOGOS)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
json.dump({'narracao': {'file': f'narracao_{SUF}_limpa.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_arabe_luxo.mp3', 'volume': 0.12}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx), '| notas', len(NOTAS), '| fogos', len(FOGOS))
for k in ORD: print(f'  {k:5s} {S[k]:7.2f} → {FIMC[k]:7.2f}  ({FIMC[k] - S[k]:.2f} s)')
