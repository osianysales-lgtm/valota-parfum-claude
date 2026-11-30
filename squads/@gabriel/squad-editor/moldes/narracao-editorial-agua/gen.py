# NARRAÇÃO EDITORIAL ÁGUA · PETRÓLEO (30/11/2026 · v109 "5 árabes frescos pra assinatura até R$ 300")
# 1ª versão (água desenhada em canvas, bolhas, pílulas) foi REPROVADA: "muito amador, parece desenhado, cara de IA, quero algo elegante".
# Esta: foto REAL de água (luz de piscina, Commons) escurecida no petróleo em deriva lenta + véu/vinheta + luz de estúdio;
# frasco grande sobre um piso com fio âmbar e reflexo; número fino (Montserrat 100) + nome Gotham + marca espaçada em âmbar;
# "lembra o" em coluna editorial à direita; notas numa linha fina com pontos âmbar; brilho passa só dentro do vidro (máscara);
# troca = escurecida curta de cinema + entrada com desfoque. Sem bolha, sem onda desenhada, sem pílula, sem "?".
# Uso: VEL=1.75 python3 moldes/narracao-editorial-agua/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175.wav + fontes/ + fotos/agua.jpg + frascos/png/*.png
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
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.2, 2)
F = lambda x: 'frascos/png/' + x + '.png'
NB = lambda t0, *pares: [dict(txt=a, img=f'notas/{b}.png', t=round(t0 + 0.35 * k, 3)) for k, (a, b) in enumerate(pares)]
TODOS = [F('hawas'), F('urban'), F('fakhar'), F('dive'), F('immortal')]
NIVEL = 1010

CAPA = dict(fim=A('começando'), nivel=1170, l1='5 ÁRABES', l2='ASSINATURA', l3='DE ATÉ R$ 300',
            pill='e o nº 1 lembra um Louis Vuitton', t_pill=A('assinatura'), frascos=TODOS)
ITENS = [
 dict(num=5, t0=A('começando'), t_nome=A('Hawas'), img=F('hawas'), nome='HAWAS', marca='RASASI',
      notas=NB(A('Hawas') + 0.45, ('MAÇÃ', 'maca'), ('NOTAS MARINHAS', 'marinhas'), ('BERGAMOTA', 'bergamota')),
      lembra=dict(img=F('invictus'), nome='INVICTUS AQUA', marca='RABANNE', t=A('lembra', 'Hawas'))),
 dict(num=4, t0=A('Já'), t_nome=A('Club'), img=F('urban'), nome='CLUB DE NUIT<br>URBAN ELIXIR', marca='ARMAF',
      notas=NB(A('Club') + 0.3, ('BERGAMOTA', 'bergamota'), ('PIMENTA-ROSA', 'pimenta_rosa'), ('LAVANDA', 'lavanda')),
      lembra=dict(img=F('sauvage'), nome='SAUVAGE', marca='DIOR', t=A('lembra', 'Elixir'))),
 dict(num=3, t0=A('enquanto'), t_nome=A('Fakhar'), img=F('fakhar'), nome='FAKHAR BLACK', marca='LATTAFA',
      notas=NB(A('Fakhar') + 0.4, ('MAÇÃ', 'maca'), ('GENGIBRE', 'gengibre'), ('LAVANDA', 'lavanda')),
      lembra=dict(img=F('ysly'), nome='Y', marca='YVES SAINT LAURENT', t=A('lembra', 'Fakhar'))),
 dict(num=2, t0=A('Só'), pre='AGORA FICA SÉRIO', t_pre=A('agora', 'Só'), t_nome=A('9am'), img=F('dive'), nome='9AM DIVE', marca='AFNAN',
      notas=[dict(txt='MENTA', img='notas/menta.png', t=A('menta')), dict(txt='LIMÃO', img='notas/limao.png', t=A('limão')),
             dict(txt='MAÇÃ', img='notas/maca.png', t=round(A('limão') + 0.32, 3))],
      lembra=dict(img=F('bleu'), nome='BLEU DE CHANEL', marca='CHANEL', t=A('Bleu'), rotulo='a comunidade compara ao')),
 dict(num=1, t0=A('E', 'Chanel'), pre='O QUE EU GUARDEI', t_pre=A('guardei'), t_nome=A('Jean'), misterio=True, img=F('immortal'),
      nome='JEAN LOWE<br>IMMORTAL', marca='MAISON ALHAMBRA',
      notas=NB(A('Jean') + 0.45, ('TORANJA', 'toranja'), ('GENGIBRE', 'gengibre'), ('BERGAMOTA', 'bergamota')),
      lembra=dict(img=F('immensite'), nome="L'IMMENSITÉ", marca='LOUIS VUITTON', t=A('Louis'))),
]
FINAL = dict(t0=A('então', 'Immortal'), t_usa=A('usa'), t_cabeca=A('cabeça'), t_voce=A('você', 'cabeça'), frascos=TODOS)
CTA = dict(t0=A('quiser', None, -2),  # 'E se quiser' (A('E',…) pegaria o 'é' de 'é você')
           t_entra=A('entra'), t_whats=A('WhatsApp'), t_link=A('link'), t_segue=A('segue', 'bio'), frascos=TODOS)
NOMES_SEQ = ['hawas', 'invictus aqua', 'club de nuit urban elixir', 'sauvage', 'fakhar black', 'y', 'yves saint laurent', '9am dive',
             'bleu de chanel', 'louis vuitton', "l'immensité", 'jean lowe immortal', 'whatsapp', 'valota parfum', 'até trezentos reais']

fins = sorted([x['t0'] for x in ITENS] + [FINAL['t0']])
for s in ITENS: s['t1'] = min(b for b in fins if b > s['t0'])

# som discreto, sem efeito "bobinho": ambiente de água baixinho, whoosh suave nas trocas, brilho no vidro
SFX = [('agua_ondas.mp3', 0.0, .10), ('spray_perfume.mp3', 0.1, .16)]
for s in ITENS:
    SFX.append(('whoosh_suave.mp3', s['t0'] - 0.15, .18))
    if s.get('misterio'): SFX += [('riser_curto.mp3', s['t_nome'] - 0.9, .12), ('shine_brilho.mp3', s['t_nome'] + 0.05, .2)]
    else: SFX.append(('shine_brilho.mp3', s['t_nome'] + 0.35, .12))
    SFX.append(('vidro_tilintar.mp3', s['lembra']['t'], .09))
SFX += [('whoosh_suave.mp3', FINAL['t0'] - 0.15, .18), ('whoosh_suave.mp3', CTA['t0'] - 0.15, .18), ('ding_notificacao.mp3', CTA['t_segue'], .16)]

marc = set(); toks = [n(w['word']) for w in W]
for seq in NOMES_SEQ:
    p = [n(x) for x in seq.split()]
    for i in range(len(toks) - len(p) + 1):
        if toks[i:i + len(p)] == p: marc.update(range(i, i + len(p)))
grupos = []; cur = []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    if cur and (len(cand) > 18 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]$', '', W[j]['word']), 'h': j in marc} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, ITENS=ITENS, FINAL=FINAL, CTA=CTA, NIVEL=NIVEL, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for s in ITENS: print(f"#{s['num']}  {s['t0']:6.2f}–{s['t1']:6.2f}  nome {s['t_nome']:6.2f}")
print('capa até', CAPA['fim'], '| final', FINAL['t0'], '| cta', CTA['t0'], '| FALA_FIM', FALA_FIM, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
