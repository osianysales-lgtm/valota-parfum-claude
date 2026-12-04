# MOLDE "UM LEÃO PRA CADA OCASIÃO" · PETRÓLEO LIMPO (1º uso: v122, ref DgS41zQu7Rh @donperfume.hombre, 04/12/2026)
# Linha de um perfume (4 versões) → 1 cena por versão: nome + marca + frasco no centro com HALO na cor da família,
# notas em pílulas (uma por vez), ocasião em pílulas com emoji, carimbo "O LEÃO DA X". 1 detalhe criativo por cena
# (estrelas / ondas / corações / ondas de projeção + coroa). Comparativo com o inspirado + preço dos dois.
# CTA do grupo no meio. Resumo: 4 frascos acendendo + pergunta + barra de comentário. Pedido: "sem poluição".
# Uso: VEL=1.75 python3 moldes/narracao-leao-por-ocasiao/gen.py output/vN/
import json, re, unicodedata, os, sys, struct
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

S = dict(capa=0, p1=I(32, 'O'), p2=I(93, 'Já'), p3=I(137, 'E'), cta=I(169, 'E'), p4=I(209, 'Agora'), res=I(252, 'Resumindo'))
ORD = ['capa', 'p1', 'p2', 'p3', 'cta', 'p4', 'res']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}

COR = dict(amb='#D49A4E', menta='#7DBFB3', rosa='#E6AEB9', pim='#9C452A', ama='#FFC93C')
# texto em cima de cada cor (cartela): claras = Petróleo Noite, Pimenta = creme
TXT = {'#D49A4E': '#0A1F23', '#7DBFB3': '#0A1F23', '#E6AEB9': '#0A1F23', '#9C452A': '#F2E8D8', '#FFC93C': '#0A1F23'}

K = dict(errado=I(12, 'errado'), praia=I(17, 'praia'), entao=I(23, 'então'),
         cmp=I(48, 'comparado'), sev=I(50, 'Sauvage'), p140=I(56, 'cento'), pdior=I(62, 'Dior'), mil=I(66, 'mil'), volta=I(67, 'por'),
         link=I(179, 'link'), grupo=I(186, 'grupo'), orig=I(192, 'árabe'), loja=I(195, 'loja'), preco=I(200, 'preço'), falso=I(203, 'sem'),
         r_noite=I(253, 'noite'), r_praia=I(256, 'praia'), r_enc=I(259, 'encontro'), r_rei=I(269, 'Elixir'),
         pergunta=I(270, 'então'), fedendo=I(279, 'porque'))

PERF = [
 dict(k='p1', img='asad', nome='ASAD', marca='LATTAFA', cor=COR['amb'], cont='1 DE 4', tn=I(33, 'Asad'),
      notas=[('PIMENTA-PRETA', I(41)), ('ABACAXI', I(42)), ('CAFÉ', I(43)), ('BAUNILHA', I(45))], notas_fim=K['cmp'],
      oc=[('🌙', 'PRA NOITE', I(72, 'noite')), ('❄️', 'NO FRIO', I(75, 'frio')), ('🪩', 'NA BALADA', I(81, 'balada'))],
      selo=('O LEÃO DA NOITE', I(89, 'o')), deco='estrelas', deco_t=I(72), olhos=I(81)),
 dict(k='p2', img='zanzibar', nome='ASAD ZANZIBAR', marca='LATTAFA', cor=COR['menta'], cont='2 DE 4', tn=I(95, 'Asad'),
      notas=[('PIMENTA-PRETA', I(98)), ('LAVANDA MARINHA', I(99)), ('ÁGUA DE COCO', I(102))], notas_fim=I(106, 'então'),
      oc=[('🌊', 'SAIU DO MAR', I(113, 'acabou')), ('🏖️', 'PRA PRAIA', I(120, 'praia'))],
      bolha=('🏨', 'QUAL HOTEL?', I(126, 'hotel')),
      selo=('O LEÃO DA PRAIA', I(133, 'o')), deco='ondas', deco_t=I(115, 'sair')),
 dict(k='p3', img='bourbon', nome='ASAD BOURBON', marca='LATTAFA', cor=COR['rosa'], cont='3 DE 4', tn=I(139, 'Asad'),
      lembra='LEMBRA O THE MOST WANTED',
      notas=[('AMEIXA', I(143)), ('CACAU', I(144)), ('NOZ-MOSCADA', I(145)), ('BAUNILHA BOURBON', I(147))], notas_fim=I(149, 'tanto'),
      oc=[('🧥', 'EMPRESTOU O MOLETOM', I(152, 'empresta')), ('🤷', 'NUNCA MAIS VOLTOU', I(159, 'nunca'))], oc_troca=True,
      selo=('O LEÃO DO ENCONTRO', I(165, 'o')), deco='coracoes', deco_t=I(152)),
 dict(k='p4', img='elixir', nome='ASAD ELIXIR', marca='LATTAFA', cor=COR['pim'], cont='4 DE 4', tn=I(211, 'Asad'),
      lembra='LEMBRA O SAUVAGE ELIXIR',
      notas=[('AÇAFRÃO', I(214)), ('PIMENTA-ROSA', I(215)), ('TABACO', I(216)), ('INCENSO', I(218))], notas_fim=I(230, 'por'),
      oc=[('💍', 'CASAMENTO', I(235, 'casamento')), ('🎓', 'FORMATURA', I(237, 'formatura')), ('✨', 'NOITE QUE NÃO SE REPETE', I(240, 'noite'))],
      selo=('O REI DA SELVA', I(248, 'o')), deco='projeta', deco_t=I(219, 'projeta'), coroa=I(249, 'rei')),
]
for p in PERF:
    p['tx'] = TXT[p['cor']]
    p['t1'] = FIMC[p['k']]

