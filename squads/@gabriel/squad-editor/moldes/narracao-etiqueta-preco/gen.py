# MOLDE "ETIQUETA DE PREÇO" · PETRÓLEO (1º uso: v114 "8 perfumes que parecem caros, mas não são", 01/12/2026)
# Ref.: reel @albertokouty.perfumes DgYJBAEpp2l (talking head, lista 1/8…8/8). Pedido: "faz um desse, muda algumas coisas pra não ficar tão parecido".
# Visual (diferente do v111 sedutores, que era o post anterior): petróleo aveludado + faixa de brilho dourado + poeira dourada
# + notas do perfume da vez flutuando; frasco no centro num piso com REFLEXO; ETIQUETA de loja de luxo pendurada à direita
# (frente "PARECE CARO?" → vira e mostra "A PARTIR DE R$"); coluna da esquerda troca de grupo (notas · lembra o · mistura
# · liquidificador · checklist · selo); carimbos das piadas embaixo; troca de perfume = corte lateral (whip) com borrão.
# Título fixo (2 linhas, y 252) do 1º perfume até o fim. Capa: chamada + 8 frascos com etiqueta "?".
# Uso: VEL=1.75 python3 moldes/narracao-etiqueta-preco/gen.py output/vN/
# Precisa na pasta: palavras_1x.json + narracao_175.wav + roteiro.txt + fontes/ + frascos/*.png + notas/*.png + grupo.png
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
FIM = round(W[-1]['end'], 3); END = round(FIM + 1.6, 3)

# ---------------- cenas (índice da 1ª palavra) ----------------
S = dict(capa=0, p1=I(27, 'O'), p2=I(94, 'Depois'), p3=I(158, 'Agora'), p4=I(228, 'Já'), cta=I(290, 'E'),
         p5=I(336, 'Voltando'), p6=I(383, 'Na'), p7=I(426, 'E'), p8=I(469, 'E'), fim=I(517, 'E'))
ORD = ['capa', 'p1', 'p2', 'p3', 'p4', 'cta', 'p5', 'p6', 'p7', 'p8', 'fim']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}
K = dict(naosao=I(12, 'não'), dez=I(19, 'dez'), link=I(304, 'link'), grupo=I(311, 'grupo'), orig=I(318, 'árabe'),
         loja=I(321, 'loja'), preco=I(326, 'preço'), falso=I(329, 'sem'), desisto=I(534, 'aí'), cheirar=I(528, 'cheirar'))

