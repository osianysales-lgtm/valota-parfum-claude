# v107b — fixação de cada árabe (pergunta do Davi × resposta dela), 13 perfumes, começa pelo "encaixa"
# Uso: python3 montar.py [base]
import json, re, sys, subprocess, os, unicodedata
VEL = 1.1
H = os.path.expanduser('~/Downloads/')
SRC = {1: H + '1.MOV', 2: H + '2.MOV', 3: H + 'encaixamov.mov'}
V3 = '../davi-emocao-v3/falas/'
VB = '../davi-v107b/falas/'
SFX = '../../../biblioteca_audio/efeitos/'
FR_ = '../frascos/raw/'
L = {c: json.load(open(f'audio/c{c}.json')) for c in SRC}

# zoom (fator, x0, y0) no quadro 2160x3840, queixo fica no mesmo lugar
ZOOM = [(1.0, 0, 0), (1.12, 111, 214), (1.24, 201, 387)]

# vaz = onde a voz-guia tocou (início, fim) ; fala = início/fim reais da resposta (medidos pelo volume)
# zq/za = zoom da pergunta e da resposta (sempre diferentes; entre perfumes também)
P = [
 dict(k='elite', img=FR_ + 'elite.webp', marca='ARMAF', nome='Club de Nuit Elite', h=8, c=3,
      davi=V3 + '01_homem_eb469be6.mp3', vaz=(1.601, 8.961), q0=1.56, fala=(9.29, 12.74), pousa=11.26, zq=0, za=1,
      dcap=[("Bora testar?", 0.0), ("Quanto tempo fixa cada árabe?", 0.77), ("Eu falo o nome, você me diz as horas.", 3.01),
            ("Primeiro, <i>Club de Nuit Elite</i>!", 5.32)], ap=5.81),
 dict(k='pacific', img=FR_ + 'pacific.webp', marca='RAYHAAN', nome='Pacific Aura', h=6, c=3,
      davi=V3 + '02_homem_17e8ba4f.mp3', vaz=(13.967, 15.407), fala=(15.59, 18.20), pousa=16.92, zq=0, za=1,
      dcap=[("E o <i>Pacific Aura</i>?", 0.0)], ap=0.32),
 dict(k='bidaya', img=FR_ + 'bidaya.webp', marca='BIDAYA', nome='Vanilla', h=12, c=3,
      davi=V3 + '03_homem_fcdbbcb2.mp3', vaz=(20.391, 22.551), fala=(22.79, 26.00), pousa=24.84, zq=0, za=1,
      dcap=[("Agora um docinho,", 0.0), ("<i>Bidaya Vanilla</i>!", 1.26)], ap=1.26),
 dict(k='parfum', img=FR_ + 'parfum.webp', marca='ARMAF', nome='Club de Nuit Parfum', h=10, c=3,
      davi=V3 + '04_homem_6d3c93a1.mp3', vaz=(27.546, 29.465), fala=(30.00, 32.71), pousa=31.36, zq=0, za=1,
      dcap=[("<i>Club de Nuit Parfum</i>,", 0.0), ("esse eu quero ver!", 1.25)], ap=0.05),
 dict(k='asad', img=FR_ + 'asad.webp', marca='LATTAFA', nome='Asad Elixir', h=10, c=3,
      davi=V3 + '05_homem_fa594d37.mp3', vaz=(34.468, 35.588), fala=(36.55, 39.02), pousa=36.80, zq=0, za=1,
      dcap=[("E o <i>Asad Elixir</i>?", 0.0)], ap=0.2),
 dict(k='supremacy', img=FR_ + 'supremacy.webp', marca='AFNAN', nome="Supremacy Collector's Edition", h=8, c=1,
      davi=V3 + '07_homem_7988598d.mp3', vaz=(4.381, 7.101), fala=(7.36, 11.33), pousa=9.06, zq=0, za=1,
      dcap=[("Hmm, e o <i>Supremacy Collector's Edition</i>?", 0.0)], ap=0.56),
 dict(k='sillage', img=FR_ + 'sillage.png', marca='ARMAF', nome='Club de Nuit Sillage', h=6, c=1,
      davi=V3 + '08_homem_6c896709.mp3', vaz=(12.104, 13.304), fala=(14.13, 15.83), pousa=14.13, zq=0, za=2,
      dcap=[("<i>Club de Nuit Sillage</i>!", 0.0)], ap=0.0),
 dict(k='maahir', img=FR_ + 'maahir.webp', marca='LATTAFA', nome='Maahir Honor', h=6, c=1,
      davi=VB + '03_homem_d0297be0.mp3', vaz=(19.05, 20.41), q0=18.85, fala=(21.18, 23.62), pousa=22.58, zq=1, za=2,
      dcap=[("<i>Maahir Honor</i>?", 0.0)], ap=0.3),
 dict(k='iconic', img=FR_ + 'iconic_dark.webp', marca='ARMAF', nome='Club de Nuit Iconic', h=8, c=1,
      davi=V3 + '10_homem_44198104.mp3', vaz=(25.387, 27.067), fala=(27.38, 31.00), pousa=29.22, zq=0, za=1,
      dcap=[("E o <i>Club de Nuit Iconic</i>?", 0.0)], ap=0.15),
 dict(k='qahwa', img=FR_ + 'qahwa.webp', marca='LATTAFA', nome='Khamrah Qahwa', h=10, c=1,
      davi=V3 + '11_homem_ec99bab4.mp3', vaz=(32.057, 33.497), a0=33.38, fala=(33.55, 36.65), pousa=35.12, zq=0, za=1,
      dcap=[("<i>Khamrah Qahwa</i>!", 0.0)], ap=0.1),
 dict(k='kingdom', img=FR_ + 'kingdom.webp', marca='LATTAFA', nome='The Kingdom', h=8, c=1,
      davi=V3 + '12_homem_6a84fb57.mp3', vaz=(38.437, 40.277), fala=(40.92, 43.86), pousa=40.92, zq=0, za=1,
      dcap=[("<i>The Kingdom</i>?", 0.0)], ap=0.1),
 dict(k='fakhar', img=FR_ + 'fakhar.webp', marca='LATTAFA', nome='Fakhar Black', h=6, c=1,
      davi=V3 + '13_homem_1c0f33fa.mp3', vaz=(132.80, 133.86), fala=(135.02, 138.70), fim_seco=True, pousa=137.38, zq=0, za=1,
      dcap=[("<i>Fakhar Black</i>?", 0.0)], ap=0.0),
 # Oud: pergunta continua no 1.MOV (ela de mão no queixo), resposta no 2.MOV (sem o braço esticado do começo)
 dict(k='oud', img=FR_ + 'cdn_oud.png', marca='ARMAF', nome='Club de Nuit Oud', h=12, c=1,
      davi=V3 + '14_homem_0cc91c4a.mp3', vaz=(138.74, 141.38), q0=138.70, qfim=141.40, ca=2, fala=(3.32, 8.19), afim=9.10,
      pousa=5.08, zq=1, za=0, dcap=[("E agora o último!", 0.0), ("<i>Club de Nuit Oud</i>?", 1.27)], ap=1.2),
]

