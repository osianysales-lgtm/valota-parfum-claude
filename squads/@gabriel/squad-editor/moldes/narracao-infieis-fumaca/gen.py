# NARRAÇÃO "INFIÉIS" · FUMAÇA (1º uso: v110 "3 perfumes de infiéis 😈", 30/11/2026)
# Cópia fiel de reel curto (ref. DdEd4MbIp9_, ~13 s): chamada "3 PERFUMES / de infiéis 😈" → inserção de meme
# ("não me queima, por favor": foto do flagra com tarja preta + IDENTIDADE PRESERVADA + flashes de paparazzi + sirene âmbar/petróleo)
# → 1 frasco por fala nascendo da fumaça (fotos reais de fumaça em camadas, tingidas âmbar/creme) → coroa no "rei".
# Uso: VEL=1.75 python3 moldes/narracao-infieis-fumaca/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175.wav + fontes/ + fumaca/{amb,cre}{4,5,6,9}.jpg + fotos/flagra.jpg + frascos/*.png
import json, sys, re, unicodedata, os, subprocess
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75')); SUF = str(int(round(VEL * 100)))
FF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg')
GAP_T, GAP = 2.40, 0.55   # respiro depois de "favor" (silêncio real medido 2,31–2,52 s) pro meme durar ~1,4 s como na ref
W = json.load(open(P + 'palavras_1x.json'))['palavras']
def n(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
def ix(word, after=0):
    for i in range(after, len(W)):
        if n(W[i]['word']) == n(word): return i
    raise SystemExit('palavra não achada: ' + word)
def sh(t): return round(t + (GAP if t >= GAP_T else 0), 3)
def T(i): return sh(W[i]['start'] / VEL)
def A(word, after_word=None): return T(ix(word, ix(after_word) if after_word else 0))
FALA_FIM = sh(W[-1]['end'] / VEL); END = round(FALA_FIM + 1.3, 2)

subprocess.run([FF, '-y', '-v', 'error', '-i', P + f'narracao_{SUF}.wav', '-filter_complex',
  f'[0]atrim=0:{GAP_T},asetpts=PTS-STARTPTS[a];aevalsrc=0|0:d={GAP}:s=48000[s];[0]atrim={GAP_T},asetpts=PTS-STARTPTS[b];[a][s][b]concat=n=3:v=0:a=1[c]',
  '-map', '[c]', '-ar', '48000', '-ac', '2', P + f'narracao_{SUF}_gap.wav'], check=True)

MEME = dict(t0=A('Não'), t_tarja=A('queima'), t_selo=A('favor'), t1=A('Se') - 0.12,
            flashes=[A('Não') + d for d in (0.02, 0.16, 0.25)] + [A('favor') + d for d in (0.0, 0.2, 0.42, 0.58)])
ITENS = [
 dict(t0=MEME['t1'], t_nome=A('Le'), img='frascos/lemale.png', nome='LE MALE ELIXIR', marca='JEAN PAUL GAULTIER'),
 dict(t0=A('Coitada'), t_nome=A('9'), img='frascos/nightout.png', nome='9 PM NIGHT OUT', marca='AFNAN'),
 dict(t0=A('E', 'Out'), t_nome=A('Liquid'), img='frascos/liquidbrun_ltd.png', nome='LIQUID BRUN', marca='FRENCH AVENUE',
      t_ltd=A('Limited'), t_rei=A('rei')),
]
for k, s in enumerate(ITENS): s['t1'] = ITENS[k + 1]['t0'] if k + 1 < len(ITENS) else END + 1
CAPA = dict(fim=MEME['t0'], frascos=[x['img'] for x in ITENS])

NOMES_SEQ = ['le male elixir', '9 pm night out', 'liquid brun', 'limited edition', 'rei dos infiéis', 'infiéis', 'galinha e infiel']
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
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.4),
        'p': [{'w': re.sub(r'[.,?!]$', '', W[j]['word']), 'h': j in marc} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
for k in range(len(LEG) - 1): LEG[k]['t1'] = max(LEG[k]['t1'], min(LEG[k + 1]['t0'], LEG[k]['t1'] + 0.6))

SFX = [('../../biblioteca_audio/efeitos/spray_perfume.mp3', 0.05, .22),
       ('../../biblioteca_audio/efeitos/sirene_policia.mp3', MEME['t0'] - 0.05, .30),
       ('../../biblioteca_audio/efeitos/carimbo.mp3', MEME['t_tarja'], .45),
       ('../../biblioteca_audio/efeitos/carimbo.mp3', MEME['t_selo'] + 0.1, .40)]
SFX += [('../../biblioteca_audio/efeitos/flash_camera.mp3', t, .30) for t in MEME['flashes']]
for s in ITENS:
    SFX.append(('../../biblioteca_audio/efeitos/whoosh_rapido.mp3', s['t0'] - 0.12, .22))
    SFX.append(('../../biblioteca_audio/efeitos/shine_brilho.mp3', s['t_nome'] + 0.1, .14))
SFX += [('../../biblioteca_audio/efeitos/impact_grave.mp3', ITENS[2]['t_rei'] - 0.02, .40),
        ('../../biblioteca_audio/efeitos/plim_brilho_magico.mp3', ITENS[2]['t_rei'] + 0.05, .22)]

D = dict(CAPA=CAPA, MEME=MEME, ITENS=ITENS, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}_gap.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_trap_luxo_beat.mp3', 'volume': 0.22},
           'sfx': [{'file': a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('meme', MEME['t0'], '→', MEME['t1'], '| itens', [(x['t0'], x['t_nome']) for x in ITENS], '| rei', ITENS[2]['t_rei'], '| FALA_FIM', FALA_FIM, 'END', END, '| leg', len(LEG))
