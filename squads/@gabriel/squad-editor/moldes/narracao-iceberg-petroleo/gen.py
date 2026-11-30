# v98 · O ICEBERG DA PERFUMARIA · NARRAÇÃO PETRÓLEO (molde novo, 27/11/2026)
# Iceberg desenhado (SVG) com 7 níveis; a câmera desce nível por nível, as marcas/pílulas entram na palavra falada,
# o fundo fica com "?" até a revelação (âmbar gris + 2 fotos reais do Commons), depois "a volta" (fundo → topo),
# ponte com foto, CTA salva + segue e assinatura. Capa: chamada em y 260–620 (miolo 3:4) + iceberg inteiro com rótulos 1–7.
# Uso: VEL=1.75 python3 moldes/narracao-iceberg-petroleo/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175.wav (cortar_pausas_energia.py) + fontes/ + fotos/ambar.jpg + fotos/baleia.jpg
# Para outro iceberg: troque NIVEIS (nome, faixas y0/y1, linhas de itens com a palavra-âncora), CAB, VOLTA, PONTE e CTA.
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
def A(word, after_word=None):  # tempo da palavra (opcionalmente depois de outra)
    return T(ix(word, ix(after_word) if after_word else 0))
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.6, 2)

# ── geometria do mundo (px do mundo; escala 1 = tamanho real na tela)
AGUA = 380
FAIXAS = [(0, 380), (380, 720), (720, 1060), (1060, 1400), (1400, 1740), (1740, 2080), (2080, 2780)]
H = 2800
GELO = [(520,14),(575,40),(620,95),(660,140),(712,185),(770,262),(835,330),(890,380),(960,600),(1010,1000),(1030,1500),(1005,1950),
        (935,2300),(810,2590),(640,2750),(540,2790),(440,2750),(280,2590),(140,2300),(72,1900),(52,1400),(80,900),(150,560),(220,380),
        (290,320),(345,255),(390,170),(430,120),(470,60)]
FACETA = [(520,14),(575,40),(620,95),(660,140),(712,185),(770,262),(835,330),(890,380),(960,600),(1010,1000),(1030,1500),(1005,1950),
          (935,2300),(810,2590),(640,2750),(540,2790),(600,2300),(640,1500),(620,800),(560,380),(540,150)]
HALF = [165, 390, 440, 470, 475, 460, 350]
NOMES_NIV = ['ACESSÍVEIS', 'GRIFES', 'NICHO COMERCIAL', 'NICHO ARTÍSTICO', 'INDEPENDENTES', 'BIZARROS', '?']

def it(k, txt, t, fs=None): return dict(k=k, txt=txt, t=t, fs=fs)
t_l = [A('No', 'todos'), A('Logo'), A('E', 'beiram'), A('Porque', 'objetivo'), A('Mais', 'rótulo'), A('E', 'úmida'), A('Mas', 'leite'), A('E', 'dólares')]
ROWS = [
 [dict(y=120, it=[it('marca', 'BOTICÁRIO', A('Boticário')), it('marca', 'NATURA', A('Natura', 'ficam'))]),
  dict(y=225, it=[it('marca', 'LATTAFA', A('Lattafa')), it('marca', 'ARMAF', A('Armaf'))]),
  dict(y=322, it=[it('cont', 'AGRADAM QUASE TODO MUNDO', A('agradam'))])],
 [dict(y=500, it=[it('marca', 'DIOR', A('Dior')), it('marca', 'CHANEL', A('Chanel')), it('marca', 'TOM FORD', A('Tom'))]),
  dict(y=615, it=[it('ama', 'LINHAS EXCLUSIVAS QUE BEIRAM O NICHO', A('linhas'), 34)])],
 [dict(y=800, it=[it('marca', 'CREED', A('Creed')), it('marca', 'XERJOFF', A('Xerjoff'))]),
  dict(y=895, it=[it('marca', 'PARFUMS DE MARLY', A('Parfums'))]),
  dict(y=990, it=[it('cont', 'AINDA QUEREM AGRADAR MUITA GENTE', A('ainda'), 38)])],
 [dict(y=1145, it=[it('marca', 'FRÉDÉRIC MALLE', A('Frédéric'))]),
  dict(y=1240, it=[it('marca', 'SERGE LUTENS', A('Serge'))]),
  dict(y=1335, it=[it('ama', 'O PERFUMISTA ASSINA ATÉ O RÓTULO', A('assina'), 38)])],
 [dict(y=1480, it=[it('marca', 'ZOOLOGIST', A('Zoologist'))]),
  dict(y=1575, it=[it('cont', 'PERFUME DE MORCEGO', A('morcego'))]),
  dict(y=1670, it=[it('ama', 'CHEIRO DE CAVERNA ÚMIDA', A('cheiro', 'morcego'))])],
 [dict(y=1820, it=[it('cont', 'TERRA MOLHADA', A('terra'))]),
  dict(y=1910, it=[it('cont', 'MASSINHA PLAY-DOH', A('massinha'))]),
  dict(y=2000, it=[it('ama', 'ACORDE DE SANGUE E LEITE', A('sangue'))])],
 [dict(y=2170, it=[it('marca', 'ÂMBAR GRIS', A('âmbar'), 66)]),
  dict(y=2690, it=[it('cont', 'PESCADORES NO IÊMEN', A('pescadores'))]),
  dict(y=2795, it=[it('ama', 'US$ 1,5 MILHÃO', A('milhão'), 62)])],
]
NIVEIS = []
for i, (y0, y1) in enumerate(FAIXAS):
    NIVEIS.append(dict(nome=NOMES_NIV[i], y0=y0, y1=y1, cy=(y0 + y1) / 2 if i < 6 else 2330, half=HALF[i], t0=t_l[i], t1=t_l[i + 1], rows=ROWS[i]))