def q(t): return round(t * 30) / 30   # quadro inteiro
SEG = []
for n, p in enumerate(P):
    c = p['c']; ca = p.get('ca', c)
    q0 = p.get('q0', p['vaz'][0] - 0.20)
    a0 = max(p['fala'][0] - 0.12, p['vaz'][1] + 0.03) if ca == c else p['fala'][0] - 0.12
    a0 = p.get('a0', a0)
    if ca != c:
        qf = p['qfim']
    elif a0 - p['vaz'][1] > 0.45:
        qf = p['vaz'][1] + 0.30           # pausa longa: corta o silêncio (troca de zoom esconde)
    else:
        qf = a0
    a1 = p.get('afim', p['fala'][1] + (0.0 if p.get('fim_seco') else 0.20))
    SEG.append(dict(c=c, a=q(q0), b=q(qf), z=p['zq'], tipo='Q', p=n))
    SEG.append(dict(c=ca, a=q(a0), b=q(a1), z=p['za'], tipo='A', p=n))
acc = 0.0
for s in SEG:
    s['nf'] = round((s['b'] - s['a']) * 30); s['b'] = round(s['a'] + s['nf'] / 30, 4)
    s['pos'] = acc; acc += s['b'] - s['a']
DUR1 = acc; FIM = round(DUR1 / VEL, 3)

