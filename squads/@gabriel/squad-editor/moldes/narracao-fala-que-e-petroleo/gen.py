# v99 · NUNCA FALE O NOME DESSES PERFUMES · NARRAÇÃO PETRÓLEO (molde novo, 28/11/2026)
# Formato "não fala que é X, fala que é Y": capa com 3 frascos borrados + "?", 1 tela por par
# (árabe à esquerda com "NÃO FALA QUE É" → grife à direita com "FALA QUE É"), o 3º fica escondido
# com "?" até o nome (o segredo), CTA com os 3 frascos revelados e assinatura.
# Uso: VEL=1.75 python3 moldes/narracao-fala-que-e-petroleo/gen.py output/vN/
#   precisa: palavras_1x.json + narracao_175.wav (cortar_pausas_energia.py) + fontes/ + frascos/*.png + fotos/*.jpg
# Para outro vídeo: troque PARES, SEGREDO, CAPA, CTA e NOMES (âncoras = palavras da fala).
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
def A(word, after_word=None): return T(ix(word, ix(after_word) if after_word else 0))
FALA_FIM = round(W[-1]['end'] / VEL, 3); END = round(FALA_FIM + 2.6, 2)

CAPA = dict(fim=A('Então'), l1a='NUNCA', l1b=' FALE', l2='O NOME DESSES', l3='PERFUMES',
            pill='e o último <span class="hl">nem a minha mãe</span> sabe', t_pill=A('último'),
            frascos=['frascos/shiyaaka.png', 'frascos/aoa.png', 'frascos/grow.png'])
PARES = [
 dict(t0=A('Então'), t1=A('Agora'), n='1 DE 3', t_perg=A('perguntarem'), perg='CHEIRO DE BANHO TOMADO?',
      t_nao=A('não', 'esse'), nao='NÃO FALA QUE É',
      ar=dict(img='frascos/shiyaaka.png', nome='SHIYAAKA SNOW', marca='KHADLAJ', t=A('Shiyaaka')),
      t_sim=A('Fala', 'Khadlaj'), sim='FALA QUE É',
      lv=dict(img='frascos/meteore.png', nome='MÉTÉORE', marca='LOUIS VUITTON', t=A('Météore')),
      extra=dict(tipo='foto', img='fotos/chuveiro.jpg', t=A('banho'), cr='FOTO: JOVANCORMAC · CC BY 2.0', pos='50% 40%'),
      rod=dict(txt='QUEM VÊ O PREÇO <span class="hl">DESISTE</span>', t=A('desiste'))),
 dict(t0=A('Agora'), t1=A('Só', 'caixa'), n='2 DE 3', t_perg=A('elogiarem'), perg='CHEIRO DIFERENTE?',
      t_nao=A('não', 'gengibre'), nao='NÃO CONTA QUE É',
      ar=dict(img='frascos/aoa.png', nome='ART OF ARABIA I', marca='LATTAFA', t=A('Art')),
      t_sim=A('Diz'), sim='DIZ QUE É',
      lv=dict(img='frascos/imagination.png', nome='IMAGINATION', marca='LOUIS VUITTON', t=A('Imagination')),
      extra=dict(tipo='notas', itens=[dict(txt='CHÁ PRETO GELADO', t=A('chá')), dict(txt='LIMÃO', t=A('limão')), dict(txt='GENGIBRE', t=A('gengibre'))]),
      rod=dict(txt='MAIS UM DESISTE <span class="hl">ANTES DO CAIXA</span>', t=A('desiste', 'Imagination'))),
]
SEGREDO = dict(t0=A('Só', 'caixa'), t1=A('Fala', 'Avenue'), n='3 DE 3', per='O MAIS PERIGOSO', t_per=A('perigoso'),
               notas=[dict(txt='AÇAFRÃO', t=A('açafrão')), dict(txt='TÂMARA', t=A('tâmara')), dict(txt='BAUNILHA', t=A('baunilha'))],
               foto=dict(img='fotos/pudim.jpg', t=A('pudim'), fim=A('Então', 'esquece'), cr='FOTO: MONICA KANEKO · CC BY-SA 2.0', pos='50% 55%'),
               t_perg=A('Então', 'esquece'), perg='CHEIRO DE SOBREMESA CARA?', t_nao=A('não', 'sobremesa'), nao='NÃO FALA QUE É',
               t_rev=A('Grow'), img='frascos/grow.png', nome='GROW', marca='FRENCH AVENUE')