# pílula na divisa 3|4 ("daqui pra baixo agradar deixa de ser o objetivo") entra no nível 3
NIVEIS[2]['rows'].append(dict(y=1060, it=[it('ama', 'DAQUI PRA BAIXO, AGRADAR NÃO É O OBJETIVO', A('agradar', 'daqui'), 36)]))
NIVEIS[2]['t1'] = t_l[3]
Q = dict(y=2330, fim=A('âmbar'))
FOTOS_MUNDO = [
 dict(img='fotos/ambar.jpg', x=120, y=2255, w=420, h=320, rot=-4, t=A('âmbar') + 0.35, fim=99),
 dict(img='fotos/baleia.jpg', x=565, y=2270, w=430, h=320, rot=3, t=A('intestino'), fim=99, pos='40% 50%', cr='FOTO: GABRIEL BARATHIEU · CC BY-SA 2.0'),
]
# ── câmera: s escala, cy = y do mundo no centro, cx = x da tela onde fica o centro do mundo, wc = y (na janela) do centro
OV = dict(s=0.25, cy=1400, cx=300, wc=661.5)
CAM = [dict(t=0, **OV, d=0.01, op=1),
       dict(t=t_l[0] - 0.2, s=1, cy=190, cx=540, wc=540, d=0.9)]
for i, cy in [(1, 550), (2, 890), (3, 1230), (4, 1570), (5, 1910), (6, 2330)]:
    CAM.append(dict(t=t_l[i] - 0.1, s=1, cy=cy, cx=540, wc=540, d=0.8))
CAM.insert(5, dict(t=A('Só', 'gente') - 0.05, s=1, cy=1060, cx=540, wc=540, d=0.7))   # desce até a divisa 3|4
CAM.sort(key=lambda c: c['t'])
CAM.append(dict(t=A('pescadores') - 0.2, s=1, cy=2520, cx=540, wc=540, d=0.8))
CAM.append(dict(t=t_l[7], s=0.25, cy=1400, cx=540, wc=661.5, d=0.6, op=0))
CAM.append(dict(t=A('Ou', 'mundo') - 0.1, s=0.25, cy=1400, cx=540, wc=661.5, d=0.3, op=0))
for c in CAM: c.setdefault('op', 1)

CAB = [dict(t0=t_l[0], t1=t_l[1], n='NÍVEL 1 DE 7', tt='ACESSÍVEIS', fs=104),
       dict(t0=t_l[1], t1=t_l[2], n='NÍVEL 2 DE 7', tt='GRIFES', fs=104),
       dict(t0=t_l[2], t1=t_l[3], n='NÍVEL 3 DE 7', tt='NICHO COMERCIAL', fs=78),
       dict(t0=t_l[3], t1=t_l[4], n='NÍVEL 4 DE 7', tt='NICHO ARTÍSTICO', fs=78),
       dict(t0=t_l[4], t1=t_l[5], n='NÍVEL 5 DE 7', tt='INDEPENDENTES', fs=88),
       dict(t0=t_l[5], t1=t_l[6], n='NÍVEL 6 DE 7', tt='BIZARROS', fs=104),
       dict(t0=t_l[6], t1=t_l[7], n='NÍVEL 7 DE 7', tt='O FUNDO', fs=104, fora=True)]
