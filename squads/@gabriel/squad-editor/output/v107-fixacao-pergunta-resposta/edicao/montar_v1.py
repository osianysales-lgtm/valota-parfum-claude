# v107 — fixação de cada árabe (pergunta do Davi × resposta dela)
# Uso: python3 montar.py [base]   ("base" renderiza base.mp4 com áudio limpo + voz do Davi + SFX)
import json, re, sys, subprocess, os, unicodedata
VEL = 1.1
H = os.path.expanduser('~/Downloads/')
SRC = {1: H + '1.MOV', 2: H + '2.MOV'}
V3 = '../davi-emocao-v3/falas/'
VB = '../davi-v107b/falas/'
SFX = '../../../biblioteca_audio/efeitos/'
L = {c: json.load(open(f'audio/c{c}.json')) for c in SRC}

# zoom alternado a cada perfume (esconde o corte): (fator, x0, y0) no quadro 2160x3840
ZOOM = [(1.0, 0, 0), (1.12, 111, 214)]

# cada perfume: pergunta (Q) e resposta (A) em tempos do arquivo original
P = [
 dict(k='supremacy', img='../frascos/raw/supremacy.webp', marca='AFNAN', nome="Supremacy Collector's Edition", h=8,
      Q=(1, 0.00, 7.32), davi=(VB + '01_homem_0fbdca78.mp3', 0.03), tempo=1.04, ap=0.03 + 4.93 / 1.04, mudo=(0.0, 7.56),
      A=(1, 7.32, 11.36), pousa=9.06,
      dcap=[("Bora testar?", 0.0), ("Quanto tempo fixa cada árabe?", 0.69), ("Eu falo o nome, você me diz as horas.", 2.9),
            ("Primeiro, <i>Supremacy Collector's Edition</i>!", 4.93)]),
 dict(k='sillage', img='../frascos/raw/sillage.png', marca='ARMAF', nome='Club de Nuit Sillage', h=6,
      Q=(1, 11.90, 13.60), davi=(V3 + '08_homem_6c896709.mp3', 12.104), ap=12.104, mudo=(11.95, 13.42),
      A=(1, 13.60, 16.15), pousa=13.72, dcap=[("<i>Club de Nuit Sillage</i>!", 0.0)]),
 dict(k='maahir', img='../frascos/raw/maahir.webp', marca='LATTAFA', nome='Maahir Honor', h=6,
      Q=(1, 18.85, 20.74), davi=(VB + '03_homem_d0297be0.mp3', 19.05), ap=19.05 + 0.3, mudo=(18.28, 20.52),
      A=(1, 20.74, 23.66), pousa=22.58, dcap=[("<i>Maahir Honor</i>?", 0.0)]),
 dict(k='iconic', img='../frascos/raw/blue_iconic.png', marca='ARMAF', nome='Club de Nuit Iconic', h=8,
      Q=(1, 25.20, 27.22), davi=(V3 + '10_homem_44198104.mp3', 25.387), ap=25.387 + 0.15, mudo=(25.30, 27.16),
      A=(1, 27.22, 31.12), pousa=29.22, dcap=[("E o <i>Club de Nuit Iconic</i>?", 0.0)]),
 dict(k='qahwa', img='../frascos/raw/qahwa.webp', marca='LATTAFA', nome='Khamrah Qahwa', h=10,
      Q=(1, 31.85, 33.42), davi=(V3 + '11_homem_ec99bab4.mp3', 32.057), ap=32.057 + 0.1, mudo=(31.95, 33.40),
      A=(1, 33.42, 36.80), pousa=35.12, dcap=[("<i>Khamrah Qahwa</i>!", 0.0)]),
 dict(k='kingdom', img='../frascos/raw/kingdom.webp', marca='LATTAFA', nome='The Kingdom', h=8,
      Q=(1, 38.25, 40.45), davi=(V3 + '12_homem_6a84fb57.mp3', 38.437), ap=38.437 + 0.1, mudo=(38.30, 40.38),
      A=(1, 40.45, 43.95), pousa=40.56, dcap=[("<i>The Kingdom</i>?", 0.0)]),
 dict(k='fakhar', img='../frascos/raw/fakhar.webp', marca='LATTAFA', nome='Fakhar Black', h=6,
      Q=(1, 132.55, 134.80), davi=(V3 + '13_homem_1c0f33fa.mp3', 132.80), ap=132.80, mudo=(132.58, 134.30),
      A=(1, 134.80, 138.70), pousa=137.38, dcap=[("<i>Fakhar Black</i>?", 0.0)]),
 dict(k='oud', img='../frascos/raw/cdn_oud.png', marca='ARMAF', nome='Club de Nuit Oud', h=12,
      Q=(2, 0.00, 3.26), davi=(V3 + '14_homem_0cc91c4a.mp3', 0.10), ap=0.10 + 1.2, mudo=(0.0, 3.06),
      A=(2, 3.26, 10.70), pousa=5.08, dcap=[("E agora o último!", 0.0), ("<i>Club de Nuit Oud</i>?", 1.27)]),
]

