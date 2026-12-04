# MOLDE "BATERIA DO PERFUME" · PETRÓLEO (1º uso: v117 "Seu perfume pode estar estragado", 02/12/2026)
# Ref.: reel @albertokouty.perfumes Db3YhrWASgW (talking head). Conceito: o perfume "na UTI".
# Um frasco genérico (sem marca) fica no centro o vídeo todo, com uma BATERIA DE VIDA à direita e um MONITOR CARDÍACO
# embaixo. Cada vilão (sol, umidade, temperatura, banheiro, vapor) tira vida com "-15%" e tremida; o líquido vai
# perdendo a cor junto com a vida. Teste do papel = borrifada + cartas de prova (vinagre, moeda, álcool). "A saída
# morreu" = pirâmide de notas perde o topo + monitor zera (bipe contínuo + trombone). CTA do grupo no meio (o frasco
# sai de cena). Validade = bateria recarrega + calendário de décadas. Fim = muda pro guarda-roupa + caixinha + 100%.
# Uso: VEL=1.75 python3 moldes/narracao-bateria-perfume/gen.py output/vN/
import json, re, unicodedata, os, sys, random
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
FIM = round(W[-1]['end'], 3); END = round(FIM + 2.0, 3)

S = dict(capa=0, s1=I(26, 'Pra'), s2=I(49, 'E'), s3=I(74, 'Só'), s4=I(104, 'Aí'), s5=I(130, 'Mas'), s6=I(151, 'Se'),
         s7=I(178, 'E'), cta=I(207, 'E'), s8=I(247, 'Mas'), fim=I(277, 'Então'))
ORD = ['capa', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 'cta', 's8', 'fim']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}
K = dict(vencidos=I(9, 'vencidos'), vence=I(12, 'perfume'), mostrar=I(18, 'mostrar'), estragou0=I(24, 'já'),
         sol=I(32, 'sol'), umido=I(41, 'úmido'), esquenta=I(43, 'esquenta'), esfria=I(45, 'esfria'),
         adivinha=I(50, 'adivinha'), banheiro=I(61, 'banheiro'), todo=I(64, 'quase'), escova=I(71, 'escova'),
         feder=I(80, 'feder'), traicoeiro=I(89, 'traiçoeiro'), vapor=I(93, 'vapor'), roubando=I(98, 'roubando'), pouq=I(103, 'pouquinhos'),
         durar=I(108, 'durar'), menos=I(110, 'menos'), culpa=I(119, 'culpa'), coitado=I(122, 'coitado'), vilao=I(125, 'vilão'), chuveiro=I(129, 'chuveiro'),
         descobre=I(134, 'descobre'), borrifar=I(142, 'borrifar'), papel=I(144, 'papelzinho'), cheirar=I(146, 'cheirar'), primeiro=I(149, 'primeiro'),
         azedo=I(154, 'azedo'), vinagre=I(156, 'vinagre'), metal=I(160, 'metal'), moeda=I(162, 'moeda'), alcool=I(167, 'álcool'), estragou=I(174, 'estragou'),
         pcheiro=I(181, 'primeiro'), sumiu=I(189, 'sumiu'), cai=I(192, 'cai'), fundo=I(195, 'fundo'), saida=I(200, 'saída'), morreu=I(201, 'morreu'), volta=I(205, 'volta'),
         link=I(217, 'link'), grupo=I(224, 'grupo'), orig=I(229, 'árabe'), loja=I(232, 'loja'), preco=I(237, 'preço'), falso=I(240, 'sem'),
         validade=I(254, 'validade'), naotem=I(256, 'Não'), guarde=I(261, 'guarde'), escuro=I(265, 'escuro'), calor=I(269, 'calor'), decadas=I(273, 'décadas'),
         banh2=I(283, 'banheiro'), hoje=I(288, 'hoje'), muda=I(292, 'muda'), guarda=I(294, 'guarda-roupa'), caixinha=I(299, 'caixinha'), dele=I(300, 'dele'))