def x1(c, t, tipo=None, pn=None):
    for s in SEG:
        if s['c'] == c and s['a'] - 1e-3 <= t <= s['b'] + 1e-3 and (tipo is None or s['tipo'] == tipo) and (pn is None or s['p'] == pn):
            return s['pos'] + t - s['a']
    raise ValueError((c, t, tipo, pn))
def out(c, t, tipo=None, pn=None): return round(x1(c, t, tipo, pn) / VEL, 3)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

# onde o clipe limpo do Davi entra (tempo 1x da saída): alinhado com o vazamento, dentro da pergunta
def davi_t(n, p):
    s = SEG[2 * n]; return s['pos'] + max(0.0, p['vaz'][0] - s['a'])

# ---------- legendas ----------
FIX = {(1, 44): 'Bleu,', (1, 165): 'Dupe', (1, 167): 'Y', (1, 171): 'Laurent.', (1, 178): 'fácil.',
       (2, 6): 'Pô,', (2, 7): 'esse daí', (2, 12): 'pra',
       (3, 26): '8', (3, 36): '6', (3, 38): '6', (3, 52): '12', (3, 68): '10', (3, 70): '10', (3, 77): '10'}
def nrm(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
HORA = {'6', '8', '10', '12', 'horas', 'horinhas', 'meia'}
NOME = {'torino', '21', 'bleu', 'y', 'yves', 'saint', 'laurent', 'creed'}
CAP = []
for n, p in enumerate(P):
    t0 = davi_t(n, p); d = dur(p['davi'])
    for j, (txt, off) in enumerate(p['dcap']):
        s = t0 + off; e = t0 + p['dcap'][j + 1][1] if j + 1 < len(p['dcap']) else t0 + d + 0.10
        CAP.append(dict(s=round(s / VEL, 3), e=round(e / VEL, 3), html=txt, ele=1))
    sa = SEG[2 * n + 1]; ca = sa['c']
    W = []
    for i, w in enumerate(L[ca]):
        m = (w['s'] + w['e']) / 2
        if not (sa['a'] <= m <= sa['b']): continue
        txt = FIX.get((ca, i), w['w'])
        cls = 'h' if nrm(txt) in HORA else ('n' if nrm(txt) in NOME else '')
        W.append(dict(w=txt, s=out(ca, max(w['s'], sa['a']), 'A', n), e=out(ca, min(w['e'], sa['b']), 'A', n), cls=cls))
    G, cur = [], []
    for w in W:
        if cur:
            tx = ' '.join(x['w'] for x in cur + [w]); gap = w['s'] - cur[-1]['e']
            if len(tx) > 24 or len(cur) >= 4 or gap > 0.35 or (re.search(r'[.,?!]$', cur[-1]['w']) and len(' '.join(x['w'] for x in cur)) >= 12):
                G.append(cur); cur = []
        cur.append(w)
    if cur: G.append(cur)
    for k, g in enumerate(G):
        e = G[k + 1][0]['s'] if k + 1 < len(G) and G[k + 1][0]['s'] - g[-1]['e'] < 0.9 else g[-1]['e'] + 0.3
        CAP.append(dict(s=g[0]['s'], e=round(e, 3), html=' '.join(f"<b class={x['cls']}>{x['w']}</b>" if x['cls'] else x['w'] for x in g)))
CAP.sort(key=lambda c: c['s']); CAP[0]['s'] = 0.0
for a_, b_ in zip(CAP, CAP[1:]):
    if a_['e'] > b_['s']: a_['e'] = b_['s']
CAP[-1]['e'] = min(CAP[-1]['e'], FIM)

FR = []
for n, p in enumerate(P):
    sa = SEG[2 * n + 1]
    FR.append(dict(k=p['k'], img=p['img'], marca=p['marca'], nome=p['nome'], h=p['h'], n=n + 1,
                   ap=round((davi_t(n, p) + p['ap']) / VEL, 3), pousa=out(sa['c'], max(p['pousa'], sa['a']), 'A', n)))
TL = dict(fim=FIM, total=len(P), cap=CAP, fr=FR, capa=dict(s=0.0, e=FR[0]['ap'] - 0.05),
          cta=dict(s=out(2, 6.6, 'A', len(P) - 1), e=FIM))
json.dump(TL, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(SEG)} segmentos · 1x {DUR1:.2f}s → {VEL}x {FIM:.2f}s · {len(CAP)} legendas')
for s in SEG: print(f"  {P[s['p']]['k']:10} {s['tipo']} c{s['c']} {s['a']:7.2f}–{s['b']:7.2f} z{s['z']}  saída {s['pos']/VEL:6.2f}")
for f in FR: print(f"{f['k']:10} aparece {f['ap']:6.2f}  pousa {f['pousa']:6.2f}  ({f['h']} h)")

if 'base' in sys.argv:
    ins, fc = [], []
    for k, s in enumerate(SEG):
        ins += ['-ss', f"{s['a']:.3f}", '-t', f"{s['b'] - s['a'] + 0.2:.3f}", '-i', SRC[s['c']]]
        zf, x0, y0 = ZOOM[s['z']]
        crop = f'crop={round(2160 / zf)}:{round(3840 / zf)}:{x0}:{y0},' if zf != 1.0 else ''
        d = s['b'] - s['a']
        fc.append(f"[{k}:v]setpts=PTS-STARTPTS,fps=30,trim=end_frame={s['nf']},setpts=PTS-STARTPTS,{crop}scale=1080:1920:flags=lanczos,setsar=1,eq=contrast=1.05:saturation=1.08:gamma=1.02[v{k}]")
        fc.append(f"[{k}:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,atrim=0:{d:.3f},apad=whole_dur={d:.3f}[a{k}]")
    n = len(SEG)
    fc.append(''.join(f'[v{k}]' for k in range(n)) + f'concat=n={n}:v=1:a=0[vc]')
    fc.append(''.join(f'[a{k}]' for k in range(n)) + f'concat=n={n}:v=0:a=1[ela0]')
    # voz dela só nas respostas (perguntas = silêncio total), sem ruído
    mud = [(s['pos'], s['pos'] + s['b'] - s['a'] - 0.045) for s in SEG if s['tipo'] == 'Q']
    g = '*'.join(f"(1-clip(min(t-{a:.3f},{b:.3f}-t)/0.04+1,0,1))" for a, b in mud)
    fc.append(f"[ela0]highpass=f=80,afftdn=nr=20:nf=-48:tn=1,anlmdn=s=0.0008,volume='{g}':eval=frame,"
              f"agate=threshold=0.012:ratio=3:attack=5:release=180,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[ela]")
    extra = [(p['davi'], davi_t(n_, p), 1.0, 'v') for n_, p in enumerate(P)]
    for f in FR:
        extra.append((SFX + 'whoosh_suave.mp3', f['ap'] * VEL - 0.05, 0.20, 's'))
        extra.append((SFX + 'pop_leve.mp3', f['pousa'] * VEL + 0.55 * VEL, 0.40, 's'))
    dv, sx = [], []
    for j, (f, t, vol, kind) in enumerate(extra):
        ins += ['-i', f]; ms = max(0, round(t * 1000))
        fc.append(f'[{n + j}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,volume={vol},adelay={ms}|{ms},apad=whole_dur={DUR1:.3f}[x{j}]')
        (dv if kind == 'v' else sx).append(f'[x{j}]')
    fc.append(f"{''.join(dv)}amix=inputs={len(dv)}:normalize=0,atrim=0:{DUR1:.3f},loudnorm=I=-17:TP=-2:LRA=9,aresample=48000[davi]")
    fc.append(f"{''.join(sx)}amix=inputs={len(sx)}:normalize=0,atrim=0:{DUR1:.3f}[sfx]")
    fc.append(f"[ela][davi][sfx]amix=inputs=3:normalize=0,atrim=0:{DUR1:.3f},atempo={VEL},alimiter=limit=0.89,aformat=channel_layouts=stereo[a]")
    fc.append(f'[vc]setpts=PTS/{VEL},fps=30[v]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', 'base.mp4'], check=True)
    print('base.mp4 ok')
