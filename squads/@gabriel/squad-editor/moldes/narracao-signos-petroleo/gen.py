# NARRAÇÃO "PERFUME DE CADA SIGNO" · PETRÓLEO (molde novo, 28/11/2026 · v101 parte 1 + v102 parte 2)
# Capa (SEU PERFUME / ENTREGA O / SEU SIGNO + foto do encontro + medalhões dos signos, o último "?")
# → tira de progresso no topo → 1 tela por signo: medalhão + nome do signo, pílula do traço, frasco real,
#   tag ÁRABE/GRIFE, notas que entram na palavra, "LEMBRA O" (grife), foto real em card inclinado, pílula-resumo
# → parte 1: tela "os outros 8 saem na parte 2" (Capricórnio = "?") · parte 2: ponte "fica mais difícil",
#   Capricórnio escondido ("O MAIS PERIGOSO", borrado + "?") e a volta pro encontro ("sentiu cheiro de DINHEIRO")
# → CTA + assinatura.
# Uso: VEL=1.75 python3 moldes/narracao-signos-petroleo/gen.py output/vN/ 1|2
#   precisa: palavras_1x.json + narracao_175.wav (cortar_pausas_energia.py) + fontes/ + frascos/*.png + fotos/*.jpg
import json, sys, re, unicodedata, os
P = sys.argv[1].rstrip('/') + '/'; PARTE = int(sys.argv[2])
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
CR = {'encontro': 'Bruce Mars · StockSnap · CC0', 'abraco': 'Shixart1985 · CC BY 2.0 · Wikimedia Commons',
      'deserto': 'Thomas Fuhrmann · CC BY-SA 4.0 · Wikimedia Commons', 'leao': 'Giles Laurent · CC BY-SA 4.0 · Wikimedia Commons'}
# crédito NÃO vai escrito na foto (pedido da Osiany, 28/11): fica em CREDITOS-FOTOS.txt
def FOTO(nome, t, fim, pos='50% 50%'): return dict(img=f'fotos/{nome}.jpg', t=t, fim=fim, cr=None, pos=pos)
def NT(*pares): return [dict(txt=a, t=t) for a, t in pares]

if PARTE == 1:
    TIRA = ['ESCORPIÃO', 'LEÃO', 'ÁRIES', 'GÊMEOS']
    CAPA = dict(fim=A('Começando'), parte='PARTE 1', pill='o perfume de <span class="hl">cada signo</span>', t_pill=A('bora'),
                foto=FOTO('encontro', 0, None, '50% 35%'), signos=TIRA)
    t_prox = A('apareceu', off=-6)
    SIGNOS = [
     dict(sig='ESCORPIÃO', t0=A('Começando'), traco='O PERFUME CHEGA ANTES DELE', t_traco=A('precisa'),
          img=F('lemale'), nome='LE MALE ELIXIR', marca='JEAN PAUL GAULTIER', tipo='GRIFE', t_nome=A('Le'),
          notas=NT(('LAVANDA', A('lavanda')), ('MEL', A('mel')), ('BAUNILHA', A('baunilha'))),
          rod=dict(txt='INTENSO E DIFÍCIL DE ESQUECER', t=A('intenso'))),
     dict(sig='LEÃO', t0=A('Já'), traco='NÃO NASCEU PRA PASSAR DESPERCEBIDO', t_traco=A('nasceu'),
          img=F('bharara'), nome='KING', marca='BHARARA', tipo='ÁRABE', t_nome=A('King'),
          foto=dict(FOTO('leao', A('leonino'), A('King') - 0.1, '50% 30%'), centro=True),
          notas=NT(('LARANJA', A('laranja')), ('FRUTAS', A('frutas')), ('ÂMBAR', A('âmbar'))),
          rod=dict(txt='CHAMA ATENÇÃO DE LONGE', t=A('chama'))),
     dict(sig='ÁRIES', t0=A('ariano', off=-2), traco='JÁ CHEGA CHAMANDO ATENÇÃO', t_traco=A('chega'),
          img=F('musamam'), nome='MUSAMAM BLACK INTENSE', marca='LATTAFA', tipo='ÁRABE', t_nome=A('Musamam'),
          notas=NT(('LAVANDA', A('lavanda', 'Musamam')), ('NOZ-MOSCADA', A('noz-moscada'))),
          rod=dict(txt='FORTE, DIRETO E COM PRESENÇA', t=A('forte'))),
     dict(sig='GÊMEOS', t0=A('Agora'), traco='NUNCA SE SABE QUAL VERSÃO VEM', t_traco=A('nunca'),
          img=F('coral'), nome='BORN IN ROMA CORAL FANTASY', marca='VALENTINO', tipo='GRIFE', t_nome=A('Born'),
          notas=NT(('MAÇÃ', A('maçã')), ('SÁLVIA', A('sálvia')), ('TABACO', A('tabaco'))),
          rod=dict(txt='VERSÁTIL PRA QUALQUER HUMOR', t=A('versátil'))),
    ]
    PROX = dict(t0=t_prox, t1=A('Segue'), l1='OS OUTROS 8 SIGNOS', p1='SAEM NA PARTE 2', t_p1=A('parte', 'outros'),
                p2='NO PRÓXIMO VÍDEO', t_p2=A('próximo'), p3='E UM TEM <span class="hl">CHEIRO DE DINHEIRO</span>', t_p3=A('cheiro', 'próximo'),
                signos=['TOURO', 'CÂNCER', 'VIRGEM', 'LIBRA', 'SAGITÁRIO', 'AQUÁRIO', 'PEIXES', '?'])
    PONTE = FINAL = None
    CTA = dict(t0=A('Segue'), segue='SEGUE A VALOTA PARFUM', t_segue=A('Segue'), mais='PRA MAIS DICAS E ACHADOS DE PERFUMARIA',
               t_mais=A('mais', 'Segue'), frascos=[F('lemale'), F('bharara'), F('musamam'), F('coral')], signos=TIRA)
    FIM_SIGNOS = t_prox
    NOMES = {'le', 'male', 'elixir', 'jean', 'paul', 'gaultier', 'king', 'bharara', 'musamam', 'black', 'intense', 'lattafa',
             'born', 'in', 'roma', 'coral', 'fantasy', 'valentino', 'valota', 'parfum'}
