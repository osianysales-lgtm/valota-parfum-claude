# NARRAÇÃO RANKING 4 → 1 · CREME (molde novo, 29/11/2026 · v104 "4 árabes que não saem nem depois do banho")
# Capa (chamada em 3 linhas + "TOMANDO BANHO" em caixa petróleo, pílula, foto do chuveiro em card inclinado,
#   4 frascos borrados com "?" e gotas caindo; o último ganha anel amarelo no "último")
# → tira 4·3·2·1 no topo → 1 tela por perfume: número em círculo petróleo, notas em medalhão com foto real,
#   frasco oficial grande com halo âmbar, nome + marca, "LEMBRA O" (grife pequena), foto real em card (opcional),
#   pílulas de rodapé que entram na palavra; o nº 1 entra borrado com "?" até o nome
# → ponte final (os 4 frascos + carimbo) → CTA do grupo do WhatsApp + segue → assinatura.
# Uso: VEL=1.75 python3 moldes/narracao-ranking-creme/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175.wav (cortar_pausas_energia.py) + fontes/ + frascos/*.png + notas/*.jpg + fotos/*.jpg
# Pra outro ranking: trocar CAPA, ITENS, FINAL, CTA, NOMES_SEQ e CR (âncoras A('palavra', 'palavra-anterior', off)).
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
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.6, 2)
F = lambda x: 'frascos/' + x + '.png'
NT = lambda *pares: [dict(txt=a, img=f'notas/{b}.jpg', t=t) for a, b, t in pares]
R = lambda *pares: [dict(txt=a, t=t) for a, t in pares]
CR = {'chuveiro': 'rawpixel · CC0 (Openverse)', 'abraco': 'Shixart1985 · CC BY 2.0 · Wikimedia Commons',
      'musgo': 'Tuft of oakmoss among moss on a tree · CC0 · Wikimedia Commons',
      'acafrao': 'Safran-Weinviertel Niederreiter 2 Gramm · CC BY-SA · Wikimedia Commons',
      'praline': 'Almond Praline Paste · CC BY-SA · Wikimedia Commons'}
TODOS = [F('hawasblack'), F('vulcanfeu'), F('asadelixir'), F('liquidbrun')]

CAPA = dict(fim=A('Começando'), pill='e o <span class="hl">último</span> não sai da cabeça', t_pill=A('cabeça'),
            t_banho=A('banho', 'toma'), t_ultimo=A('último'), foto='fotos/chuveiro.jpg', frascos=TODOS, nums=[4, 3, 2, 1])
ITENS = [
 dict(num=4, t0=A('Começando'), t_num=A('quatro', 'Começando'), img=F('hawasblack'), nome='HAWAS BLACK', marca='RASASI', t_nome=A('Hawas'),
      notas=NT(('ABACAXI', 'abacaxi', A('abacaxi')), ('MUSGO DE CARVALHO', 'musgo', A('musgo'))),
      lembra=dict(img=F('hacivat'), nome='HACIVAT', marca='NISHANE', t=A('Hacivat')),
      foto=dict(img='fotos/abraco.jpg', t=A('abraça'), pos='50% 28%'),
      rods=R(('ELA PERCEBE QUE ELE CHEGOU', A('perceba')), ('O CHEIRO FICA NA BLUSA DELA', A('blusa')))),
 dict(num=3, t0=A('Já'), t_num=A('três'), img=F('vulcanfeu'), nome='VULCAN FEU', marca='FRENCH AVENUE', t_nome=A('Vulcan'),
      notas=NT(('MANGA', 'manga', A('manga')), ('GENGIBRE', 'gengibre', A('gengibre'))),
      lembra=dict(img=F('godoffire'), nome='GOD OF FIRE', marca='STÉPHANE HUMBERT LUCAS', t=A('God')),
      rods=R(('CHEGA NA FESTA ANTES DE VOCÊ', A('chega')),)),
 dict(num=2, t0=A('Só'), pre='AGORA FICA PERIGOSO', t_pre=A('agora', 'Só'), t_num=A('dois'), img=F('asadelixir'), nome='ASAD ELIXIR',
      marca='LATTAFA', t_nome=A('Asad'),
      notas=NT(('AÇAFRÃO', 'acafrao', A('açafrão')), ('TABACO', 'tabaco', A('tabaco')), ('BAUNILHA', 'baunilha', A('baunilha'))),
      lembra=dict(img=F('absolu'), nome='BOTTLED ABSOLU', marca='BOSS', t=A('Boss')),
      rods=R(('EMPRESTOU A JAQUETA?', A('emprestar')), ('PODE DAR TCHAU PRA ELA', A('tchau')))),
 dict(num=1, t0=A('Mas'), pre='O QUE EU NÃO TIRO DA CABEÇA', t_pre=A('um', 'Mas', 1), t_num=A('um', 'Mas'), misterio=True,
      img=F('liquidbrun'), nome='LIQUID BRUN', marca='FRENCH AVENUE', t_nome=A('Liquid'),
      notas=NT(('BAUNILHA', 'baunilha', A('baunilha', 'Liquid')), ('CANELA', 'canela', A('canela')), ('PRALINÊ', 'praline', A('pralinê'))),
      lembra=dict(img=F('althair'), nome='ALTHAÏR', marca='PARFUMS DE MARLY', t=A('Althaïr')),
      rods=R(('NÃO É PRA HOMEM DISCRETO', A('discreto')), ('ELA VAI CHEGAR MAIS PERTO', A('chegue')))),
]
FINAL = dict(t0=A('Então'), l1='SE NÃO QUER QUE ELA', l2='PENSE EM VOCÊ<br>A NOITE TODA', t_l2=A('pensando'),
             cons='O CONSELHO É SIMPLES', t_cons=A('conselho'), stamp='NÃO PASSA', t_stamp=A('não', 'simples'),
             l3='NENHUM DESSES 4', t_l3=A('nenhum'), frascos=TODOS)