# segmentos (ordem da saída) + zoom por perfume
SEG = []
for n, p in enumerate(P):
    z = n % 2
    SEG.append(dict(c=p['Q'][0], a=p['Q'][1], b=p['Q'][2], z=z))
    SEG.append(dict(c=p['A'][0], a=p['A'][1], b=p['A'][2], z=z))
acc = 0.0
for s in SEG:
    s['nf'] = round((s['b'] - s['a']) * 30); s['b'] = round(s['a'] + s['nf'] / 30, 4)   # duração em quadros inteiros
    s['pos'] = acc; acc += s['b'] - s['a']
DUR1 = acc; FIM = round(DUR1 / VEL, 3)

def x1(c, t):  # tempo de saída em 1x
    for s in SEG:
        if s['c'] == c and s['a'] - 1e-3 <= t <= s['b'] + 1e-3: return s['pos'] + t - s['a']
    raise ValueError((c, t))
def out(c, t): return round(x1(c, t) / VEL, 3)

def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

# ---------- legendas ----------
FIX = {(1, 44): 'Bleu,', (1, 165): 'Dupe', (1, 167): 'Y', (1, 171): 'Laurent.', (1, 178): 'fácil.',
       (2, 6): 'Pô,', (2, 7): 'esse daí', (2, 12): 'pra'}
