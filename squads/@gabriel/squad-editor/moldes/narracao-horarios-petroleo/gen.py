# NARRAÇÃO "CADA UM NA SUA HORA" · PETRÓLEO (molde novo, 29/11/2026 · v103 família 9 PM da Afnan)
# Capa (5 FRASCOS, 5 HORÁRIOS + pílula + 5 frascos na prateleira, lua na "noite", anel + sol no "último")
# → letreiro de aeroporto (hora + lugar) + linha do tempo → 1 cenário ilustrado por horário (pôr do sol, jantar,
#   encontro na cidade, balada, piscina) com frasco oficial, nome, 3 notas em medalhão com foto real, "LEMBRA O"
# → piscina: frasco pula na água, placa PROIBIDO NADAR COM PERFUME (antes ✓ depois ✓ durante ✗)
# → ponte da padaria (07:00, o 9 PM sai e o irmão certo entra) → CTA do grupo do WhatsApp + segue + assinatura.
# Uso: VEL=1.75 python3 moldes/narracao-horarios-petroleo/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175.wav (cortar_pausas_energia.py) + fontes/ + frascos/*.png + notas/*.jpg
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

# ── tempos de cada bloco (âncoras na fala)
t_s1 = A('E', 'regra'); t_s2 = A('Já'); t_s3 = A('E', 'vinho'); t_s4 = A('porque', 'aí'); t_s5 = A('Mas', 'caramelo')
t_ponte = A('9', 'você'); t_cta = A('Quer')
CAPA = dict(fim=t_s1, pill='e quase todo mundo <span class="hl">erra</span>', t_pill=A('quase'), t_noite=A('noite'),
            t_horas=A('ordem'), t_ultimo=A('último'), t_regra=A('quebra'),
            frascos=[dict(img=F(f), hora=h) for f, h in [('rebel', '18H'), ('elixir', '20H'), ('ninepm', '21H'), ('nightout', '0H'), ('dive', '9H')]])
BOARD = [dict(t=A('seis'), hora='18:00', lab='AMIGOS'), dict(t=A('oito'), hora='20:00', lab='JANTAR'),
         dict(t=A('nove', 'vinho'), hora='21:00', lab='ENCONTRO'), dict(t=A('meia-noite'), hora='00:00', lab='BALADA'),
         dict(t=A('manhã', 'caramelo'), hora='09:00', lab='PISCINA', am=True), dict(t=A('padaria'), hora='07:00', lab='PADARIA', am=True)]
TL = ['18H', '20H', '21H', '0H', '9H']; TLT = [b['t'] for b in BOARD[:5]]
pular = A('pular'); t_placa = A('melhor')
BLOCOS = [
 dict(img=F('rebel'), nome='9 PM REBEL', nomeHtml='<span class="y">9 PM</span> REBEL', t_nome=A('9', 'pedem'), t1=t_s2,
      notas=NT(('ABACAXI', 'abacaxi', A('abacaxi')), ('MAÇÃ VERDE', 'macaverde', A('maçã')), ('CARAMELO', 'caramelo', A('caramelo')))),
 dict(img=F('elixir'), nome='9 PM ELIXIR', nomeHtml='<span class="y">9 PM</span> ELIXIR', t_nome=A('9', 'entra'), t1=t_s3,
      notas=NT(('CARDAMOMO', 'cardamomo', A('cardamomo')), ('NOZ-MOSCADA', 'nozmoscada', A('noz-moscada')), ('COURO', 'couro', A('couro')))),
 dict(img=F('ninepm'), nome='9 PM', nomeHtml='<span class="y">9 PM</span>', t_nome=A('9', 'vez'), t1=t_s4,
      notas=NT(('MAÇÃ', 'macavermelha', A('maçã', 'original')), ('CANELA', 'canela', A('canela')), ('BAUNILHA', 'baunilha', A('baunilha'))),
      lembra=dict(img=F('ultramale'), nome='ULTRA MALE', marca='JEAN PAUL GAULTIER', t=A('lembra'))),
 dict(img=F('nightout'), nome='9 PM NIGHT OUT', nomeHtml='<span class="y">9 PM</span> NIGHT OUT', t_nome=A('9', 'balada'), t1=t_s5,
      notas=NT(('PITAYA', 'pitaya', A('pitaya')), ('CONHAQUE', 'conhaque', A('conhaque')), ('TOFFEE', 'toffee', A('toffee')))),
 dict(img=F('dive'), nome='9 AM DIVE', nomeHtml='<span class="y">9 AM</span> DIVE', t_nome=A('9', 'manhã'), t1=t_ponte - 0.1, notas_fim=pular - 0.1,
      notas=NT(('LIMÃO', 'limao', A('limão')), ('MENTA', 'menta', A('menta')), ('PIMENTA-ROSA', 'pimentarosa', A('pimenta-rosa'))),
      pulo=dict(t=pular, agua=pular + 0.55, volta=t_placa)),
]
PISCINA = dict(t_placa=t_placa, t1=t_ponte - 0.1, ck=[A('antes'), A('depois'), A('nunca')])
CENAS = [dict(id='amigos', t0=t_s1, t1=t_s2), dict(id='jantar', t0=t_s2, t1=t_s3), dict(id='encontro', t0=t_s3, t1=t_s4),
         dict(id='balada', t0=t_s4, t1=t_s5), dict(id='piscina', t0=t_s5, t1=t_ponte), dict(id='padaria', t0=t_ponte, t1=t_cta)]