HOOK = dict(y=262, l1='O ICEBERG DA', l2='PERFUMARIA', y2=545, pill='e o fundo é dentro de uma <span class="hl">BALEIA</span>')
VOLTA = dict(t0=t_l[7], t1=A('Ou', 'mundo'), t_seta=t_l[7] + 0.1, t_amb=A('ambroxan'), t_topo=A('Sauvage'), t_imi=A('imitar'),
             t_imi2=A('então', 'cheiro'), t_glow=A('baleia', 'imitar'),
             topo_y=300, topo_t1='A MOLÉCULA DO', topo='SAUVAGE', seta=[1105, 590], amb_y=770, amb='AMBROXAN', imi_y=900,
             imi='IMITA O ÂMBAR GRIS DA BALEIA', imi2='A BALEIA TÁ NO SEU PERFUME',
             foto=dict(img='fotos/baleia.jpg', x=290, y=1110, w=500, h=300, rot=-2, pos='40% 50%', cr='FOTO: GABRIEL BARATHIEU · CC BY-SA 2.0'))
PONTE = dict(t0=A('Ou', 'mundo'), t1=A('Salva'), t_a=A('quando', 'seja'), t_b=A('agradece'), a='QUANDO ELOGIAREM SEU PERFUME', a_y=1000,
             b='AGRADECE À BALEIA', b_y=1080, foto=dict(img='fotos/baleia.jpg', x=110, y=400, w=860, h=540, rot=-2, pos='40% 50%', cr='FOTO: GABRIEL BARATHIEU · CC BY-SA 2.0'))
CTA = dict(t0=A('Salva'), t='SALVA PRA<br>NÃO ESQUECER', y=420, segue='SEGUE A VALOTA PARFUM', y2=760, t_segue=A('segue', 'esquecer'),
           mais='PRA MAIS DICAS E ACHADOS DE PERFUMARIA', y3=880, t_mais=A('mais', 'Parfum'))

SFX = [('agua_splash.mp3', 0.02, .28), ('whoosh_suave.mp3', t_l[0] - 0.2, .3)]
for i in range(1, 7): SFX.append(('whoosh_suave.mp3', t_l[i] - 0.1, .26))
for nv in NIVEIS[:6]:
    for r in nv['rows']:
        for x in r['it']: SFX.append(('pop_leve.mp3' if x['k'] == 'marca' else 'click_ui.mp3', x['t'], .24))
SFX += [('suspense_dun.mp3', A('Só', 'gente'), .3), ('impact_grave.mp3', A('âmbar'), .38), ('flash_camera.mp3', A('intestino'), .2),
        ('caixa_registradora.mp3', A('milhão'), .3), ('riser_curto.mp3', t_l[7], .24), ('pop_leve.mp3', A('ambroxan'), .28),
        ('shine_brilho.mp3', A('Sauvage'), .32), ('plim_brilho_magico.mp3', A('baleia', 'imitar'), .28), ('ding_acerto.mp3', A('agradece'), .3),
        ('whoosh_suave.mp3', A('Salva'), .26), ('ding_notificacao.mp3', A('segue', 'esquecer'), .3)]
NOMES = {'natura', 'iceberg', 'baleia', 'boticario', 'lattafa', 'armaf', 'dior', 'chanel', 'tom', 'ford', 'creed', 'xerjoff', 'parfums', 'marly',
         'frederic', 'malle', 'serge', 'lutens', 'zoologist', 'playdoh', 'ambar', 'gris', 'ambroxan', 'sauvage', 'valota', 'parfum', 'iemen'}
grupos = []; cur = []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    if cur and (len(cand) > 20 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': n(W[j]['word']) in NOMES} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(AGUA=AGUA, H=H, GELO=GELO, FACETA=FACETA, NIVEIS=NIVEIS, Q=Q, FOTOS_MUNDO=FOTOS_MUNDO, CAM=CAM, CAB=CAB, HOOK=HOOK, LAB_FIM=t_l[0] - 0.1,
         VOLTA=VOLTA, PONTE=PONTE, CTA=CTA, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('níveis', [(x['t0'], x['t1']) for x in NIVEIS]); print('VEL', VEL, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
