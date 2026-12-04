# NARRAÇÃO RANKING EM ESCADA · CREME (molde novo, 02/12/2026 · v118 "ranking de inspirados no Hacivat")
# Ref.: reel DeUX2hZMpK9 (talking head). Tela = texto EXATO da referência (pedido dela):
#   "Ranking de / inspirados" + frasco da grife no topo (título fixo, y 250+) · rodada em letra verde itálica
#   (SIMILARIDADE / FIXAÇÃO / CUSTO BENEFÍCIO) · escada 1º–4º à esquerda que vai enchendo do 4º ao 1º.
# À direita: frasco da vez grande + nome/marca; CTA do grupo no meio; placar das 3 rodadas no fim.
# Uso: VEL=1.75 python3 moldes/narracao-ranking-escada-creme/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175_limpa.wav + fontes/ + frascos/*.png + frascos/<grife>-card.png
# Pra outro ranking: trocar GRIFE, PERF, RODADAS (âncoras), CTA, FINAL e NOMES_SEQ.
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
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 1.6, 2)

GRIFE = dict(card='frascos/hacivat-card.png')
PERF = {
 'aldana':    dict(img='frascos/al-dana.png', nome='AL DANA', marca='LATTAFA'),
 'supremacy': dict(img='frascos/supremacy-noi.png', nome='SUPREMACY NOT ONLY INTENSE', marca='AFNAN'),
 'hawas':     dict(img='frascos/hawas-black.png', nome='HAWAS BLACK', marca='RASASI'),
 'emir':      dict(img='frascos/emir-noir.png', nome='EMIR NOIR', marca='RASASI'),
}
def R(nome, t0, itens): return dict(nome=nome, t0=t0, itens=[dict(pos=p, k=k, t=t) for p, k, t in itens])
RODADAS = [
 R('SIMILARIDADE', A('similaridade'), [(4, 'aldana', A('Al', 'similaridade')), (3, 'supremacy', A('Supremacy')),
                                       (2, 'hawas', A('Hawas')), (1, 'emir', A('Emir'))]),
 R('FIXAÇÃO', A('fixação'), [(4, 'aldana', A('Al', 'fixação')), (3, 'emir', A('Emir', 'fixação')),
                             (2, 'supremacy', A('Supremacy', 'fixação')), (1, 'hawas', A('Hawas', 'fixação'))]),
 R('CUSTO BENEFÍCIO', A('custo-benefício'), [(4, 'supremacy', A('Supremacy', 'custo-benefício')), (3, 'aldana', A('Al', 'custo-benefício')),
                                             (2, 'emir', A('Emir', 'custo-benefício')), (1, 'hawas', A('Hawas', 'custo-benefício'))]),
]
PREFERIDO = max(A('preferido', 'fixação'), A('Hawas', 'fixação'))  # o selo entra junto com o frasco (a fala diz 'preferido' logo antes do nome)
CTA = dict(t0=A('pra', 'pele'), t_link=A('link'), t_grupo=A('grupo'), t_slogan=A('original'))
FINAL = dict(t0=A('Então', 'motivo'), t_levou=A('levou', 'perdeu'), t_taca=A('taça'),
             linhas=[('SIMILARIDADE', 'emir'), ('FIXAÇÃO', 'hawas'), ('CUSTO BENEFÍCIO', 'hawas')])
NOMES_SEQ = ['hacivat', 'nishane', 'al dana', 'lattafa', 'supremacy not only intense', 'supremacy', 'afnan',
             'hawas black', 'rasasi', 'emir noir']

# fim de cada rodada = começo da próxima cena (rodada seguinte, CTA ou final)
marcos = sorted([r['t0'] for r in RODADAS] + [CTA['t0'], FINAL['t0']])
for r in RODADAS: r['t1'] = min(b for b in marcos if b > r['t0'])

SFX = [('whoosh_suave.mp3', 0.0, .05)]
for r in RODADAS:
    SFX.append(('whoosh_rapido.mp3', r['t0'] - 0.05, .08))
    for it in r['itens']:
        SFX.append(('plim_brilho_magico.mp3', it['t'], .10) if it['pos'] == 1 else ('pop_leve.mp3', it['t'], .14))
SFX += [('shine_brilho.mp3', PREFERIDO, .12), ('whoosh_suave.mp3', CTA['t0'] - 0.05, .05), ('ding_notificacao.mp3', CTA['t_link'], .12),
        ('whoosh_suave.mp3', FINAL['t0'] - 0.05, .05), ('plim_brilho_magico.mp3', FINAL['t_taca'], .10)]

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
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': j in marc} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(GRIFE=GRIFE, PERF=PERF, RODADAS=RODADAS, PREFERIDO=PREFERIDO, CTA=CTA, FINAL=FINAL, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}_limpa.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(max(0, t), 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for r in RODADAS: print(r['nome'], f"{r['t0']:6.2f}–{r['t1']:6.2f}", [(it['pos'], it['k'], it['t']) for it in r['itens']])
print('preferido', PREFERIDO, '| cta', CTA['t0'], '| final', FINAL['t0'], '| FALA_FIM', FALA_FIM, 'END', END, '| legendas', len(LEG), 'sfx', len(SFX))
