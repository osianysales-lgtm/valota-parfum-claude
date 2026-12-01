# v112 · HAWAS CHROME "suco de manga" · avatar (0–19,9 s) + telão + narração · voz 1,5x
# Uso: python3 gen.py → index_150.html + audio_map_150.json
import json, re, unicodedata, os
P = os.path.dirname(os.path.abspath(__file__)) + '/'
VEL = 1.5
W = json.load(open(P + 'palavras_1x.json'))
W = W if isinstance(W, list) else W['palavras']
W = [dict(word=w['word'], start=w['start'] / VEL, end=w['end'] / VEL) for w in W]
def n(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
NW = [n(w['word']) for w in W]
def T(frase, depois=0.0):
    f = [n(x) for x in frase.split()]
    for i in range(len(W)):
        if W[i]['start'] >= depois - 0.01 and NW[i:i + len(f)] == f: return round(W[i]['start'], 3)
    raise SystemExit('não achei: ' + frase)

FIM = round(W[-1]['end'], 3); END = round(FIM + 1.8, 3)
K = dict(eleainda=T('E ele ainda'), segredo=T('segredo'), final=T('final'), arabe=T('árabe'), incenso=T('incenso'),
         ele=T('Ele se chama'), hawas=T('Hawas'), rasasi=T('Rasasi'), dois=T('dois mil'), abre=T('E já abre'),
         pessego=T('pêssego'), laranja=T('laranja'), frutas=T('frutas amarelas'), espremido=T('espremido'),
         meio=T('no meio'), manga=T('manga'), maracuja=T('maracujá'), fundo=T('no fundo'), almiscar=T('almíscar'),
         ambar=T('âmbar'), baunilha=T('baunilha'), porisso=T('Por isso'), dia=T('dia'), primavera=T('primavera'),
         verao=T('verão'), e_ai=T('e é aí'), comunidade=T('É que a comunidade'), erba=T('Erba'), mil1=T('mil e trezentos'),
         entao=T('Então, da próxima'), suco=T('suco de manga'), me=T('E me segue'), segue=T('segue'), dicas=T('dicas'))
K['segredo2'] = T('segredo', K['e_ai']); K['comeco'] = T('começo'); K['mil2'] = T('mil e trezentos', K['suco'])
AVFIM = round(W[NW.index('camisa')]['end'] + 0.05, 3)   # fim do trecho do avatar (≈19,95 s)
F = dict(avfim=AVFIM, cta=K['me'])

# legenda: troca "dois mil e vinte e seis" → 2026 e "mil e trezentos reais" → R$ 1.300
tok = []; i = 0
while i < len(W):
    if NW[i:i + 6] == ['dois', 'mil', 'e', 'vinte', 'e', 'seis']:
        tok.append({'w': '2026.', 's': W[i]['start'], 'e': W[i + 5]['end'], 'k': '2026'}); i += 6; continue
    if NW[i:i + 4] == ['mil', 'e', 'trezentos', 'reais']:
        tok.append({'w': 'R$ 1.300' + ('.' if W[i + 3]['word'].endswith('.') else ''), 's': W[i]['start'], 'e': W[i + 3]['end'], 'k': 'preco'}); i += 4; continue
    tok.append({'w': W[i]['word'], 's': W[i]['start'], 'e': W[i]['end'], 'k': NW[i]}); i += 1
DEST = {'frutado', 'bebendo', 'segredo', 'final', 'arabe', 'incenso', 'hawas', 'chrome', 'rasasi', '2026', 'pessego', 'laranja',
        'frutas', 'amarelas', 'manga', 'maracuja', 'almiscar', 'ambar', 'baunilha', 'dia', 'primavera', 'verao', 'erba', 'pura',
        'xerjoff', 'preco', 'suco', 'segue', 'perfumaria'}
def fase(t): return 'A' if t < K['eleainda'] - 0.01 else ('B' if t < AVFIM else 'C')
grupos, cur = [], []
for j, t in enumerate(tok):
    lim = 22 if fase(t['s']) == 'B' else 30
    cand = ' '.join([tok[x]['w'] for x in cur] + [t['w']])
    if cur and (len(cand) > lim or fase(t['s']) != fase(tok[cur[0]]['s']) or re.search(r'[.?!]$', tok[cur[-1]]['w'])
                or (re.search(r',$', tok[cur[-1]]['w']) and len(cand) > 14)):
        grupos.append(cur); cur = []
    cur.append(j)
grupos.append(cur)
LEG = []
for gi, g in enumerate(grupos):
    t0 = 0.0 if gi == 0 else tok[g[0]]['s']
    t1 = tok[grupos[gi + 1][0]]['s'] if gi + 1 < len(grupos) else FIM + 0.6
    LEG.append({'t0': round(t0, 3), 't1': round(t1, 3), 'f': fase(tok[g[0]]['s']),
                'p': [{'w': re.sub(r'[.?!,]$', '', tok[x]['w']), 'h': tok[x]['k'] in DEST} for x in g]})

# efeitos (sem música)
FX = [(0.9, 'plim_brilho_magico', .25),
      (K['eleainda'], 'whoosh_suave', .35), (K['segredo'], 'suspense_dun', .4), (K['final'] + .1, 'whoosh_rapido', .3),
      (K['arabe'], 'click_ui', .4), (K['incenso'] + .25, 'carimbo', .35), (K['hawas'], 'shine_brilho', .4),
      (K['dois'], 'ding_acerto', .3), (K['abre'], 'whoosh_suave', .3), (K['pessego'], 'pop_leve', .4),
      (K['laranja'], 'pop_leve', .4), (K['frutas'], 'pop_leve', .4), (K['espremido'], 'agua_splash', .35),
      (AVFIM, 'whoosh_suave', .35), (K['manga'], 'pop_leve', .4), (K['maracuja'], 'pop_leve', .4),
      (K['almiscar'], 'pop_leve', .4), (K['ambar'], 'pop_leve', .4), (K['baunilha'], 'pop_leve', .4),
      (K['porisso'], 'whoosh_suave', .3), (K['dia'], 'pop_leve', .4), (K['primavera'], 'pop_leve', .4), (K['verao'], 'pop_leve', .4),
      (K['segredo2'], 'suspense_dun', .4), (K['comeco'], 'cadeado_quebra', .4), (K['comunidade'], 'whoosh_suave', .3),
      (K['erba'], 'shine_brilho', .35), (K['mil1'], 'carimbo', .35), (K['entao'], 'whoosh_suave', .3),
      (K['entao'] + .25, 'vidro_tilintar', .25), (K['suco'], 'carimbo', .35), (K['mil2'], 'caixa_registradora', .3),
      (K['me'], 'whoosh_suave', .3), (K['segue'] + .45, 'click_ui', .45), (K['dicas'], 'ding_notificacao', .3)]
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s in sfx:
    if not os.path.exists(P + s['file']): raise SystemExit('efeito não existe: ' + s['file'])

D = dict(K=K, F=F, FIM=FIM, END=END, LEG=LEG)
html = open(P + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + 'index_150.html', 'w').write(html)
json.dump({'narracao': {'file': 'narracao_150.wav', 'volume': 1}, 'sfx': sfx}, open(P + 'audio_map_150.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| avatar até', AVFIM, '| legendas', len(LEG))
for k, v in K.items(): print(f'  {k:10s} {v}')
for g in LEG: print(g['f'], g['t0'], ' '.join(w['w'] for w in g['p']))
