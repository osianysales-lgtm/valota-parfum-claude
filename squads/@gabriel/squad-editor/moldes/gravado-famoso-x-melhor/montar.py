# v108 — FAMOSO × MELHOR (gravado): ela aponta "esse é o famoso… mas esse é melhor", cartões de vidro viram com o frasco.
# Uso (dentro de output/vN/edicao):  python3 <molde>/montar.py [base]
# Precisa: audio/c1.json (transcrever.py, large-v3-turbo) e pares.json (frascos + tempos no arquivo original).
import json, re, sys, subprocess, os, unicodedata
VEL = 1.1
CFG = json.load(open('pares.json'))
SRC = os.path.expanduser(CFG['src'])
SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../biblioteca_audio/efeitos/')
W = json.load(open('audio/c1.json'))
FX, FY = CFG.get('foco', [1120, 1860])            # ponto que fica parado no zoom (queixo), no quadro 2160x3840
ZF = [1.0, 1.1]

def q(t): return round(t * 30) / 30
SEG = []
for k, (a, b) in enumerate(CFG['manter']):
    SEG.append(dict(a=q(a), b=q(b), z=k % 2))
acc = 0.0
for s in SEG:
    s['nf'] = round((s['b'] - s['a']) * 30); s['b'] = round(s['a'] + s['nf'] / 30, 4)
    s['pos'] = acc; acc += s['b'] - s['a']
LIMPO = os.path.abspath(CFG['audio']) if CFG.get('audio') else None
CAUDA = CFG.get('cauda', 1.5)               # segura o último quadro (desfocado) com o CTA
DUR1 = acc; FALA = round(DUR1 / VEL, 3); FIM = round(FALA + CAUDA, 3)

def out(t):
    for s in SEG:
        if s['a'] - 1e-3 <= t <= s['b'] + 1e-3: return round((s['pos'] + t - s['a']) / VEL, 3)
    # caiu num trecho cortado: vai pro começo do próximo trecho
    for s in SEG:
        if s['a'] > t: return round(s['pos'] / VEL, 3)
    return FALA

