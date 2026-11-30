# v100b — nova montagem: cortes + vídeo "encaixa" (notas) + 1.1x + linha do tempo
# Uso: python3 montar2.py [base]   (com "base" também renderiza base2.mp4)
import json, re, sys, subprocess, unicodedata
VEL = 1.1
D = '/Users/osianysales/Downloads/'
SRC = {1: D + 'lattafa1.MOV', 2: D + 'lattafa2.mov', 5: D + 'encaixa.mov', 3: D + 'lattafa3.MOV', 4: D + 'lattafa4.mov'}
L = {c: json.load(open(f'audio/l{c}.json')) for c in SRC}
def ws(c, i): return L[c][i]['s']
def we(c, i): return L[c][i]['e']

EDL = [  # (clipe, entrada, saída) em segundos do arquivo original
    (1, 0.0, 7.85), (1, 8.55, 28.6), (1, 29.95, 33.3),
    (2, 0.0, 3.3), (2, 10.2, 13.15),                                   # termina quando acaba de abrir
    (5, 0.0, 3.45), (5, 3.95, 27.1), (5, 28.2, 46.4), (5, 48.4, 55.2), (5, 57.2, 63.75),
    (3, ws(3, 7) - 0.08, ws(3, 168) - 0.03),                           # começa em "Gente, o cheiro é muito bom"
    (3, ws(3, 171) - 0.03, we(3, 182) + 0.35),                         # tira "vale, eu sempre," (gaguejo)
    (3, 101.6, ws(3, 292) - 0.05),                                     # tira caixa/frasco/especiado repetidos
    (3, 126.4, 130.2),                                                 # tira "não consigo pensar em outro…" (repete o dupe); corta antes de pausar a câmera
    (4, 0.0, 12.3),
]
# posição de cada segmento na saída (1x)
POS, acc = [], 0.0
for c, a, b in EDL: POS.append(acc); acc += b - a
DUR1 = acc; FIM = round(DUR1 / VEL, 3)

def out(c, t):
    for (cc, a, b), p in zip(EDL, POS):
        if cc == c and a - 1e-3 <= t <= b + 1e-3: return round((p + t - a) / VEL, 3)
    return None

FIX = {(1, 38): 'promo', (3, 69): 'dupe', (3, 109): 'hypado,', (3, 110): 'porque', (3, 111): '',
       (3, 124): 'R$ 134', (3, 125): '', (3, 126): '',
       (5, 23): 'tô aqui', (5, 41): 'noz-moscada,', (5, 42): '', (5, 51): 'camurça', (5, 58): 'cashmeran', (5, 115): '', (5, 116): ''}
W = []
for c, a, b in [(c, a, b) for c, a, b in EDL]:
    for i, w in enumerate(L[c]):
        if (c, i) == (3, 311): w = dict(w, s=126.45)   # 'é' real começa em 126,45 (medido)
        mid = (w['s'] + w['e']) / 2
        if not (a <= mid <= b): continue
        txt = FIX.get((c, i), w['w'])
        if txt == '': continue
        e = we(3, 126) if (c, i) == (3, 124) else (we(5, 42) if (c, i) == (5, 41) else w['e'])
        W.append(dict(w=txt, s=out(c, max(w['s'], a)), e=out(c, min(e, b)), c=c, i=i))

