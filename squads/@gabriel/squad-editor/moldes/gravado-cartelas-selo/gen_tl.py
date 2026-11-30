# v100 Lattafa Dynasty — linha do tempo (legenda + cartelas + selo VALE O FRASCO)
# Uso: python3 gen_tl.py  → timeline.json
import json, re, unicodedata
OFF = {1: 0.0, 3: 41.905, 4: 173.512}
C2A, C2B_IN, C2B_OFF = 33.447, 10.2, 37.047 - 10.2   # clipe 2: 0–3.6 s e 10.2–15.06 s (corte do plástico)
L = {c: json.load(open(f'audio/l{c}.json')) for c in (1, 2, 3, 4)}

# correções da transcrição (clipe, índice) → texto ('' = remove)
FIX = {(1, 38): 'promo', (3, 69): 'dupe', (3, 109): 'hypado,', (3, 110): 'porque', (3, 111): '',
       (3, 124): 'R$ 134', (3, 125): '', (3, 126): ''}

W = []
for c in (1, 2, 3, 4):
    for i, w in enumerate(L[c]):
        txt = FIX.get((c, i), w['w'])
        if txt == '': continue
        s, e = w['s'], w['e']
        if c == 2:
            if s < 3.6: off = C2A
            elif s >= C2B_IN: off = C2B_OFF
            else: continue
        else: off = OFF[c]
        if (c, i) == (3, 124): e = L[3][126]['e']
        W.append(dict(w=txt, s=round(s + off, 3), e=round(e + off, 3), c=c, i=i))

def g(c, i, k='s'):  # tempo global da palavra i do clipe c
    return round(L[c][i][k] + OFF[c], 3)

def n(s): return re.sub(r'[^\w$]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
HL = {'lattafa', 'dynasty', 'citrico', 'cha', 'especiado', 'esfumacado', 'r$134', 'grupo', 'bio', 'original', 'assinatura'}
# "vale o frasco" sempre em destaque
for k in range(len(W) - 2):
    if n(W[k]['w']) == 'vale' and n(W[k + 1]['w']) == 'o' and n(W[k + 2]['w']).startswith('frasco'):
        for j in range(3): W[k + j]['hl'] = 1; W[k + j]['vf'] = j
for w in W:
    if n(w['w']) in HL: w['hl'] = 1

# grupos de legenda
G, cur = [], []
for k, w in enumerate(W):
    if cur:
        txt = ' '.join(x['w'] for x in cur + [w])
        gap = w['s'] - cur[-1]['e']
        junto = w.get('vf', 0) > 0 and len(txt) <= 30
        if (len(txt) > 22 or len(cur) >= 4 or gap > 0.35 or re.search(r'[.,?!]$', cur[-1]['w'])) and not junto:
            G.append(cur); cur = []
    if w.get('vf') == 0 and cur and len(' '.join(x['w'] for x in cur)) > 10:
        G.append(cur); cur = []   # "vale o frasco" começa grupo novo se o atual já está cheio
    cur.append(w)
G.append(cur)
CAP = []
for k, grp in enumerate(G):
    s = grp[0]['s'] if k else 0.0
    nxt = G[k + 1][0]['s'] if k + 1 < len(G) else 999
    e = nxt if nxt - grp[-1]['e'] < 1.0 else grp[-1]['e'] + 0.4
    CAP.append(dict(s=round(s, 3), e=round(min(e, 186.0), 3),
                    html=' '.join(f"<b>{x['w']}</b>" if x.get('hl') else x['w'] for x in grp)))

END = 186.0
EV = [
    dict(tipo='capa', s=0.0, e=g(1, 19) - 0.25),
    dict(tipo='selo', s=0.0, e=g(1, 19) - 0.25, som=False),
    dict(tipo='nota', s=g(3, 32) - 0.1, e=g(3, 47, 'e') + 0.6, rot='NOTAS DE SAÍDA', fotos=[['bergamota','Bergamota'],['gengibre','Gengibre'],['salvia','Sálvia']], fonte=1),
    dict(tipo='nota', s=g(3, 52) - 0.1, e=g(3, 55, 'e') + 3.0, rot='NOTAS DE CORAÇÃO', fotos=[['rooibos','Chá de Rooibos'],['camurca','Camurça']]),
    dict(tipo='preco', s=g(3, 124) - 0.1, e=g(3, 128, 'e') + 1.2),
    dict(tipo='selo', s=g(3, 151) - 0.05, e=g(3, 151) + 3.6, som=True),
    dict(tipo='selo', s=g(3, 180) - 0.05, e=g(3, 180) + 4.2, som=True),
    dict(tipo='nota', s=g(3, 245) - 0.1, e=g(3, 248, 'e') + 0.3, rot='NOTAS ESPECIADAS', fotos=[['nozmoscada','Noz-moscada'],['gengibre','Gengibre']]),
    dict(tipo='nota', s=g(3, 255) - 0.3, e=g(3, 264, 'e') + 0.3, rot='NOTAS DE FUNDO', fotos=[['cedro','Cedro'],['cashmeran','Cashmeran'],['madeiraambar','Madeira de Âmbar']]),
    dict(tipo='selo', s=g(3, 265) - 0.05, e=g(3, 265) + 3.6, som=True),
    dict(tipo='cta', s=OFF[4] + 0.3, e=END),
]
json.dump(dict(fim=END, cap=CAP, ev=EV), open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print(len(W), 'palavras ·', len(CAP), 'grupos')
for e in EV: print(f"{e['tipo']:6} {e['s']:7.2f} → {e['e']:7.2f}  {e.get('txt','')}")
for c in CAP[:12]: print(f"{c['s']:6.2f}-{c['e']:6.2f} {c['html']}")