else:
    TIRA = ['TOURO', 'CÂNCER', 'VIRGEM', 'LIBRA', 'SAGITÁRIO', 'AQUÁRIO', 'PEIXES', 'CAPRICÓRNIO']
    CAPA = dict(fim=A('Começando'), parte='PARTE 2', pill='os <span class="hl">8 signos</span> que faltavam', t_pill=A('oito'),
                foto=FOTO('encontro', 0, None, '50% 35%'), signos=TIRA[:7] + ['?'])
    t_ponte = A('Só', 'doce'); t_sag = A('sagitariano', off=-1); t_cap = A('Mas', 'Creed'); t_fin = A('Então', 'Aventus')
    SIGNOS = [
     dict(sig='TOURO', t0=A('Começando'), traco='AMA LUXO E CONFORTO', t_traco=A('luxo'),
          img=F('liquid'), nome='LIQUID BRUN', marca='FRENCH AVENUE', tipo='ÁRABE', t_nome=A('Liquid'),
          notas=NT(('BAUNILHA BOURBON', A('baunilha')), ('CANELA', A('canela'))),
          lembra=dict(img=F('althair'), nome='ALTHAÏR', marca='PARFUMS DE MARLY', t=A('Althaïr'))),
     dict(sig='CÂNCER', t0=A('Já'), traco='APEGADO E CASEIRO', t_traco=A('apegado'),
          img=F('prada'), nome="PRADA L'HOMME", marca='PRADA', tipo='GRIFE', t_nome=A('Prada'),
          notas=NT(('ÍRIS', A('íris')), ('ÂMBAR', A('âmbar'))),
          foto=FOTO('abraco', A('abraço'), None, '50% 35%'),
          rod=dict(txt='CHEIRO DE PELE LIMPA', t=A('pele'))),
     dict(sig='VIRGEM', t0=A('Agora', 'abraço'), traco='REPARA EM CADA DETALHE', t_traco=A('repara'),
          img=F('terre'), nome="TERRE D'HERMÈS", marca='HERMÈS', tipo='GRIFE', t_nome=A('Terre'),
          notas=NT(('LARANJA', A('laranja')), ('PIMENTA', A('pimenta')), ('VETIVER', A('vetiver'))),
          rod=dict(txt='ELEGANTE SEM EXAGERO', t=A('elegante'))),
     dict(sig='LIBRA', t0=A('libriano', off=-2), traco='ODEIA DESAGRADAR', t_traco=A('odeia'),
          img=F('hawas'), nome='HAWAS', marca='RASASI', tipo='ÁRABE', t_nome=A('Hawas'),
          notas=NT(('MAÇÃ', A('maçã')), ('CANELA', A('canela', 'Hawas'))),
          rod=dict(txt='MEIO FRESCO, MEIO DOCE', t=A('meio'))),
     dict(sig='SAGITÁRIO', t0=t_sag, traco='NÃO PARA QUIETO', t_traco=A('não', 'sagitariano'),
          img=F('sauvage'), nome='SAUVAGE', marca='DIOR', tipo='GRIFE', t_nome=A('Sauvage'),
          notas=NT(('BERGAMOTA', A('bergamota')), ('PIMENTA', A('pimenta', 'bergamota'))),
          foto=FOTO('deserto', A('larga'), None, '50% 50%'),
          rod=dict(txt='LARGA TUDO E VAI PRO DESERTO', t=A('deserto'))),
     dict(sig='AQUÁRIO', t0=A('Já', 'deserto'), traco='GOSTA DE SER DIFERENTE', t_traco=A('gosta'),
          img=F('phantom'), nome='PHANTOM', marca='RABANNE', tipo='GRIFE', t_nome=A('Phantom'),
          notas=NT(('LAVANDA', A('lavanda')), ('LIMÃO', A('limão'))),
          rod=dict(txt='O FRASCO É UM ROBÔ', t=A('robô'))),
     dict(sig='PEIXES', t0=A('Peixes', off=-1), traco='VIVE SONHANDO ACORDADO', t_traco=A('vive'),
          img=F('sillage'), nome='CLUB DE NUIT SILLAGE', marca='ARMAF', tipo='ÁRABE', t_nome=A('Club'),
          notas=NT(('FRESQUINHO', A('fresquinho')),),
          lembra=dict(img=F('smw'), nome='SILVER MOUNTAIN WATER', marca='CREED', t=A('Silver'))),
     dict(sig='CAPRICÓRNIO', t0=t_cap, pre='O MAIS PERIGOSO', t_head=A('capricorniano'), misterio=True,
          traco='SÓ PENSA EM CRESCER', t_traco=A('pensa'),
          img=F('cdnim'), nome='CLUB DE NUIT INTENSE MAN', marca='ARMAF', tipo='ÁRABE', t_nome=A('Club', 'crescer'),
          notas=NT(('ABACAXI', A('abacaxi')), ('MADEIRA DEFUMADA', A('madeira'))),
          lembra=dict(img=F('aventus'), nome='AVENTUS', marca='CREED', t=A('Aventus'))),
    ]
    PONTE = dict(t0=t_ponte, t1=t_sag, l1='DAQUI PRA FRENTE', l2='FICA MAIS DIFÍCIL', t_l2=A('difíceis'), signos=TIRA[:7] + ['?'])
    FINAL = dict(t0=t_fin, t1=A('Salva'), a='SE ELA CHUTAR CAPRICÓRNIO', foto=FOTO('encontro', t_fin, None, '50% 35%'), img=F('cdnim'),
                 b='ELA NÃO ADIVINHOU', t_b=A('adivinhou', 'Capricórnio'), c='SENTIU CHEIRO DE', t_c=A('sentiu'), d='DINHEIRO', t_d=A('dinheiro', 'sentiu'))
    PROX = None
    CTA = dict(t0=A('Salva'), l1='SALVA PRA', l1b='NÃO ESQUECER', quer='QUER FICAR CHEIROSO SEM PAGAR PREÇO DE GRIFE?', t_quer=A('Quer'),
               segue='SEGUE A VALOTA PARFUM', t_segue=A('Segue'), mais='PRA MAIS DICAS E ACHADOS DE PERFUMARIA', t_mais=A('mais', 'Segue'),
               frascos=[F(x) for x in ['liquid', 'prada', 'terre', 'hawas', 'sauvage', 'phantom', 'sillage', 'cdnim']])
    FIM_SIGNOS = t_fin
    NOMES = {'liquid', 'brun', 'french', 'avenue', 'althair', 'parfums', 'de', 'marly', 'prada', 'lhomme', 'terre', 'dhermes',
             'hawas', 'rasasi', 'sauvage', 'dior', 'phantom', 'rabanne', 'club', 'nuit', 'sillage', 'armaf', 'silver', 'mountain',
             'water', 'creed', 'intense', 'man', 'aventus', 'valota', 'parfum'}