# vida do perfume (bateria): (tempo, %, duração da transição)
VIDA = [(0, 100, 0), (K['sol'] + 0.15, 85, .35), (K['umido'] + 0.1, 75, .35), (K['esfria'] + 0.1, 65, .35),
        (K['banheiro'] + 0.15, 55, .35), (K['escova'] + 0.1, 50, .3), (K['vapor'] + 0.1, 30, K['pouq'] - K['vapor'] + 0.3),
        (K['menos'] + 0.05, 24, .35), (K['vinagre'] + 0.05, 17, .3), (K['moeda'] + 0.05, 11, .3), (K['alcool'] + 0.05, 6, .3),
        (K['sumiu'] + 0.1, 3, .5), (K['morreu'] + 0.05, 0, .25),
        (K['naotem'] + 0.1, 100, K['decadas'] - K['naotem'] + 0.4),
        (K['banh2'] + 0.05, 40, .3), (K['caixinha'] + 0.15, 100, .9)]
DANO = [(K['sol'] + 0.15, '-15%'), (K['umido'] + 0.1, '-10%'), (K['esfria'] + 0.1, '-10%'), (K['banheiro'] + 0.15, '-10%'),
        (K['escova'] + 0.1, '-5%'), (K['vapor'] + 0.3, '-20%'), (K['vinagre'] + 0.05, '-7%'), (K['moeda'] + 0.05, '-6%'), (K['alcool'] + 0.05, '-5%')]
# tremidas da câmera (tempo, força)
TREME = [(t, 1.0) for t, _ in DANO] + [(K['morreu'] + 0.05, 1.6), (K['chuveiro'], 1.2), (K['banh2'] + 0.05, 1.2), (K['estragou'], 0.8)]
# bipes do monitor: normal até morrer; volta na validade
BPM = [(0, 76), (K['vapor'], 96), (K['vinagre'], 118), (K['sumiu'], 60), (K['morreu'] + 0.05, 0), (K['naotem'] + 0.3, 72)]

# notas do fundo (saída / coração / fundo)
SAIDA = ['bergamota', 'limao', 'toranja']; CORACAO = ['lavanda', 'rosa', 'jasmim']; FUNDO = ['baunilha', 'tonka', 'madeira', 'ambar']
TODAS = SAIDA + CORACAO + FUNDO
for x in TODAS: assert os.path.exists(P + f'notas/{x}.png'), 'falta nota ' + x
rng = random.Random(117)
SLOTS = [(120, 470, 130, 0), (960, 440, 120, 0), (90, 1160, 140, 0), (1000, 1150, 130, 0), (300, 560, 110, 0), (790, 560, 110, 0),
         (60, 800, 220, 1), (1030, 820, 210, 1), (110, 1620, 230, 1), (980, 1660, 220, 1), (540, 1760, 200, 1), (520, 420, 120, 1)]
NOTAS = []
for j, (x, y, s, d) in enumerate(SLOTS):
    NOTAS.append(dict(img=TODAS[(j * 5) % len(TODAS)], x=x + rng.randint(-25, 25), y=y + rng.randint(-25, 25), s=round(s * rng.uniform(.9, 1.1)), d=d,
                      r=rng.randint(-25, 25), ph=round(rng.uniform(0, 6.28), 2), saida=TODAS[(j * 5) % len(TODAS)] in SAIDA))

# legenda (≤ 24 caracteres, destaque nas palavras-chave)
CHAVE = {'vencidos', 'vence', 'estragou', 'sol', 'umido', 'esquenta', 'esfria', 'banheiro', 'escova', 'dente', 'vapor', 'banho', 'chuveiro', 'vilao',
         'papelzinho', 'vinagre', 'metal', 'moeda', 'alcool', 'puro', 'saida', 'morreu', 'link', 'bio', 'grupo', 'ofertas', 'validade', 'escuro', 'calor',
         'decadas', 'guardaroupa', 'caixinha', 'feder', 'traicoeiro', 'segundo'}
