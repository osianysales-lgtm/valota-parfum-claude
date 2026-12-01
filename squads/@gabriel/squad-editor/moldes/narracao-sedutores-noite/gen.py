# MOLDE "SEDUTORES · NOITE" (1º uso: v111 "Perfumes sedutores para quem tá sem grana", 30/11/2026)
# Ref.: reel @albertokouty DcWY92kDVa5 (talking head). Pedido: igual, "do meu jeitinho", clima do tema, fotos, NOTAS NO FUNDO.
# Visual: noite petróleo com bokeh âmbar de VÍDEO REAL (Mixkit 18111) + notas do perfume flutuando em 3 profundidades
# + frasco nasce como SILHUETA (contorno âmbar) e acende no nome, com CLARÃO de luz real (Mixkit 48011) por cima.
# Cada perfume: chip "01 · O CAFAJESTE" · nome · marca · "A PARTIR DE R$" · notas faladas pipocam (foto + nome) na coluna da esquerda
# · 1 foto de cena em card inclinado · carimbos das piadas. Frasco desliza pra direita quando a esquerda tem conteúdo.
# Uso: VEL=1.75 python3 moldes/narracao-sedutores-noite/gen.py output/vN/
# Precisa na pasta: palavras_1x.json + narracao_175.wav + roteiro.txt + fontes/ + frascos/ + notas/ + fotos/ + luz/{bokeh,leak}.mp4
import json, re, unicodedata, os, sys, struct, random, subprocess
M = os.path.dirname(os.path.abspath(__file__)) + '/'
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75')); SUF = str(int(round(VEL * 100)))
FF = M + '../../node_modules/@ffmpeg-installer/darwin-arm64/ffmpeg'
ADI = 0.08
W = json.load(open(P + 'palavras_1x.json'))['palavras']
W = [dict(word=w['word'], start=w['start'] / VEL, end=w['end'] / VEL) for w in W]
ROT = open(P + 'roteiro.txt').read().split()
assert len(ROT) == len(W), (len(ROT), len(W))
for w, r in zip(W, ROT): w['word'] = r
def n(s): return re.sub(r'[^\w]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
NW = [n(w['word']) for w in W]
def ix(frase, depois=0.0):
    f = [n(x) for x in frase.split()]
    for i in range(len(W)):
        if W[i]['start'] >= depois - 0.01 and NW[i:i + len(f)] == f: return i
    raise SystemExit('não achei: ' + frase)
def T(frase, depois=0.0): return round(max(0, W[ix(frase, depois)]['start'] - ADI), 3)
def png_ar(p):
    with open(p, 'rb') as f: f.read(16); w, h = struct.unpack('>II', f.read(8))
    return round(w / h, 4)
FIM = round(W[-1]['end'], 3); END = round(FIM + 1.4, 3)

# ---------------- âncoras ----------------
S = dict(capa=0, aviso=T('Só te peço'), p1=T('Começando por'), p2=T('O próximo'), p3=T('His Confession'),
         p4=T('E claro que'), ponte=T('Sem grana, mas'), cta=T('Quer esses perfumes'))
ORD = ['capa', 'aviso', 'p1', 'p2', 'p3', 'p4', 'ponte', 'cta']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}
K = dict(mod=T('usa essa lista'), mal=T('Se você tá'), pula=T('pula esse'), avisei=T('avisei'), cheiroso=T('Eu tô aqui'),
         orig=T('originais'), preco=T('preço bom'), entra=T('Entra no meu'), link=T('link tá'), segue=T('segue a Valota'))