# fim de cada signo = início do próximo bloco; entra/sai = fade da tira só nas pontas das sequências
blocos = sorted([s['t0'] for s in SIGNOS] + [x['t0'] for x in (PONTE, PROX, FINAL) if x] + [FIM_SIGNOS])
for k, s in enumerate(SIGNOS):
    s['t1'] = min(b for b in blocos if b > s['t0'])
    s['idx'] = TIRA.index(s['sig']); s.setdefault('t_head', s['t0'])
for k, s in enumerate(SIGNOS):
    s['entra'] = k == 0 or SIGNOS[k - 1]['t1'] != s['t0']
    s['sai'] = k == len(SIGNOS) - 1 or SIGNOS[k + 1]['t0'] != s['t1']
TIRA_REV = [None] * len(TIRA)
if PARTE == 2: TIRA_REV[-1] = SIGNOS[-1]['t_head']

SFX = [('spray_perfume.mp3', 0.0, .32), ('suspense_dun.mp3', CAPA['t_pill'], .2)]
for s in SIGNOS:
    SFX += [('whoosh_suave.mp3', s['t0'] - 0.05, .26), ('click_ui.mp3', s['t_traco'], .18)]
    SFX += [('plim_brilho_magico.mp3', s['t_nome'], .3)] if s.get('misterio') else [('pop_leve.mp3', s['t_nome'], .3)]
    SFX += [('pop_leve.mp3', x['t'], .18) for x in s['notas']]
    if s.get('lembra'): SFX.append(('shine_brilho.mp3', s['lembra']['t'], .26))
    if s.get('foto'): SFX.append(('flash_camera.mp3', s['foto']['t'], .18))
    if s.get('pre'): SFX += [('suspense_dun.mp3', s['t0'] + 0.3, .28), ('riser_curto.mp3', s['t_nome'] - 0.9, .2)]