CTA = dict(t0=A('Fala', 'Avenue'), l1='ESSE SEGREDO', t_so=A('só', 'segredo'), l2='SÓ SABE QUEM', t_segue=A('segue', 'sabe'),
           segue='SEGUE A VALOTA PARFUM', t_mais=A('mais', 'Parfum'), mais='PRA MAIS DICAS E ACHADOS DE PERFUMARIA',
           frascos=[dict(img='frascos/shiyaaka.png', nome='SHIYAAKA SNOW'), dict(img='frascos/aoa.png', nome='ART OF ARABIA I'), dict(img='frascos/grow.png', nome='GROW')])

SFX = [('spray_perfume.mp3', 0.0, .32), ('suspense_dun.mp3', CAPA['t_pill'], .22)]
for p in PARES:
    SFX += [('whoosh_suave.mp3', p['t0'] - 0.05, .26), ('click_ui.mp3', p['t_perg'], .2), ('pop_leve.mp3', p['ar']['t'], .3),
            ('shine_brilho.mp3', p['lv']['t'], .3), ('caixa_registradora.mp3', p['rod']['t'], .26)]
    if p['extra']['tipo'] == 'foto': SFX.append(('flash_camera.mp3', p['extra']['t'], .18))
    else: SFX += [('pop_leve.mp3', x['t'], .2) for x in p['extra']['itens']]
S = SEGREDO
SFX += [('whoosh_suave.mp3', S['t0'] - 0.05, .26), ('suspense_dun.mp3', S['t_per'], .3)] + [('pop_leve.mp3', x['t'], .2) for x in S['notas']]
SFX += [('flash_camera.mp3', S['foto']['t'], .18), ('click_ui.mp3', S['t_perg'], .2), ('riser_curto.mp3', S['t_rev'] - 0.9, .22),
        ('plim_brilho_magico.mp3', S['t_rev'], .32), ('whoosh_suave.mp3', CTA['t0'] - 0.05, .26), ('ding_notificacao.mp3', CTA['t_segue'], .3)]

NOMES = {'shiyaaka', 'snow', 'khadlaj', 'meteore', 'louis', 'vuitton', 'art', 'of', 'arabia', 'i', 'lattafa', 'imagination', 'grow',
         'french', 'avenue', 'valota', 'parfum'}
grupos = []; cur = []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    if cur and (len(cand) > 20 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
LEG = [{'t0': T(g[0]), 't1': (T(g[-1] + 1) if g[-1] + 1 < len(W) else FALA_FIM + 0.3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': n(W[j]['word']) in NOMES} for j in g]} for g in grupos]
LEG[0]['t0'] = 0
D = dict(CAPA=CAPA, PARES=PARES, SEGREDO=SEGREDO, CTA=CTA, FALA_FIM=FALA_FIM, END=END, LEG=LEG)
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')).read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + f'index_{SUF}.html', 'w').write(html)
json.dump({'narracao': {'file': f'narracao_{SUF}.wav', 'volume': 1}, 'sfx': [{'file': '../../biblioteca_audio/efeitos/' + a, 't': round(t, 3), 'volume': v} for a, t, v in SFX]},
          open(P + f'audio_map_{SUF}.json', 'w'), indent=1)
print('pares', [(p['t0'], p['t1']) for p in PARES], 'segredo', (S['t0'], S['t1']), 'cta', CTA['t0'])
print('VEL', VEL, 'FALA_FIM', FALA_FIM, 'END', END, 'legendas', len(LEG), 'sfx', len(SFX))
