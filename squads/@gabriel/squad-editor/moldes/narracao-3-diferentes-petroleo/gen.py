# NARRAÇÃO "3 ÁRABES QUE CHEIRAM DIFERENTE DE TUDO" · PETRÓLEO (molde novo, 01/12/2026 · v115)
# Derivado do narracao-ranking-creme (v104), virado pro petróleo + título fixo (y 250) + notas no fundo + CTA do grupo no MEIO.
# Capa: chamada + "CHEGA DE…" com os 3 batidos riscados → 3 frascos borrados com "?" (o 3º ganha anel amarelo no "último").
# 1 tela por perfume: PERFUME N DE 3 · notas em medalhão · frasco + LEMBRA O (grife em card branco) ou selo AUTORAL · nome + marca · pílulas.
# O 3º entra borrado com "?" até o nome. Grupo do WhatsApp entre o 2º e o 3º. Final sem salva/segue → assinatura.
# Uso: VEL=1.75 python3 moldes/narracao-3-diferentes-petroleo/gen.py output/vN/
import json, sys, re, unicodedata, os
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75')); SUF = str(int(round(VEL * 100)))
W = json.load(open(P + 'palavras_1x.json'))['palavras']
def n(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def ix(word, after=0):
    for i in range(after, len(W)):
        if n(W[i]['word']) == n(word): return i
    raise SystemExit('palavra não achada: ' + word)
def T(i): return round(W[i]['start'] / VEL, 3)
def A(word, after_word=None, off=0): return T(ix(word, ix(after_word) if after_word else 0) + off)
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.4, 2)
F = lambda x: 'frascos/' + x + '.png'
NT = lambda *pares: [dict(txt=a, img=f'notas/{b}.jpg', t=t) for a, b, t in pares]
R = lambda *pares: [dict(txt=a, t=t) for a, t in pares]
TRES = [F('lovely'), F('shuhrah'), F('vintage')]

CAPA = dict(fim=A('Então'), t_dif=A('diferente'), t_tres=A('três'), t_ultimo=A('último'),
            pill='e o <span class="hl">último</span> quase ninguém usa', t_pill=A('último'),
            batidos=[dict(img=F('mandarinsky'), t=A('Mandarin'), tx=A('Sky')),
                     dict(img=F('cdnintense'), t=A('Club'), tx=A('Intense')),
                     dict(img=F('9pm'), t=A('9'), tx=A('PM'))],
            frascos=TRES)
GRUPO = dict(t0=A('E', 'reclama'), t_print=A('clica'), t_link=A('link'), print='grupo.png',
             chips=R(('ÁRABE ORIGINAL', A('árabe', 'tem')), ('LOJA DE CONFIANÇA', A('loja')), ('PREÇO DE VERDADE', A('preço'))),
             t_slogan=A('sem', 'verdade'))
ITENS = [
 dict(num=1, t0=A('Então'), img=F('lovely'), nome='LOVELY CHÉRIE', marca='MAISON ALHAMBRA', t_nome=A('Lovely'),
      notas=NT(('CEREJA', 'cereja', A('cereja')), ('AMÊNDOA', 'amendoa', A('amêndoa')), ('CARAMELO', 'caramelo', A('caramelo'))),
      lembra=dict(img='frascos/lostcherry_card.jpg', nome='LOST CHERRY', marca='TOM FORD', t=A('Lost')),
      rods=R(('FEITO PRA NOITE', A('noite')), ('TODO MUNDO PERGUNTA O NOME', A('perguntar')), ('DURA DE 6 A 8 HORAS', A('seis')))),
 dict(num=2, t0=A('Já'), img=F('shuhrah'), nome='SHUHRAH', marca='RASASI', t_nome=A('Shuhrah'),
      notas=NT(('FOLHA', 'folha', A('folha')), ('COURO', 'couro', A('couro')), ('ROSA', 'rosa', A('rosa')), ('OUD', 'oud', A('oud'))),
      lembra=None, t_autoral=A('lembra', 'não'),
      rods=R(('CHEIRA MAIS CARO DO QUE CUSTA', A('caro')), ('PEDE MÃO LEVE!', A('mão')), ('O ELEVADOR INTEIRO RECLAMA', A('elevador')))),
 dict(num=3, t0=A('Agora'), pre='QUASE NINGUÉM USA', t_pre=A('nunca'), misterio=True,
      img=F('vintage'), nome='VINTAGE RADIO', marca='LATTAFA', t_nome=A('Vintage'),
      notas=NT(('AMEIXA', 'ameixa', A('ameixa')), ('MADEIRA', 'madeira', A('madeira'))),
      lembra=dict(img='frascos/paragon_card.jpg', nome='PARAGON', marca='INITIO', t=A('Paragon')),
      rods=R(('VERSÁTIL E FÁCIL DE AGRADAR', A('versátil')), ('7 A 8 HORAS · DEZ DE DEZ', A('sete')))),
]
FINAL = dict(t0=A('Então', 'Initio'), t_dif=A('diferente', 'cheiro'), t_ning=A('ninguém', 'certeza'), frascos=TRES)
NOMES_SEQ = ['mandarin sky', 'club de nuit intense', '9 pm', 'lovely cherie', 'maison alhambra', 'lost cherry', 'tom ford',
             'shuhrah', 'rasasi', 'vintage radio', 'lattafa', 'paragon', 'initio']