# ---------- legenda (fala dela) ----------
FIX = CFG.get('fix', {})
def nrm(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
DEST = {'famoso', 'melhor', 'absurdo', 'luxo', 'conhecem', 'conhecidos', 'conheca'}
WS = []
for i, w in enumerate(W):
    # palavra entra uma vez, no 1º trecho em que aparece de verdade (o whisper marca início cedo)
    sg = next((s for s in SEG if min(w['e'], s['b']) - max(w['s'], s['a']) > min(0.08, (w['e'] - w['s']) / 2) or s['a'] <= w['s'] <= s['b']), None)
    if not sg: continue
    txt = FIX.get(str(i), w['w'])
    WS.append(dict(w=txt, s=out(max(w['s'], sg['a'])), e=out(min(w['e'], sg['b'])), cls='h' if nrm(txt) in DEST else ''))
G, cur = [], []
for w in WS:
    if cur:
        tx = ' '.join(x['w'] for x in cur + [w])
        if len(tx) > 22 or len(cur) >= 4 or w['s'] - cur[-1]['e'] > 0.35 or re.search(r'[.,?!]$', cur[-1]['w']):
            G.append(cur); cur = []
    cur.append(w)
if cur: G.append(cur)
CAP = []
for k, g in enumerate(G):
    e = G[k + 1][0]['s'] if k + 1 < len(G) and G[k + 1][0]['s'] - g[-1]['e'] < 0.9 else g[-1]['e'] + 0.35
    CAP.append(dict(s=g[0]['s'], e=round(e, 3), html=' '.join(f"<b class={x['cls']}>{x['w']}</b>" if x['cls'] else x['w'] for x in g)))
CAP[0]['s'] = 0.0
for a_, b_ in zip(CAP, CAP[1:]):
    if a_['e'] > b_['s']: a_['e'] = b_['s']
CAP[-1]['e'] = min(CAP[-1]['e'], FALA)

PAR = []
for n, p in enumerate(CFG['pares']):
    PAR.append(dict(n=n + 1, f=p['famoso'], m=p['melhor'],
                    tf=0.0 if n == 0 else out(p['tf']), tm=out(p['tm'])))
TL = dict(fim=FIM, fala=FALA, total=len(PAR), cap=CAP, par=PAR, cta=dict(s=FALA - 0.05, e=FIM),
          frdir='file://' + os.path.abspath(CFG.get('frascos', '../frascos/raw')) + '/')
json.dump(TL, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(SEG)} trechos · 1x {DUR1:.2f}s → {VEL}x {FIM:.2f}s · {len(CAP)} legendas')
for s in SEG: print(f"  {s['a']:6.2f}–{s['b']:6.2f} z{s['z']}  saída {s['pos']/VEL:6.2f}")
for p in PAR: print(f"  par {p['n']}  famoso {p['tf']:6.2f}  melhor {p['tm']:6.2f}  {p['f']['nome']} × {p['m']['nome']}")

if 'base' in sys.argv:
    ins, fc = [], []
    for k, s in enumerate(SEG):
        ins += ['-ss', f"{s['a']:.3f}", '-t', f"{s['b'] - s['a'] + 0.2:.3f}", '-i', SRC]
        f = ZF[s['z']]
        crop = f'crop={round(2160 / f)}:{round(3840 / f)}:{round(FX * (1 - 1 / f))}:{round(FY * (1 - 1 / f))},' if f != 1.0 else ''
        d = s['b'] - s['a']
        fc.append(f"[{k}:v]setpts=PTS-STARTPTS,fps=30,trim=end_frame={s['nf']},setpts=PTS-STARTPTS,{crop}scale=1080:1920:flags=lanczos,setsar=1,eq=contrast=1.04:saturation=1.06:gamma=1.01[v{k}]")
        fonte = f"[sp{k}]atrim={s['a']:.4f}:{s['b']:.4f}," if LIMPO else f"[{k}:a]atrim=0:{d:.3f},"
        fc.append(f"{fonte}asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,apad=whole_dur={d:.3f},atrim=0:{d:.3f},"
                  f"afade=t=in:d=0.015,afade=t=out:st={d - 0.015:.3f}:d=0.015[a{k}]")
    n = len(SEG)
    if LIMPO:   # áudio já limpo (limpar_audio.sh: ruído + eco) entra uma vez só e é fatiado nos mesmos trechos
        ins += ['-i', LIMPO]
        fc.insert(0, f"[{n}:a]asplit={n}" + ''.join(f'[sp{k}]' for k in range(n)))
        n_extra0 = n + 1
    else:
        n_extra0 = n
    fc.append(''.join(f'[v{k}]' for k in range(n)) + f'concat=n={n}:v=1:a=0[vc]')
    fc.append(''.join(f'[a{k}]' for k in range(n)) + f'concat=n={n}:v=0:a=1[ela0]')
    # limpeza: corta grave do ambiente, tira o chiado (perfil do ruído), suaviza, portão leve, compressão suave, volume padrão
    limpeza = "" if LIMPO else ("highpass=f=85,lowpass=f=15000,afftdn=nr=18:nf=-50:tn=1,anlmdn=s=0.0007,"
              "agate=threshold=0.010:ratio=2.5:attack=5:release=200,"
              "equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.4:g=2,")
    fc.append(f"[ela0]{limpeza}acompressor=threshold=0.09:ratio=2.5:attack=8:release=160:makeup=1.6,"
              "loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[ela]")
    extra = []
    for p in PAR:
        if p['n'] > 1: extra.append((SFX + 'whoosh_suave.mp3', p['tf'] * VEL - 0.04, 0.16))
        extra.append((SFX + 'pop_leve.mp3', p['tm'] * VEL + 0.08, 0.30))
        extra.append((SFX + 'shine_brilho.mp3', p['tm'] * VEL + 0.12, 0.10))
    sx = []
    for j, (f, t, vol) in enumerate(extra):
        ins += ['-i', f]; ms = max(0, round(t * 1000))
        fc.append(f'[{n_extra0 + j}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=mono,volume={vol},adelay={ms}|{ms},apad=whole_dur={DUR1:.3f}[x{j}]')
        sx.append(f'[x{j}]')
    fc.append(f"{''.join(sx)}amix=inputs={len(sx)}:normalize=0,atrim=0:{DUR1:.3f}[sfx]")
    fc.append(f"[ela][sfx]amix=inputs=2:normalize=0,atrim=0:{DUR1:.3f},atempo={VEL},apad=pad_dur={CAUDA},alimiter=limit=0.89,aformat=channel_layouts=stereo[a]")
    fc.append(f'[vc]setpts=PTS/{VEL},fps=30,tpad=stop_mode=clone:stop_duration={CAUDA}[v]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', 'base.mp4'], check=True)
    print('base.mp4 ok')