def n(s): return re.sub(r'[^\w$]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
HL = {'lattafa', 'dynasty', 'r$134', 'grupo', 'bio', 'original', 'assinatura', 'gengibre', 'bergamota', 'salvia', 'framboesa',
      'nozmoscada', 'cha', 'rooibos', 'camurca', 'cedro', 'cashmeran', 'ambar', 'esfumacado', 'compartilhavel'}
for k in range(len(W) - 2):
    if n(W[k]['w']) == 'vale' and n(W[k + 1]['w']) == 'o' and n(W[k + 2]['w']).startswith('frasco'):
        for j in range(3): W[k + j]['hl'] = 1; W[k + j]['vf'] = j
for w in W:
    if n(w['w']) in HL: w['hl'] = 1

G, cur = [], []
for w in W:
    if cur:
        txt = ' '.join(x['w'] for x in cur + [w]); gap = w['s'] - cur[-1]['e']
        junto = w.get('vf', 0) > 0 and len(txt) <= 30
        if (len(txt) > 22 or len(cur) >= 4 or gap > 0.32 or re.search(r'[.,?!]$', cur[-1]['w'])) and not junto:
            G.append(cur); cur = []
    if w.get('vf') == 0 and cur and len(' '.join(x['w'] for x in cur)) > 10:
        G.append(cur); cur = []
    cur.append(w)
G.append(cur)
CAP = []
for k, grp in enumerate(G):
    s = grp[0]['s'] if k else 0.0
    nxt = G[k + 1][0]['s'] if k + 1 < len(G) else 999
    e = nxt if nxt - grp[-1]['e'] < 0.9 else grp[-1]['e'] + 0.35
    CAP.append(dict(s=s, e=round(min(e, FIM), 3), html=' '.join(f"<b>{x['w']}</b>" if x.get('hl') else x['w'] for x in grp)))

def o(c, i, k='s'): return out(c, L[c][i][k])
F = lambda nome, rot, i: [nome, rot, o(5, i)]
EV = [
    dict(tipo='capa', s=0.0, e=o(1, 19) - 0.25),
    dict(tipo='nota', s=o(5, 32) - 0.1, e=o(5, 43) - 0.05, rot='NOTAS DE TOPO', fonte=1,
         fotos=[F('gengibre', 'Gengibre', 37), F('bergamota', 'Bergamota', 38), F('salvia', 'Sálvia', 39),
                F('framboesa', 'Framboesa', 40), F('nozmoscada', 'Noz-moscada', 41)]),
    dict(tipo='nota', s=o(5, 43), e=o(5, 52) - 0.05, rot='NOTAS DE CORAÇÃO',
         fotos=[F('rooibos', 'Chá de Rooibos', 48), F('camurca', 'Camurça', 51)]),
    dict(tipo='nota', s=o(5, 52), e=o(5, 62, 'e') + 1.4, rot='NOTAS DE BASE',
         fotos=[F('cedro', 'Cedro', 57), F('cashmeran', 'Cashmeran', 58), F('madeiraambar', 'Madeira de Âmbar', 60)]),
    dict(tipo='tag', s=o(3, 25) - 0.1, e=o(3, 31, 'e') + 0.6, rot='Perfume super', txt='COMPARTILHÁVEL', sub='feminino e masculino'),
    dict(tipo='preco', s=o(3, 124) - 0.1, e=o(3, 128, 'e') + 1.1),
    dict(tipo='selo', s=o(3, 180) - 0.05, e=o(3, 180) + 7.0, som=True),
    dict(tipo='cta', s=out(4, 0.0) + 0.3, e=FIM),
]
json.dump(dict(fim=FIM, cap=CAP, ev=EV), open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(EDL)} segmentos · 1x {DUR1:.2f}s → {VEL}x {FIM:.2f}s · {len(CAP)} legendas')
for e in EV: print(f"{e['tipo']:6} {e['s']:7.2f} → {e['e']:7.2f}")

if 'base' in sys.argv:
    ins, fc, cat = [], [], ''
    order = list(SRC)
    for c in order: ins += ['-hwaccel', 'videotoolbox', '-i', SRC[c]]
    for k, (c, a, b) in enumerate(EDL):
        x = order.index(c); d = b - a
        fc.append(f'[{x}:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=1080:1920,fps=30,setsar=1[v{k}]')
        fc.append(f'[{x}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04[a{k}]')
        cat += f'[v{k}][a{k}]'
    fc.append(f'{cat}concat=n={len(EDL)}:v=1:a=1[vc][ac]')
    fc.append(f'[vc]setpts=PTS/{VEL},fps=30[v]')
    fc.append(f'[ac]atempo={VEL},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', 'base.mp4'], check=True)
    print('base.mp4 ok')