def ch(i): return NW[i] in CHAVE
grupos, cur = [], []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    if cur and (len(cand) > 22 or re.search(r'[.?!,:]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
CON = {'da', 'do', 'de', 'dos', 'o', 'a', 'no', 'na', 'e', 'com', 'pra', 'pro', 'um', 'uma', 'por', 'que', 'em', 'meu', 'das', 'se',
       'eu', 'sem', 'ao', 'os', 'seu', 'uns', 'ele', 'nao', 'so', 'num', 'te', 'aos', 'sua', 'seus', 'mais', 'bem', 'ja'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not re.search(r'[.?!,:]$', W[grupos[k][-1]]['word']):
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.8, 3),
        'p': [{'w': re.sub(r'[.,?!:]$', '', W[j]['word']), 'h': ch(j)} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
for l in LEG:
    if len(' '.join(x['w'] for x in l['p'])) > 26: print('  ⚠ legenda longa:', ' '.join(x['w'] for x in l['p']))

# efeitos (SFX ≥ 12 dB abaixo da voz: volumes baixos, conferir com o medidor depois)
FX = [(0.02, 'glitch_digital', .10), (K['vencidos'], 'carimbo', .2), (K['vence'] + 0.1, 'bip_monitor_cardiaco', .07)]
for t, _ in DANO: FX += [(t, 'impact_grave', .05), (t + 0.02, 'buzzer_erro', .045)]
FX += [(S[k] - 0.04, 'whoosh_rapido', .08) for k in ORD[1:]]
FX += [(K['sol'] - 0.1, 'shine_brilho', .1), (K['umido'], 'pop_leve', .1), (K['esquenta'], 'riser_curto', .06),
       (K['adivinha'], 'suspense_dun', .09), (K['banheiro'], 'agua_chuveiro', .06), (K['escova'], 'pop_leve', .12),
       (K['feder'], 'disco_arranhado', .08), (K['traicoeiro'], 'carimbo', .18), (K['vapor'], 'agua_chuveiro', .05), (K['vapor'] + 0.2, 'relogio_tique', .06),
       (K['menos'], 'flap_letreiro', .1), (K['culpa'], 'martelo_juiz', .1), (K['chuveiro'], 'carimbo', .2),
       (K['descobre'], 'lupa_whoosh', .08), (K['borrifar'], 'spray_perfume', .16), (K['cheirar'], 'fungada_cheirar', .1),
       (K['azedo'], 'swipe_tela', .09), (K['metal'], 'swipe_tela', .09), (K['alcool'], 'swipe_tela', .09), (K['estragou'], 'carimbo', .18),
       (K['pcheiro'], 'shine_brilho', .1), (K['sumiu'], 'glitch_digital', .08), (K['fundo'], 'whoosh_suave', .07),
       (K['morreu'] + 0.05, 'bip_monitor_cardiaco', .055), (K['volta'], 'trombone_triste', .045),
       (K['link'], 'ding_notificacao', .2), (K['grupo'], 'pop_leve', .12), (K['orig'], 'pop_leve', .12), (K['loja'], 'pop_leve', .12),
       (K['preco'], 'pop_leve', .12), (K['falso'], 'carimbo', .2),
       (K['validade'], 'suspense_dun', .08), (K['naotem'], 'carimbo', .2), (K['naotem'] + 0.3, 'riser_curto', .05), (K['decadas'], 'flap_letreiro', .1),
       (K['banh2'], 'alarme_despertador', .05), (K['muda'], 'whoosh_suave', .08), (K['guarda'], 'pop_leve', .12), (K['caixinha'], 'ziper_bolsa', .08),
       (K['caixinha'] + 0.9, 'plim_brilho_magico', .12), (K['dele'] + 0.4, 'ding_acerto', .14)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

import struct
with open(P + 'frascos/frasco.png', 'rb') as f: f.read(16); _w, _h = struct.unpack('>II', f.read(8))
FAR = round(_w / _h, 4); FH = int(os.environ.get('FH', '560' if FAR < 0.33 else '510'))
D = dict(FAR=FAR, FH=FH, S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, ORD=ORD, VIDA=VIDA, DANO=DANO, TREME=TREME, BPM=BPM,
         SAIDA=SAIDA, CORACAO=CORACAO, FUNDO=FUNDO)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
json.dump({'narracao': {'file': f'narracao_{SUF}_limpa.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/' + os.environ.get('TRILHA', 'trilha_ciencia_comica') + '.mp3', 'volume': float(os.environ.get('BGMV', '0.11'))}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx))
for k in ORD: print(f'  {k:5s} {S[k]:7.2f} → {FIMC[k]:7.2f}  ({FIMC[k] - S[k]:.2f} s)')
