# NARRAÇÃO VITRINE COM REDOMA · CREME (molde novo, 01/12/2026 · v113 "O nicho perdeu o seu diferencial" · Maison Asrar × nicho)
# Capa: chamada (O NICHO PERDEU / O SEU DIFERENCIAL) + pílula + vitrine petróleo com os 3 nichos em redomas de vidro e placas de preço bege
# → 1 tela por par: objeção riscada (ou caixa "pre") no topo → chips das notas em comum (scanner âmbar varre a vitrine a cada chip)
#   → nicho na redoma (esq.) × árabe solto no pedestal (dir.) → placas de preço (nicho bege · árabe amarelo) → pílulas de rodapé
# → manifesto (má notícia / boa notícia, redomas sobem e os nichos viram árabes, soma dos preços) → ponte com carimbo → CTA do grupo.
# Uso: VEL=1.75 python3 moldes/narracao-vitrine-redoma/gen.py output/vN/
# Âncoras por ÍNDICE de palavra: I(i, 'palavra') confere o texto (ver lista de índices imprimindo palavras_1x.json).
import json, sys, re, unicodedata, os
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75')); SUF = str(int(round(VEL * 100)))
W = json.load(open(P + 'palavras_1x.json'))['palavras']
def n(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def I(i, w):
    assert n(W[i]['word']) == n(w), f'índice {i} é "{W[i]["word"]}", esperado "{w}"'
    return round(W[i]['start'] / VEL, 3)
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.4, 2)
F = lambda x: 'frascos/' + x + '.png'
CH = lambda *p: [dict(txt=a, t=t) for a, t in p]

CAPA = dict(fim=I(54, 'E'), t_culpa=I(22, 'culpa'), t_asrar=I(29, 'Maison'), t_tres=I(36, 'três'), t_ultimo=I(42, 'último'), t_doi=I(47, 'dói'),
            frascos=[F('decision'), F('bleutalisman'), F('baldafrique')], precos=['R$ 1.697', 'R$ 3.999', 'R$ 3.599'])
PARES = [
 dict(t0=I(54, 'E'), obj='“ÁRABE É PRA QUEM<br>NÃO PODE PAGAR”', t_obj=I(58, 'diga'), t_risca=I(68, 'repara'),
      arabe=dict(img=F('ameer'), nome='AMEER', marca='MAISON ASRAR', t=I(70, 'Ameer'), preco='R$ 479', t_preco=I(99, 'Ameer')),
      nicho=dict(img=F('decision'), nome='DECISION', marca='AMOUAGE', t=I(84, 'Decision'), preco='R$ 1.697', t_preco=I(93, 'mil')),
      chips=CH(('MESMO INCENSO', I(75, 'incenso')), ('MESMA MIRRA', I(78, 'mirra')), ('MESMO CARDAMOMO', I(82, 'cardamomo'))),
      rods=CH(('ABRE MAIS CÍTRICO', I(103, 'cítrico')), ('AGUENTA MELHOR O CALOR', I(104, 'aguentando')))),
 dict(t0=I(108, 'Agora'), pre='DÁ PRA SENTIR A<br>DIFERENÇA DE LONGE?', t_pre=I(113, 'dá'),
      arabe=dict(img=F('legacy'), nome='LEGACY', marca='MAISON ASRAR', t=I(121, 'Legacy'), preco='R$ 355', t_preco=I(158, 'trezentos')),
      nicho=dict(img=F('bleutalisman'), nome='BLEU TALISMAN', marca='EX NIHILO', t=I(136, 'Bleu'), preco='R$ 3.999', t_preco=I(166, 'quatro')),
      chips=CH(('MESMA PERA', I(125, 'pera')), ('MESMO GENGIBRE', I(128, 'gengibre')), ('MESMA FLOR DE LARANJEIRA', I(132, 'flor'))),
      rods=CH(('NINGUÉM PERGUNTA O PREÇO', I(145, 'ninguém')), ('PERGUNTA O NOME', I(149, 'pergunta')))),
 dict(t0=I(168, 'Só'), pre='O QUE TIRA O<br>SONO DO NICHO', t_pre=I(175, 'tira'), misterio=True,
      arabe=dict(img=F('belgravia'), nome='BELGRAVIA', marca='MAISON ASRAR', t=I(182, 'Belgravia'), preco='R$ 581', t_preco=I(208, 'seiscentos')),
      nicho=dict(img=F('baldafrique'), nome="BAL D'AFRIQUE", marca='ABSOLU · BYREDO', t=I(197, 'Bal'), preco='R$ 3.599', t_preco=I(215, 'três')),
      chips=CH(('MESMA GROSELHA PRETA', I(187, 'groselha')), ('MESMA BERGAMOTA', I(191, 'bergamota')), ('MESMO LIMÃO', I(195, 'limão'))),
      rods=CH(('R$ 3 MIL DE DIFERENÇA', I(218, 'quinhentos')),)),
]
MANIF = dict(t0=I(219, 'Então'), t_ma=I(221, 'má'), t_frasco=I(226, 'frasco'), t_soma1=I(227, 'caro'), t_boa=I(234, 'boa'),
             t_perf=I(237, 'perfume'), t_soma2=I(247, 'quem'),
             nichos=[F('decision'), F('bleutalisman'), F('baldafrique')], arabes=[F('ameer'), F('legacy'), F('belgravia')],
             soma1='3 NICHOS · R$ 9.295', soma2='3 ÁRABES · R$ 1.415')