# ---------------- perfumes ----------------
# esq: grupos da coluna da esquerda, cada um substitui o anterior. tipos:
#   notas (itens: img, rótulo, índice) · lembra (frascos, rótulo, nome) · mistura (2 frascos + nomes) · liquidificador (3 frascos caindo)
#   lista (pílulas com ✓) · selo (texto do selo)
# car: carimbos das piadas (texto, índice, cor) — cada um fica até o próximo ou até o fim da cena
PERF = [
 dict(k='p1', n=1, img='muharib', nome='MUHARIB', marca='MAISON ASRAR', preco='359', tn=I(31, 'Muharib'),
      esq=[dict(tipo='liquidificador', t0=I(37, 'tipo'), itens=[('aventus', I(40)), ('sauvage', I(42)), ('bleu', I(46))], bate=I(52, 'bater')),
           dict(tipo='lista', t0=I(66, 'E'), itens=[('CHEIRO BOM', I(73)), ('DURA BEM', I(76)), ('FOGE DO COMUM', I(81))])],
      car=[('NÃO TENTE ISSO EM CASA', I(57, 'não'), 'ama'), ('POR QUE NINGUÉM FALA DELE?', I(90, 'quase'), 'cre')]),
 dict(k='p2', n=2, img='ravine', nome='RAVINE GINGER', marca='FRENCH AVENUE', preco='340', tn=I(97, 'Ravine'),
      esq=[dict(tipo='notas', t0=I(105, 'cítrico'), itens=[('limao', 'CÍTRICO', I(105)), ('baunilha', 'BAUNILHA', I(109))]),
           dict(tipo='mistura', t0=I(112, 'mistura'), itens=[('vibrato', 'VIBRATO', I(114)), ('ani', 'ANI', I(117))], rot='MISTURA DO'),
           dict(tipo='notas', t0=I(124, 'gengibre'), itens=[('gengibre', 'GENGIBRE CHIQUE', I(124))]),
           dict(tipo='lista', t0=I(138, 'Só'), itens=[('SECA MAIS DOCE', I(143)), ('SEM ENJOAR', I(148)), ('QUALQUER OCASIÃO', I(155))])],
      car=[('NADA DE CHAZINHO DA VÓ', I(127, 'nada'), 'ama')]),
 dict(k='p3', n=3, img='his', nome='HIS CONFESSION', marca='LATTAFA', preco='208', tn=I(162, 'His'),
      esq=[dict(tipo='notas', t0=I(194, 'lavanda'), itens=[('lavanda', 'LAVANDA', I(194)), ('baunilha', 'BAUNILHA', I(195)), ('iris', 'ÍRIS', I(196)),
                                                       ('ambar', 'ÂMBAR', I(197)), ('canela', 'CANELA', I(199))])],
      car=[('PARECE PEÇA DE MUSEU', I(177, 'busto'), 'cre'), ('SÓ À NOITE', I(209, 'noite'), 'ama'), ('ACADEMIA? NEM PENSAR', I(215, 'não'), 'cre')]),
 dict(k='p4', n=4, img='mousuf', nome='MOUSUF', marca='ARD AL ZAAFARAN', preco='170', tn=I(230, 'Mousuf'),
      esq=[dict(tipo='notas', t0=I(238, 'uva'), itens=[('uva', 'UVA CREMOSA', I(238)), ('chocolate', 'CHOCOLATE', I(244)), ('madeira', 'AMADEIRADO', I(248))]),
           dict(tipo='lembra', t0=I(252, 'muita'), itens=[('lucky', I(259))], rot='MUITA GENTE ACHA PARECIDO COM O', nome='1 MILLION LUCKY')],
      car=[('VERSÁTIL E LEVE', I(233, 'versátil'), 'cre'), ('PRA HOMEM E MULHER', I(268, 'serve'), 'cre'), ('RICO SEM DESESPERO', I(279, 'mas'), 'ama')]),
 dict(k='p5', n=5, img='versus', nome='VERSUS POUR HOMME', marca='IN THE BOX', preco='258', tn=I(343, 'Versus'),
      esq=[dict(tipo='lembra', t0=I(346, 'inspirado'), itens=[('versacePH', I(348))], rot='INSPIRADO NO', nome='VERSACE POUR HOMME'),
           dict(tipo='lista', t0=I(363, 'porque'), itens=[('LIMPO', I(367)), ('FRESCO', I(368)), ('BANHO TOMADO', I(370))])],
      car=[('PRA TREINAR', I(357, 'pra'), 'cre'), ('NEM A SOGRA RECLAMA', I(379, 'nem'), 'ama')]),
 dict(k='p6', n=6, img='precieux', nome='CLUB DE NUIT PRÉCIEUX', marca='ARMAF', preco='359', tn=I(387, 'Club'),
      esq=[dict(tipo='lembra', t0=I(393, 'inspirado'), itens=[('absolu', I(396))], rot='INSPIRADO NO', nome='ABSOLU AVENTUS')],
      car=[('VERSÃO MAIS LEVE', I(403, 'versão'), 'cre'), ('ATÉ O INVERNO É VERÃO', I(418, 'onde'), 'ama')]),
 dict(k='p7', n=7, img='epoque', nome='ÉPOQUE TROPICAL', marca='GRANADO', preco='309', tn=I(431, 'Époque'),
      esq=[dict(tipo='selo', t0=I(435, 'orgulho'), txt='ORGULHO DA PERFUMARIA NACIONAL'),
           dict(tipo='notas', t0=I(458, 'caju'), itens=[('caju', 'CAJU', I(458)), ('mandarina', 'MANDARINA', I(459)), ('rosa', 'ROSA', I(460)), ('madeira', 'AMADEIRADO', I(464))])],
      car=[('ME PATROCINA, GRANADO', I(441, 'faria'), 'cre'), ('VERÃO EUROPEU SEM PASSAPORTE', I(451, 'verão'), 'ama'), ('MUITO FÁCIL DE USAR', I(465, 'muito'), 'cre')]),
 dict(k='p8', n=8, img='island', nome='ISLAND DREAMS', marca='KHADLAJ', preco='258', tn=I(474, 'Island'),
      esq=[dict(tipo='lembra', t0=I(478, 'inspirado'), itens=[('symphony', I(481))], rot='INSPIRADO NO CARÍSSIMO', nome='SYMPHONY · LOUIS VUITTON'),
           dict(tipo='notas', t0=I(488, 'cítrico'), itens=[('gengibre', 'GENGIBRE', I(490)), ('bergamota', 'BERGAMOTA', I(491)), ('toranja', 'TORANJA', I(493))]),
           dict(tipo='notas', t0=I(500, 'cremosidade'), itens=[('pessego', 'PÊSSEGO?', I(507))], extra=('NEM ESTÁ NAS NOTAS', I(508, 'mesmo')))],
      car=[('E AÍ JÁ ERA', I(513, 'e'), 'ama')]),
]
for p in PERF:
    t1 = FIMC[p['k']]
    for gi, g in enumerate(p['esq']):
        g['t1'] = p['esq'][gi + 1]['t0'] if gi + 1 < len(p['esq']) else t1
    p['car'] = [dict(txt=c[0], t0=c[1], t1=(p['car'][i + 1][1] if i + 1 < len(p['car']) else t1), cor=c[2]) for i, c in enumerate(p['car'])]
    p['flip'] = round(p['tn'] + 1.0, 3)