CTA = dict(t0=A('Quer', 'desses'), quer='QUER ESSES PERFUMES<br>ORIGINAIS COM PREÇO BOM?', t_entra=A('Entra'), t_whats=A('WhatsApp'),
           t_link=A('link'), t_segue=A('segue', 'bio'), t_mais=A('mais', 'segue'), frascos=TODOS, nums=[4, 3, 2, 1])
NOMES_SEQ = ['hawas black', 'rasasi', 'hacivat', 'nishane', 'vulcan feu', 'french avenue', 'god of fire', 'asad elixir', 'lattafa',
             'boss bottled absolu', 'liquid brun', 'althair', 'parfums de marly', 'whatsapp', 'valota parfum']

fins = sorted([x['t0'] for x in ITENS] + [FINAL['t0']])
for k, s in enumerate(ITENS):
    s['t1'] = min(b for b in fins if b > s['t0'])
    s['entra'] = k == 0; s['sai'] = k == len(ITENS) - 1

SFX = [('spray_perfume.mp3', 0.0, .3), ('agua_chuveiro.mp3', 0.12, .22), ('pop_leve.mp3', CAPA['t_pill'], .22),
       ('suspense_dun.mp3', CAPA['t_ultimo'], .22)]
for s in ITENS:
    SFX += [('whoosh_suave.mp3', s['t0'] - 0.05, .26), ('click_ui.mp3', s['t_num'], .2)]
    if s.get('pre'): SFX.append(('suspense_dun.mp3', s['t_pre'], .26))
    if s.get('misterio'): SFX += [('riser_curto.mp3', s['t_nome'] - 0.9, .2), ('plim_brilho_magico.mp3', s['t_nome'], .3)]
    else: SFX.append(('pop_leve.mp3', s['t_nome'], .3))
    SFX += [('pop_leve.mp3', x['t'], .16) for x in s['notas']]
    SFX.append(('shine_brilho.mp3', s['lembra']['t'], .22))
    if s.get('foto'): SFX.append(('flash_camera.mp3', s['foto']['t'], .18))
    SFX += [('click_ui.mp3', r['t'], .16) for r in s['rods']]
SFX += [('whoosh_suave.mp3', FINAL['t0'] - 0.05, .26), ('carimbo.mp3', FINAL['t_stamp'], .32),
        ('whoosh_suave.mp3', CTA['t0'] - 0.05, .26), ('pop_leve.mp3', CTA['t_link'], .22), ('ding_notificacao.mp3', CTA['t_segue'], .3)]

marc = set()
toks = [n(w['word']) for w in W]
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
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': j in marc} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, ITENS=ITENS, FINAL=FINAL, CTA=CTA, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
open(P + 'CREDITOS-FOTOS.txt', 'w').write('Créditos das fotos (não vão escritos no vídeo):\n' + '\n'.join(f'- {k}: {v}' for k, v in CR.items()) +
    '\n- frascos: lojas oficiais (Lattafa USA, French Avenue) e Fragrantica\n- notas abacaxi/baunilha/canela/manga/gengibre/tabaco: banco da Valota Parfum (Fragrantica)\n')
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for s in ITENS: print(f"#{s['num']}  {s['t0']:6.2f}–{s['t1']:6.2f}  nome {s['t_nome']:6.2f}")
print('capa até', CAPA['fim'], '| final', FINAL['t0'], '| cta', CTA['t0'], '| VEL', VEL, 'FALA_FIM', FALA_FIM, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
