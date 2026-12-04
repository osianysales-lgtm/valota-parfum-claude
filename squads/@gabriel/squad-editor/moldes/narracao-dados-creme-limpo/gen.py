# MOLDE NARRAÇÃO "DADOS" · CREME LIMPO (1º uso: v123 olfato homem × mulher, 04/12/2026)
# Pedido: "não deixa o layout poluído, faz com a cor creme". Regra do molde: UM visual por vez no centro,
# título fixo de 2 linhas (46 px, y 250), legenda ≤ 3 palavras/20 caracteres, fonte do estudo pequena (30 px).
# Fluxo: roteiro.txt + roteiro_voz.txt → tools/voz.js → cortar_pausas_energia.py (VEL=1.75) → filtro de ronco
#        → copiar fontes/ → python3 moldes/narracao-dados-creme-limpo/gen.py output/vN/ → daphne --quadros → plano → aprovar → daphne
# Âncoras por ÍNDICE de palavra (imprimir palavras_1x.json com índice antes). Para outro vídeo: trocar o bloco CONFIG e as cenas do template.
import json, sys, re, unicodedata, os
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75'))
W = json.load(open(P + 'palavras_1x.json'))['palavras']
def n(s): return re.sub(r'[^\w%]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def T(i): return round(W[i]['start'] / VEL, 3)
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.6, 2)

# ── CONFIG v123 ───────────────────────────────────────────────
CORTES = [('ufrj', 35), ('neuro', 53), ('fabrica', 90), ('natgeo', 100), ('nos', 129), ('rev', 140), ('mes', 183),
          ('hd', 227), ('chat', 252), ('equip', 270), ('premium', 312), ('variedade', 336), ('homem', 365), ('final', 382)]
HOOK_FIM = T(35)
CENA = {}
for k, (cid, i) in enumerate(CORTES):
    fim = T(CORTES[k + 1][1]) if k + 1 < len(CORTES) else END
    CENA[cid] = (T(i), fim)
K = dict(celulas=T(39), cinq=T(60), milhao=T(116), nos=T(136), ck=[T(165), T(170), T(175)], muda=T(200), ovul=T(209),
         alm=T(216), hd=T(245), b1=T(261), b2=T(268), percebe=T(284), querido=T(305), recl=T(356), notar=T(377), comenta=T(388))
# palavra falada → como aparece na legenda ('' = some)
DISP = {60: '50%', 61: '', 62: '', 103: '80', 115: '1,5', 117: '', 118: '', 142: '2019', 143: '', 144: '', 145: '',
        349: '50%', 350: '', 351: ''}
DEST = {'ufrj', '50%', '80', '15', 'milhao', '2019', 'nos', 'hd', 'premium', 'variedade', 'fabrica', 'tudo', 'nariz'}
# frase-chave sem efeito: "é você que tá no modo HD" (245–251)
CHAVE = (T(245) - 0.3, T(252))
SFX = [('whoosh_suave.mp3', T(35), .12), ('pop_leve.mp3', T(60), .16), ('whoosh_suave.mp3', T(100), .12),
       ('pop_leve.mp3', T(136), .16), ('click_ui.mp3', T(165), .14), ('click_ui.mp3', T(170), .14), ('click_ui.mp3', T(175), .14),
       ('ding_notificacao.mp3', T(261), .12), ('pop_leve.mp3', T(268), .14), ('whoosh_suave.mp3', T(336), .12),
       ('typing_teclado.mp3', T(388) + 0.4, .1)]
SFX = [s for s in SFX if not (CHAVE[0] <= s[1] <= CHAVE[1])]
# ───────────────────────────────────────────────────────────────
pal = []
for i, w in enumerate(W):
    d = DISP.get(i, re.sub(r'[“”"]', '', w['word']))
    if d == '': continue
    pal.append((i, d))
grupos = []; cur = []
for i, d in pal:
    cand = ' '.join([x[1] for x in cur] + [d])
    if cur and (len(cur) >= 3 or len(cand) > 20 or re.search(r'[.?!,:]$', cur[-1][1])): grupos.append(cur); cur = []
    cur.append((i, d))
grupos.append(cur)
LEG = []
for gi, g in enumerate(grupos):
    t1 = T(grupos[gi + 1][0][0]) if gi + 1 < len(grupos) else FALA_FIM + 0.3   # até a próxima legenda (sem buraco nas palavras escondidas)
    ps = [{'w': re.sub(r'[.,?!:]+$', '', d), 'h': False} for _, d in g]
    for p in ps:   # no máximo 1 destaque por legenda
        if n(p['w']) in DEST: p['h'] = True; break
    LEG.append({'t0': T(g[0][0]), 't1': t1, 'p': ps})
D = dict(CENA=CENA, K=K, HOOK_FIM=HOOK_FIM, END=END, FALA_FIM=FALA_FIM, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + 'index.html', 'w').write(html)
json.dump({'narracao': {'file': 'narracao_175_limpa.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/' + os.environ.get('TRILHA', 'trilha_ciencia_comica.mp3'), 'volume': 0.11},
           'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': t, 'volume': v} for a, t, v in SFX]},
          open(P + 'audio_map.json', 'w'), indent=1)
for k, (a, b) in CENA.items(): print(f'{k:10s} {a:6.2f} → {b:6.2f}')
print('END', END, 'legendas', len(LEG), 'sfx', len(SFX), 'maior legenda', max(len(' '.join(p['w'] for p in l['p'])) for l in LEG))