for k, c in enumerate(CENAS): c['z'] = k + 1
PONTE = dict(t0=t_ponte, t9=t_ponte + 0.05, t_troca=A('qual', 'sabe'), t1=t_cta, img9=F('ninepm'), imgD=F('dive'))
CTA = dict(t0=t_cta, t_orig=A('originais'), t_entra=A('Entra'), t_whats=A('WhatsApp'), t_link=A('link'), t_segue=A('segue', 'bio'),
           t_mais=A('mais', 'segue'), frascos=[F(x) for x in ['rebel', 'elixir', 'ninepm', 'nightout', 'dive']], horas=TL)

SFX = [('spray_perfume.mp3', 0.0, .3), ('vidro_tilintar.mp3', 0.45, .16), ('click_ui.mp3', CAPA['t_pill'], .16),
       ('shine_brilho.mp3', CAPA['t_noite'], .12), ('pop_leve.mp3', CAPA['t_horas'], .16), ('suspense_dun.mp3', CAPA['t_ultimo'], .2),
       ('shine_brilho.mp3', CAPA['t_regra'], .2)]
SFX += [('flap_letreiro.mp3', b['t'] - 0.02, .34) for b in BOARD]
SFX += [('whoosh_suave.mp3', c['t0'] - 0.05, .22) for c in CENAS]
for b in BLOCOS:
    SFX += [('pop_leve.mp3', b['t_nome'] - 0.1, .26)] + [('pop_leve.mp3', x['t'], .16) for x in b['notas']]
    if b.get('lembra'): SFX.append(('shine_brilho.mp3', b['lembra']['t'], .24))
SFX += [('vidro_tilintar.mp3', A('elegante'), .22), ('impact_grave.mp3', A('balada'), .2), ('agua_ondas.mp3', t_s5 + 0.3, .07),
        ('whoosh_rapido.mp3', pular, .2), ('agua_mergulho_piscina.mp3', pular + 0.5, .32), ('carimbo.mp3', t_placa, .3),
        ('ding_acerto.mp3', PISCINA['ck'][0], .14), ('ding_acerto.mp3', PISCINA['ck'][1], .14), ('buzzer_erro.mp3', PISCINA['ck'][2], .13),
        ('whoosh_suave.mp3', PONTE['t_troca'] - 0.05, .24), ('ding_acerto.mp3', PONTE['t_troca'] + 0.45, .18),
        ('whoosh_suave.mp3', t_cta - 0.05, .24), ('pop_leve.mp3', CTA['t_link'], .22), ('ding_notificacao.mp3', CTA['t_segue'], .3)]

# legenda (nunca separa "9" do "PM/AM")
NOMES = {'9', 'pm', 'am', 'afnan', 'rebel', 'elixir', 'night', 'out', 'dive', 'ultra', 'male', 'valota', 'parfum', 'whatsapp'}
grupos = []; cur = []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    junto = cur and n(W[cur[-1]]['word']) == '9'
    if cur and not junto and (len(cand) > 20 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': n(W[j]['word']) in NOMES} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, BOARD=BOARD, TL=TL, TLT=TLT, BLOCOS=BLOCOS, PISCINA=PISCINA, CENAS=CENAS, PONTE=PONTE, CTA=CTA,
         FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
for c in CENAS: print(f"{c['id']:9} {c['t0']:6.2f}–{c['t1']:6.2f}")
print('capa até', CAPA['fim'], '| pulo', pular, 'placa', t_placa, '| troca', PONTE['t_troca'], '| cta', t_cta)
print('VEL', VEL, 'FALA_FIM', FALA_FIM, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