def nrm(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
HORA = {'6', '8', '10', '12', 'horas', 'horinhas', 'meia'}
NOME = {'torino', '21', 'bleu', 'y', 'yves', 'saint', 'laurent'}
CAP = []
for p in P:
    c = p['davi'][0]; t0 = x1(p['Q'][0], p['davi'][1]); tp = p.get('tempo', 1.0); d = dur(c) / tp
    for j, (txt, off) in enumerate(p['dcap']):
        s = t0 + off / tp; e = t0 + p['dcap'][j + 1][1] / tp if j + 1 < len(p['dcap']) else t0 + d + 0.12
        CAP.append(dict(s=round(max(0, s) / VEL, 3) if CAP else 0.0, e=round(e / VEL, 3), html=txt, ele=1))
    ca, a, b = p['A']
    W = []
    for i, w in enumerate(L[ca]):
        m = (w['s'] + w['e']) / 2
        if not (a <= m <= b): continue
        txt = FIX.get((ca, i), w['w'])
        cls = 'h' if nrm(txt) in HORA else ('n' if nrm(txt) in NOME else '')
        W.append(dict(w=txt, s=out(ca, max(w['s'], a)), e=out(ca, min(w['e'], b)), cls=cls))
    G, cur = [], []
    for w in W:
        if cur:
            tx = ' '.join(x['w'] for x in cur + [w]); gap = w['s'] - cur[-1]['e']
            if len(tx) > 24 or len(cur) >= 4 or gap > 0.35 or re.search(r'[.,?!]$', cur[-1]['w']):
                G.append(cur); cur = []
        cur.append(w)
    if cur: G.append(cur)
    for k, g in enumerate(G):
        e = G[k + 1][0]['s'] if k + 1 < len(G) and G[k + 1][0]['s'] - g[-1]['e'] < 0.9 else g[-1]['e'] + 0.3
        CAP.append(dict(s=g[0]['s'], e=round(e, 3), html=' '.join(f"<b class={x['cls']}>{x['w']}</b>" if x['cls'] else x['w'] for x in g)))
# sem sobreposição
CAP.sort(key=lambda c: c['s'])
for a_, b_ in zip(CAP, CAP[1:]):
    if a_['e'] > b_['s']: a_['e'] = b_['s']
CAP[-1]['e'] = min(CAP[-1]['e'], FIM)

FR = [dict(k=p['k'], img=p['img'], marca=p['marca'], nome=p['nome'], h=p['h'],
           ap=out(p['Q'][0], p['ap']), pousa=out(p['A'][0], p['pousa'])) for p in P]
ult = P[-1]
TL = dict(fim=FIM, cap=CAP, fr=FR,
          capa=dict(s=0.0, e=FR[0]['ap'] - 0.05),
          cta=dict(s=out(2, 6.5), e=FIM))
json.dump(TL, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(SEG)} segmentos · 1x {DUR1:.2f}s → {VEL}x {FIM:.2f}s · {len(CAP)} legendas')
for f in FR: print(f"{f['k']:10} aparece {f['ap']:6.2f}  pousa {f['pousa']:6.2f}  ({f['h']} h)")

if 'base' in sys.argv:
    ins, fc, cat = [], [], ''
    for k, s in enumerate(SEG):
        ins += ['-ss', f"{s['a']:.3f}", '-t', f"{s['b'] - s['a'] + 0.2:.3f}", '-i', SRC[s['c']]]
        zf, x0, y0 = ZOOM[s['z']]
        crop = f'crop={round(2160 / zf)}:{round(3840 / zf)}:{x0}:{y0},' if zf != 1.0 else ''
        d = s['b'] - s['a']
        fc.append(f"[{k}:v]setpts=PTS-STARTPTS,fps=30,trim=end_frame={s['nf']},setpts=PTS-STARTPTS,{crop}scale=1080:1920:flags=lanczos,setsar=1,eq=contrast=1.04:saturation=1.06[v{k}]")
        fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,atrim=0:{d:.3f},apad=whole_dur={d:.3f}[a{k}]")
    n = len(SEG)
    fc.append(''.join(f'[v{k}]' for k in range(n)) + f'concat=n={n}:v=1:a=0[vc]')
    fc.append(''.join(f'[a{k}]' for k in range(n)) + f'concat=n={n}:v=0:a=1[ela0]')
    # voz dela: limpa ruído + silencia o áudio-guia que vazou (rampas de 40 ms)
    mud = [(x1(p['Q'][0], p['Q'][1]), x1(p['Q'][0], p['Q'][2]) - 0.045) for p in P]
    g = '*'.join(f"(1-clip(min(t-{a:.3f},{b:.3f}-t)/0.04+1,0,1))" for a, b in mud)
    fc.append(f"[ela0]highpass=f=80,afftdn=nr=20:nf=-48:tn=1,anlmdn=s=0.0008,volume='{g}':eval=frame,"
              f"agate=threshold=0.012:ratio=3:attack=5:release=180,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[ela]")
    # voz do Davi + efeitos
    extra = []
    for p in P:
        extra.append((p['davi'][0], x1(p['Q'][0], p['davi'][1]), p.get('tempo', 1.0), 'v'))
    for f in FR:
        extra.append((SFX + 'whoosh_suave.mp3', f['ap'] * VEL - 0.05, 0.22, 's'))
        extra.append((SFX + 'pop_leve.mp3', f['pousa'] * VEL + 0.55 * VEL, 0.42, 's'))
    dv, sx = [], []
    for j, (f, t, vol, kind) in enumerate(extra):
        ins += ['-i', f]; ms = max(0, round(t * 1000))
        ef = f'atempo={vol}' if kind == 'v' else f'volume={vol}'
        fc.append(f'[{n + j}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,{ef},adelay={ms}|{ms},apad=whole_dur={DUR1:.3f}[x{j}]')
        (dv if kind == 'v' else sx).append(f'[x{j}]')
    fc.append(f"{''.join(dv)}amix=inputs={len(dv)}:normalize=0,atrim=0:{DUR1:.3f},loudnorm=I=-17:TP=-2:LRA=9,aresample=48000[davi]")
    fc.append(f"{''.join(sx)}amix=inputs={len(sx)}:normalize=0,atrim=0:{DUR1:.3f}[sfx]")
    fc.append(f"[ela][davi][sfx]amix=inputs=3:normalize=0,atrim=0:{DUR1:.3f},atempo={VEL},alimiter=limit=0.89,aformat=channel_layouts=stereo[a]")
    fc.append(f'[vc]setpts=PTS/{VEL},fps=30[v]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', 'base.mp4'], check=True)
    print('base.mp4 ok')