if PONTE: SFX += [('whoosh_suave.mp3', PONTE['t0'] - 0.05, .26), ('suspense_dun.mp3', PONTE['t_l2'], .26)]
if PROX: SFX += [('whoosh_suave.mp3', PROX['t0'] - 0.05, .26), ('pop_leve.mp3', PROX['t_p1'], .25), ('caixa_registradora.mp3', PROX['t_p3'], .26)]
if FINAL: SFX += [('whoosh_suave.mp3', FINAL['t0'] - 0.05, .26), ('flash_camera.mp3', FINAL['t0'] + 0.1, .18), ('caixa_registradora.mp3', FINAL['t_d'], .3)]
SFX += [('whoosh_suave.mp3', CTA['t0'] - 0.05, .26), ('ding_notificacao.mp3', CTA['t_segue'], .3)]

grupos = []; cur = []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    if cur and (len(cand) > 20 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': n(W[j]['word']) in NOMES} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, TIRA=TIRA, TIRA_REV=TIRA_REV, SIGNOS=SIGNOS, PONTE=PONTE, PROX=PROX, FINAL=FINAL, CTA=CTA,
         FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
usadas = sorted({x['foto']['img'].split('/')[-1][:-4] for x in [CAPA] + SIGNOS + ([FINAL] if FINAL else []) if x.get('foto')})
open(P + 'CREDITOS-FOTOS.txt', 'w').write('Créditos das fotos (não vão escritos no vídeo):\n' + '\n'.join(f'- {u}: {CR[u]}' for u in usadas) + '\n')
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for s in SIGNOS: print(f"{s['sig']:12} {s['t0']:6.2f}–{s['t1']:6.2f}  nome {s['t_nome']:6.2f}")
print('capa até', CAPA['fim'], '| ponte', PONTE and (PONTE['t0'], PONTE['t1']), '| prox', PROX and PROX['t0'], '| final', FINAL and FINAL['t0'], '| cta', CTA['t0'])
print('VEL', VEL, 'FALA_FIM', FALA_FIM, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