# ---------------- notas do fundo (2 profundidades, por cena) ----------------
NOTAS_CENA = {'capa': ['baunilha', 'uva', 'rosa', 'gengibre', 'lavanda', 'caju', 'chocolate', 'toranja'],
              'p1': ['lavanda', 'mel', 'canela', 'tabaco', 'tonka', 'bergamota', 'limao', 'jasmim'],
              'p2': ['gengibre', 'limao', 'baunilha', 'bergamota', 'rosa', 'jasmim', 'neroli'],
              'p3': ['lavanda', 'baunilha', 'iris', 'ambar', 'canela', 'mandarina', 'tonka'],
              'p4': ['uva', 'chocolate', 'madeira', 'caramelo', 'tabaco'],
              'cta': ['baunilha', 'rosa', 'toranja', 'uva', 'lavanda', 'pessego'],
              'p5': ['limao', 'bergamota', 'neroli', 'cedro', 'salvia', 'tonka'],
              'p6': ['abacaxi', 'pera', 'limao', 'pimenta_rosa', 'baunilha', 'couro', 'cedro'],
              'p7': ['caju', 'mandarina', 'rosa', 'madeira', 'cardamomo'],
              'p8': ['gengibre', 'bergamota', 'toranja', 'pessego', 'limao'],
              'fim': ['baunilha', 'uva', 'rosa', 'gengibre', 'lavanda', 'caju', 'chocolate', 'toranja', 'iris', 'abacaxi']}
for k, v in NOTAS_CENA.items():
    for x in v: assert os.path.exists(P + f'notas/{x}.png'), 'falta nota ' + x
SLOTS = [(120, 300, 150, 0), (960, 330, 140, 0), (300, 600, 130, 0), (840, 560, 140, 0), (80, 900, 160, 0), (1000, 880, 150, 0),
         (160, 1250, 150, 0), (930, 1240, 150, 0), (560, 1700, 170, 0), (640, 250, 130, 0), (420, 1180, 120, 0),
         (60, 560, 240, 1), (1020, 1080, 230, 1), (90, 1620, 250, 1), (990, 1680, 240, 1), (980, 220, 220, 1)]
rng = random.Random(114)
NOTAS = []
for k in ORD:
    lst = NOTAS_CENA[k]; off = rng.randrange(len(lst))
    for j, (x, y, s, d) in enumerate(SLOTS):
        NOTAS.append(dict(k=k, img=lst[(j + off) % len(lst)], x=x + rng.randint(-30, 30), y=y + rng.randint(-30, 30),
                          s=round(s * rng.uniform(.88, 1.12)), d=d, r=rng.randint(-25, 25), ph=round(rng.uniform(0, 6.28), 2)))