# ---------------- perfumes ----------------
# notas: (arquivo em notas/ ou None = brilho de almíscar, rótulo, frase, depois-de)
PERF = [
 dict(k='p1', img='shiyaaka', nome='SHIYAAKA SHADOW', marca='KHADLAJ', preco='279', papel='O CAFAJESTE', tn=T('Shiyaaka'),
      foto=dict(src='fotos/f001.jpg', pos='50% 30%', t0=T('Concorda comigo'), t1=T('Ele abre com')),
      notas=[[('toranja', 'TORANJA', 'toranja'), ('pimenta_rosa', 'PIMENTA-ROSA', 'pimenta-rosa'), ('lavanda', 'LAVANDA', 'lavanda')],
             [('ambar', 'ÂMBAR', 'âmbar que'), ('patchouli', 'PATCHOULI', 'patchouli'), ('musgo', 'MUSGO', 'musgo'), (None, 'ALMÍSCAR', 'almíscar que')]],
      fimnotas=T('Versátil'),
      carimbos=[('DÁ BRIGA NO TRABALHO', T('brigas'), None, 'ama')]),
 dict(k='p2', img='ana', nome='ANA ABIYEDH', marca='LATTAFA', preco='274', papel='O NAMORADO', tn=T('Ana Abiyedh'),
      foto=dict(src='fotos/f101.jpg', pos='45% 40%', t0=T('quer namorar'), t1=T('É compartilhável')),
      notas=[[(None, 'ALMÍSCAR', 'almíscar com'), ('baunilha', 'BAUNILHA', 'baunilha, pera'), ('pera', 'PERA', 'pera e'), ('bergamota', 'CÍTRICO', 'toque cítrico')]],
      fimnotas=T('Agora, pelo'),
      carimbos=[('CHEIRO DE ABRAÇO', T('Cheiro de abraço'), T('Agora, pelo'), 'cre'), ('NÃO VAI ILUDIR NINGUÉM', T('não vai usar'), None, 'ama')]),
 dict(k='p3', img='his', nome='HIS CONFESSION', marca='LATTAFA', preco='251', papel='O DO ENCONTRO', tn=T('His Confession'),
      foto=dict(src='fotos/f202.jpg', pos='50% 50%', t0=T('É pra encontro'), t1=T('Extremamente sedutor')),
      notas=[[('baunilha', 'BAUNILHA', 'baunilha com canela'), ('canela', 'CANELA', 'canela e'), ('iris', 'ÍRIS', 'íris')]],
      fimnotas=T('Não é perfume de festa'),
      carimbos=[('NÃO É DE BALADA', T('Não é perfume de festa'), T('É pra encontro'), 'cre'), ('EXTREMAMENTE SEDUTOR', T('Extremamente sedutor'), None, 'ama')]),
 dict(k='p4', img='kingdom', nome='THE KINGDOM', marca='LATTAFA', preco='268', papel='O CORINGA', tn=T('The Kingdom'),
      foto=dict(src='fotos/f304.jpg', pos='50% 50%', t0=T('Pra chamar atenção'), t1=T('Sem grana, mas')),
      notas=[[('lavanda', 'LAVANDA', 'lavanda e menta'), ('menta', 'MENTA', 'menta que'), ('baunilha', 'BAUNILHA', 'baunilha maravilhosa'), ('tabaco', 'TABACO', 'tabaco')]],
      fimnotas=T('Pra chamar atenção'),
      carimbos=[('ENCONTRO? VAI MAIS LEVE', T('Num encontro'), None, 'cre')]),
]
for p in PERF:
    t0 = S[p['k']]; t1 = FIMC[p['k']]
    grupos = []
    for gi, g in enumerate(p['notas']):
        itens = []
        for j, (img, lab, fr) in enumerate(g):
            itens.append(dict(img=img, lab=lab, t=T(fr, t0), slot=j))
        g1 = (T(p['notas'][gi + 1][0][2], t0) if gi + 1 < len(p['notas']) else p['fimnotas'])
        grupos.append(dict(itens=itens, t1=g1))
    p['grupos'] = grupos; del p['notas']
    car = []
    for i, (txt, ta, tb, cor) in enumerate(p['carimbos']):
        car.append(dict(txt=txt, t0=ta, t1=tb if tb else t1, cor=cor))
    p['carimbos'] = car

# ---------------- fundo de notas (3 profundidades, por cena) ----------------
NOTAS_CENA = {'capa': ['baunilha', 'lavanda', 'canela', 'toranja', 'tabaco', 'iris', 'pera', 'pimenta_rosa'],
              'aviso': ['incenso', 'baunilha', 'canela', 'tabaco', 'ambar'],
              'p1': ['toranja', 'pimenta_rosa', 'lavanda', 'ambar', 'patchouli', 'musgo'],
              'p2': ['baunilha', 'pera', 'bergamota', 'laranja'],
              'p3': ['baunilha', 'canela', 'iris', 'incenso', 'tonka', 'ambar'],
              'p4': ['lavanda', 'menta', 'baunilha', 'tabaco', 'tonka'],
              'ponte': ['baunilha', 'canela', 'lavanda', 'pera', 'tabaco', 'iris'],
              'cta': ['baunilha', 'canela', 'lavanda', 'pera', 'tabaco', 'iris', 'toranja']}
SLOTS = [(140, 300, 170, 0), (950, 280, 160, 0), (300, 560, 140, 0), (800, 520, 150, 0), (90, 880, 180, 0), (990, 840, 170, 0),
         (170, 1240, 160, 0), (930, 1220, 160, 0), (540, 1720, 190, 0), (620, 250, 140, 0),
         (90, 600, 270, 1), (990, 1080, 250, 1), (110, 1600, 280, 1), (970, 1660, 260, 1),
         (-60, 120, 560, 2), (1140, 1820, 600, 2)]
rng = random.Random(111)
NOTAS = []
for k in ORD:
    lst = NOTAS_CENA[k]; off = rng.randrange(len(lst)); alt = rng.random() < .5
    for j, (x, y, s, d) in enumerate(SLOTS):
        if d == 2 and alt: x = 1080 - x
        NOTAS.append(dict(k=k, img=lst[(j + off) % len(lst)], x=x + rng.randint(-30, 30), y=y + rng.randint(-30, 30),
                          s=round(s * rng.uniform(.88, 1.12)), d=d, r=rng.randint(-25, 25), ph=round(rng.uniform(0, 6.28), 2),
                          t0=S[k], t1=FIMC[k]))