fins = sorted([x['t0'] for x in ITENS] + [GRUPO['t0'], FINAL['t0']])
for s in ITENS: s['t1'] = min(b for b in fins if b > s['t0'])
GRUPO['t1'] = min(b for b in fins if b > GRUPO['t0'])
# notas no fundo por bloco (capa e grupo/final = mistura dos 3)
TODAS = ['cereja', 'couro', 'ameixa', 'amendoa', 'rosa', 'madeira', 'caramelo', 'oud', 'folha']
NTF = [dict(t0=0, t1=CAPA['fim'], imgs=[f'notas/{x}.jpg' for x in TODAS])]
for s in ITENS: NTF.append(dict(t0=s['t0'], t1=s['t1'], imgs=[x['img'] for x in s['notas']]))
NTF.append(dict(t0=GRUPO['t0'], t1=GRUPO['t1'], imgs=[f'notas/{x}.jpg' for x in TODAS]))
NTF.append(dict(t0=FINAL['t0'], t1=END + 1, imgs=[f'notas/{x}.jpg' for x in TODAS]))

SFX = [('spray_perfume.mp3', 0.0, .3)]
SFX += [('pop_leve.mp3', b['t'], .2) for b in CAPA['batidos']] + [('carimbo.mp3', b['tx'], .18) for b in CAPA['batidos']]
SFX += [('whoosh_suave.mp3', CAPA['t_tres'] - 0.05, .24), ('suspense_dun.mp3', CAPA['t_ultimo'], .22)]
for s in ITENS:
    SFX += [('whoosh_suave.mp3', s['t0'] - 0.05, .26), ('click_ui.mp3', s['t0'] + 0.05, .18)]
    if s.get('pre'): SFX.append(('suspense_dun.mp3', s['t_pre'], .24))
    if s.get('misterio'): SFX += [('riser_curto.mp3', s['t_nome'] - 0.9, .2), ('plim_brilho_magico.mp3', s['t_nome'], .3)]
    else: SFX.append(('pop_leve.mp3', s['t_nome'], .3))
    SFX += [('pop_leve.mp3', x['t'], .16) for x in s['notas']]
    SFX.append(('shine_brilho.mp3', s['lembra']['t'] if s['lembra'] else s['t_autoral'], .22))
    SFX += [('click_ui.mp3', r['t'], .15) for r in s['rods']]
SFX += [('whoosh_suave.mp3', GRUPO['t0'] - 0.05, .26), ('ding_notificacao.mp3', GRUPO['t_print'], .26), ('pop_leve.mp3', GRUPO['t_link'], .22),
        ('carimbo.mp3', GRUPO['t_slogan'], .26), ('whoosh_suave.mp3', FINAL['t0'] - 0.05, .26), ('shine_brilho.mp3', FINAL['t_ning'], .24)]

marc = set()
toks = [n(w['word']) for w in W]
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
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': j in marc} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, ITENS=ITENS, GRUPO=GRUPO, FINAL=FINAL, NTFUNDO=NTF, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_arabe_luxo.mp3', 'volume': 0.13},
           'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for s in ITENS: print(f"#{s['num']}  {s['t0']:6.2f}–{s['t1']:6.2f}  nome {s['t_nome']:6.2f}")
print('capa até', CAPA['fim'], '| grupo', GRUPO['t0'], '–', GRUPO['t1'], '| final', FINAL['t0'], '| FALA_FIM', FALA_FIM, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