PONTE = dict(t0=I(253, 'Agora'), t_vend=I(255, 'vendedor'), t_stamp=I(269, 'mandar'),
             nichos=MANIF['nichos'], precos=CAPA['precos'])
CTA = dict(t0=I(272, 'Quer'), t_entra=I(279, 'Entra'), t_whats=I(286, 'WhatsApp'), t_link=I(288, 'link'), t_segue=I(293, 'segue'),
           t_mais=I(298, 'mais'), frascos=MANIF['arabes'])
NOMES_SEQ = ['maison asrar', 'ameer', 'decision', 'amouage', 'legacy', 'bleu talisman', 'ex nihilo', 'belgravia', "bal dafrique absolu",
             'byredo', 'whatsapp', 'valota parfum']

ini = [p['t0'] for p in PARES] + [MANIF['t0']]
for k, p in enumerate(PARES): p['t1'] = ini[k + 1]

SFX = [('vidro_tilintar.mp3', 0.05, .22), ('pop_leve.mp3', CAPA['t_culpa'], .22), ('suspense_dun.mp3', CAPA['t_ultimo'], .22)]
SFX += [('click_ui.mp3', CAPA['t_tres'] + 0.12 * i, .16) for i in range(3)]
for p in PARES:
    SFX.append(('whoosh_suave.mp3', p['t0'] - 0.05, .26))
    if p.get('obj'): SFX += [('pop_leve.mp3', p['t_obj'], .2), ('swipe_tela.mp3', p['t_risca'], .22)]
    if p.get('pre'): SFX.append(('suspense_dun.mp3', p['t_pre'], .22))
    if p.get('misterio'): SFX += [('riser_curto.mp3', p['arabe']['t'] - 0.9, .2), ('plim_brilho_magico.mp3', p['arabe']['t'], .3)]
    else: SFX.append(('pop_leve.mp3', p['arabe']['t'], .28))
    SFX.append(('pop_leve.mp3', p['nicho']['t'], .2))
    SFX += [('lupa_whoosh.mp3', c['t'] - 0.05, .16) for c in p['chips']]
    SFX += [('click_ui.mp3', p['nicho']['t_preco'], .2), ('ding_acerto.mp3', p['arabe']['t_preco'], .22)]
    SFX += [('click_ui.mp3', r['t'], .16) for r in p['rods']]
SFX += [('whoosh_suave.mp3', MANIF['t0'] - 0.05, .26), ('suspense_dun.mp3', MANIF['t_ma'], .2), ('vidro_tilintar.mp3', MANIF['t_boa'], .24),
        ('shine_brilho.mp3', MANIF['t_boa'] + 0.25, .22), ('ding_acerto.mp3', MANIF['t_soma2'], .22),
        ('whoosh_suave.mp3', PONTE['t0'] - 0.05, .26), ('carimbo.mp3', PONTE['t_stamp'], .32),
        ('whoosh_suave.mp3', CTA['t0'] - 0.05, .26), ('pop_leve.mp3', CTA['t_link'], .22), ('ding_notificacao.mp3', CTA['t_segue'], .3)]

marc = set(); toks = [n(w['word']) for w in W]
for seq in NOMES_SEQ:
    p = [n(x) for x in seq.split()]
    for i in range(len(toks) - len(p) + 1):
        if toks[i:i + len(p)] == p: marc.update(range(i, i + len(p)))
grupos = []; cur = []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    if cur and (len(cand) > 20 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
LEG = [{'t0': round(W[g[0]]['start'] / VEL, 3), 't1': (round(W[g[-1] + 1]['start'] / VEL, 3) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': j in marc} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, PARES=PARES, MANIF=MANIF, PONTE=PONTE, CTA=CTA, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for k, p in enumerate(PARES): print(f"par {k+1}  {p['t0']:6.2f}–{p['t1']:6.2f}  árabe {p['arabe']['t']:6.2f}  nicho {p['nicho']['t']:6.2f}")
print('capa até', CAPA['fim'], '| manifesto', MANIF['t0'], '| ponte', PONTE['t0'], '| cta', CTA['t0'], '| FALA_FIM', FALA_FIM, 'END', END, '| legendas', len(LEG), 'sfx', len(SFX))