AR = {f[:-4]: png_ar(P + 'frascos/' + f) for f in os.listdir(P + 'frascos') if f.endswith('.png')}

# ---------------- legenda ----------------
NOMES = {'shiyaaka', 'shadow', 'ana', 'abiyedh', 'lattafa', 'his', 'confession', 'kingdom', 'valota', 'parfum', 'whatsapp'}
def nome(i):
    if NW[i] == 'the': return i < len(NW) - 1 and NW[i + 1] == 'kingdom'
    return NW[i] in NOMES
grupos, cur = [], []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    meio_nome = cur and nome(i) and nome(cur[-1]) and len(cand) <= 30
    comeca_nome = cur and nome(i) and not nome(cur[-1]) and len(cand) > 16
    if cur and not meio_nome and (comeca_nome or len(cand) > 24 or re.search(r'[.?!,:]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
CON = {'da', 'do', 'de', 'dos', 'o', 'a', 'no', 'na', 'e', 'com', 'pra', 'pro', 'pros', 'um', 'uma', 'por', 'que', 'em', 'meu', 'das', 'pelo', 'esses', 'nao', 'mais', 'se', 'te', 'eu'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not nome(grupos[k][-1]) and not re.search(r'[.?!,:]$', W[grupos[k][-1]]['word']):
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.5, 3),
        'p': [{'w': re.sub(r'[.,?!:]$', '', W[j]['word']), 'h': nome(j)} for j in g]} for g in grupos]
LEG[0]['t0'] = 0

# ---------------- clarão (trilha de luz real encaixada nas revelações) ----------------
PICOS = [p['tn'] for p in PERF] + [S['ponte']]
LK0, LKP, LKD = 3.2, 1.2, 2.0      # trecho 3,2–5,2 s do leak.mp4, pico em +1,2 s
fc = [f'color=c=black:s=608x1080:r=30:d={END + 1}[base]']; last = 'base'
for i, tp in enumerate(PICOS):
    a = max(0.0, tp - LKP)
    fc.append(f'[1]trim={LK0}:{LK0 + LKD},setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.45,fade=t=out:st={LKD - 0.8}:d=0.8,setpts=PTS+{a:.3f}/TB[l{i}]')
    fc.append(f'[{last}][l{i}]overlay=eof_action=pass:enable=\'between(t,{a:.3f},{a + LKD:.3f})\'[o{i}]'); last = f'o{i}'
subprocess.run([FF, '-y', '-v', 'error', '-f', 'lavfi', '-i', 'nullsrc', '-i', P + 'luz/leak.mp4', '-filter_complex', ';'.join(fc),
                '-map', f'[{last}]', '-t', str(END + 1), '-c:v', 'libx264', '-crf', '26', '-g', '1', '-pix_fmt', 'yuv420p', P + 'luz/leak_track.mp4'], check=True)

# ---------------- efeitos + trilha ----------------
FX = [(0.05, 'vidro_tilintar', .30), (S['aviso'], 'whoosh_suave', .30), (K['mal'], 'whoosh_suave', .26), (K['avisei'], 'carimbo', .38),
      (K['cheiroso'], 'shine_brilho', .2)]
for p in PERF:
    FX += [(S[p['k']], 'whoosh_suave', .30), (p['tn'] - 0.02, 'impact_grave', .30), (p['tn'] + 0.05, 'shine_brilho', .22),
           (p['tn'] + 0.4, 'click_ui', .26), (p['foto']['t0'], 'whoosh_rapido', .22)]
    for g in p['grupos']:
        for it in g['itens']: FX.append((it['t'], 'pop_leve', .22))
    for c in p['carimbos']: FX.append((c['t0'], 'carimbo', .34))
FX += [(S['ponte'], 'whoosh_suave', .3), (S['ponte'] + 0.05, 'shine_brilho', .22), (K['orig'], 'pop_leve', .3), (K['preco'], 'pop_leve', .3),
       (K['entra'], 'carimbo', .34), (K['link'], 'ding_notificacao', .32), (K['segue'], 'pop_leve', .3)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, AR=AR, PERF=PERF, ORD=ORD)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1},
           'bgm': {'file': '../../biblioteca_audio/trilhas/trilha_trap_luxo_beat.mp3', 'volume': 0.16}, 'sfx': sfx},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx), '| notas', len(NOTAS))
for k in ORD: print(f'  {k:6s} {S[k]:6.2f} → {FIMC[k]:6.2f}  ({FIMC[k] - S[k]:.2f} s)')
for p in PERF: print('  ', p['k'], 'nome', p['tn'], 'foto', p['foto']['t0'], '→', p['foto']['t1'], '| notas', [[(i['lab'], i['t']) for i in g['itens']] for g in p['grupos']])