AR = {f[:-4]: png_ar(P + 'frascos/' + f) for f in os.listdir(P + 'frascos') if f.endswith('.png')}

# ---------------- legenda ----------------
NOMES = {'muharib', 'maison', 'asrar', 'aventus', 'sauvage', 'edt', 'bleu', 'ravine', 'ginger', 'french', 'avenue', 'vibrato', 'ani', 'nishane',
         'his', 'confession', 'lattafa', 'mousuf', 'million', 'lucky', 'versus', 'pour', 'homme', 'versace', 'club', 'nuit', 'precieux',
         'armaf', 'absolu', 'creed', 'epoque', 'tropical', 'granado', 'island', 'dreams', 'khadlaj', 'symphony', 'louis', 'vuitton'}
def nome(i):
    if NW[i] == '1': return i + 1 < len(NW) and NW[i + 1] == 'million'
    if NW[i] == 'de' and i > 0 and NW[i - 1] == 'club': return True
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
       'esses', 'nao', 'mais', 'se', 'te', 'eu', 'esse', 'sem', 'ao', 'os', 'seus', 'sua', 'nas', 'aquela', 'aquele'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not nome(grupos[k][-1]) and not re.search(r'[.?!,:]$', W[grupos[k][-1]]['word']):
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.6, 3),
        'p': [{'w': re.sub(r'[.,?!:]$', '', W[j]['word']), 'h': nome(j)} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
for l in LEG:
    if len(' '.join(x['w'] for x in l['p'])) > 30: print('  ⚠ legenda longa:', ' '.join(x['w'] for x in l['p']))

# ---------------- efeitos + trilha ----------------
FX = [(0.05, 'vidro_tilintar', .30), (K['naosao'], 'carimbo', .36), (K['dez'], 'pop_leve', .3)]
for p in PERF:
    FX += [(S[p['k']] - 0.05, 'whoosh_rapido', .30), (p['tn'] - 0.02, 'impact_grave', .26), (p['tn'] + 0.05, 'shine_brilho', .2),
           (p['tn'] + 0.3, 'click_ui', .22), (p['flip'], 'caixa_registradora', .28)]
    for g in p['esq']:
        FX.append((g['t0'], 'whoosh_suave', .2))
        if g['tipo'] in ('notas', 'lista', 'mistura', 'lembra'):
            for it in g['itens']: FX.append((it[-1], 'pop_leve', .22))
        if g['tipo'] == 'liquidificador':
            for it in g['itens']: FX.append((it[1], 'pop_leve', .24))
            FX.append((g['bate'], 'borbulha_lab', .34))
        if g['tipo'] == 'selo': FX.append((g['t0'] + 0.1, 'plim_brilho_magico', .26))
        if g.get('extra'): FX.append((g['extra'][1], 'boing_cartoon', .2))
    for c in p['car']: FX.append((c['t0'], 'carimbo', .32))
FX += [(S['cta'] - 0.05, 'whoosh_rapido', .3), (K['link'], 'ding_notificacao', .32), (K['grupo'], 'pop_leve', .28), (K['orig'], 'pop_leve', .26),
       (K['loja'], 'pop_leve', .26), (K['preco'], 'pop_leve', .26), (K['falso'], 'carimbo', .32),
       (S['fim'] - 0.05, 'whoosh_rapido', .3), (S['fim'] + 0.1, 'shine_brilho', .22), (K['desisto'], 'carimbo', .36)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

FILA = ['muharib', 'ravine', 'his', 'mousuf', 'versus', 'precieux', 'epoque', 'island']
D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, AR=AR, PERF=PERF, ORD=ORD, FILA=FILA)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_arabe_luxo.mp3', 'volume': 0.13}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx), '| notas', len(NOTAS))
for k in ORD: print(f'  {k:5s} {S[k]:7.2f} → {FIMC[k]:7.2f}  ({FIMC[k] - S[k]:.2f} s)')