# resumo: ordem, rótulo, cor, hora em que acende
RES = [dict(img='asad', rot='NOITE', cor=COR['amb'], t=K['r_noite']), dict(img='zanzibar', rot='PRAIA', cor=COR['menta'], t=K['r_praia']),
       dict(img='bourbon', rot='ENCONTRO', cor=COR['rosa'], t=K['r_enc']), dict(img='elixir', rot='REI', cor=COR['pim'], t=K['r_rei'])]
for r in RES: r['tx'] = TXT[r['cor']]

HALO = dict(capa=COR['amb'], p1=COR['amb'], p2=COR['menta'], p3=COR['rosa'], cta=COR['ama'], p4=COR['pim'], res=COR['amb'])
PILL = dict(p1=('1 DE 4', COR['amb']), p2=('2 DE 4', COR['menta']), p3=('3 DE 4', COR['rosa']), cta=('GRUPO DE OFERTAS', COR['ama']),
            p4=('4 DE 4', COR['pim']), res=('RESUMO', COR['amb']))
PILL = {k: dict(txt=v[0], cor=v[1], tx=TXT[v[1]]) for k, v in PILL.items()}

AR = {f[:-4]: png_ar(P + 'frascos/' + f) for f in os.listdir(P + 'frascos') if f.endswith('.png')}

# legenda: até 3 palavras e ~20 caracteres, nome de perfume inteiro e em destaque
NOMES = {'asad', 'zanzibar', 'bourbon', 'elixir', 'sauvage', 'dior'}
def nome(i): return NW[i] in NOMES
# trechos que viram número na legenda: {índice: texto} ('' some) + índices que ficam no mesmo bloco
DISP = json.load(open(P + 'legenda_disp.json')) if os.path.exists(P + 'legenda_disp.json') else {}
DISP = {int(k): v for k, v in DISP.items()}
JUNTA = set(DISP) | {min(DISP) - 1} if DISP else set()
grupos, cur = [], []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    junta_nome = cur and nome(i) and nome(cur[-1]) and len(cand) <= 24
    if cur and (i in JUNTA and cur[-1] in JUNTA): cur.append(i); continue
    if cur and not junta_nome and (len(cur) >= 3 or len(cand) > 20 or re.search(r'[.?!,:]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
CON = {'da', 'do', 'de', 'dos', 'o', 'a', 'no', 'na', 'e', 'com', 'pra', 'pro', 'um', 'uma', 'por', 'que', 'em', 'meu', 'das', 'se',
       'ao', 'os', 'seu', 'uns', 'ele', 'nao', 'so', 'te', 'qual', 'esse', 'la'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not re.search(r'[.?!,:]$', W[grupos[k][-1]]['word']) \
            and len(' '.join(W[j]['word'] for j in [grupos[k][-1]] + grupos[k + 1])) <= 22:
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.6, 3),
        'p': [{'w': DISP.get(j, re.sub(r'[.,?!:]$', '', W[j]['word'])), 'h': nome(j) or j in DISP} for j in g if DISP.get(j, 1) != '']} for g in grupos]
LEG[0]['t0'] = 0
for l in LEG:
    if len(' '.join(x['w'] for x in l['p'])) > 22: print('  ⚠ legenda longa:', ' '.join(x['w'] for x in l['p']))

# efeitos: poucos e baixos (≥ 12 dB abaixo da voz). Resumo = frase-chave, sem efeito.
FX = [(0.05, 'vidro_tilintar', .16), (K['errado'], 'suspense_dun', .07), (K['entao'], 'shine_brilho', .08)]
for p in PERF:
    FX += [(S[p['k']] - 0.05, 'whoosh_rapido', .06)]
    FX += [(t, 'pop_leve', .07) for _, t in p['notas']]
    FX += [(t, 'pop_leve', .07) for _, _, t in p['oc']]
    FX += [(p['selo'][1], 'carimbo', .14)]
FX += [(K['sev'], 'whoosh_rapido', .05), (K['p140'], 'caixa_registradora', .1), (PERF[1]['deco_t'], 'agua_ondas', .06),
       (PERF[3]['deco_t'], 'shine_brilho', .08), (PERF[3]['coroa'], 'plim_brilho_magico', .08),
       (S['cta'] - 0.05, 'whoosh_rapido', .06), (K['link'], 'ding_notificacao', .12), (K['falso'], 'carimbo', .12),
       (S['res'] - 0.05, 'whoosh_rapido', .06), (K['pergunta'] + 0.3, 'typing_teclado', .05)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, AR=AR, PERF=PERF, ORD=ORD, RES=RES, HALO=HALO, PILL=PILL, COR=COR)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'narracao': {'file': f'narracao_{SUF}_limpa.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_arabe_luxo.mp3', 'volume': 0.11}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx))
for k in ORD: print(f'  {k:5s} {S[k]:7.2f} → {FIMC[k]:7.2f}  ({FIMC[k] - S[k]:.2f} s)')
