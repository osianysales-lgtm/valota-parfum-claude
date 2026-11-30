# MOLDE "GUIA COM FUNDO DE NOTAS" · narração PETRÓLEO (1º uso: v106 guia rápido da linha Club de Nuit, 30/11/2026)
# Pedido dela: "deixa o fundo com notas, dá uma diferenciada, todos os vídeos estão tão iguais… deixa atrativo".
# Cada par (árabe × grife) tem o FUNDO feito das notas em comum, em 3 camadas de profundidade (fundo nítido, meio,
# frente grande e desfocada) que entram vindo do fundo e EXPLODEM pra fora na troca de cena.
# Uso: VEL=1.75 python3 moldes/narracao-notas-guia-petroleo/gen.py output/vN/
# Entrada: palavras_1x.json (do cortar_pausas_energia.py) + narracao_175.wav · Saída: index.html + audio_map_175.json
import json, re, unicodedata, os, sys, struct, random
M = os.path.dirname(os.path.abspath(__file__)) + '/'
P = sys.argv[1].rstrip('/') + '/'
VEL = float(os.environ.get('VEL', '1.75'))
ADI = 0.08
BANCO = '../frascos-club-de-nuit/'
PASTA_FR = 'final3'                          # final3 = PNGs prontos da Fragrantica (modo escuro, transparentes), conferidos pelo José 30/11
W = json.load(open(P + 'palavras_1x.json'))['palavras']
W = [dict(word=w['word'], start=w['start'] / VEL, end=w['end'] / VEL) for w in W]
ROT = open(P + 'roteiro.txt').read().split()   # legenda usa o texto ESCRITO (Parfum, nomes certos)
assert len(ROT) == len(W)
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

FIM = round(W[-1]['end'], 3); END = round(FIM + 1.3, 3)

# ---------------- pares (ordem da fala) ----------------
# (chave, frasco árabe, variante, grife, nome grife, marca grife, verbo, notas em comum, frase de início, frase do verbo)
PARES = [
 ('p1', 'cdn_man', 'MAN', 'one_million', '1 MILLION', 'RABANNE', 'LEMBRA O', ['menta', 'canela', 'couro', 'toranja'], 'o Club de Nuit Man', 'lembra o One'),
 ('p2', 'blue_iconic', 'BLUE ICONIC', 'bleu', 'BLEU DE CHANEL', 'CHANEL', 'LEMBRA O', ['toranja', 'gengibre', 'incenso', 'cedro'], 'o Blue Iconic', 'lembra o Bleu'),
 ('p3', 'urban_man', 'URBAN MAN', 'mr_burberry', 'MR. BURBERRY', 'BURBERRY', 'LEMBRA O', ['lavanda', 'cardamomo', 'cedro', 'menta'], 'o Urban Man lembra', 'lembra o Mr'),
 ('p4', 'urban_elixir', 'URBAN MAN ELIXIR', 'sauvage', 'SAUVAGE', 'DIOR', 'VAI PRO LADO DO', ['bergamota', 'pimenta_rosa', 'lavanda', 'vetiver'], 'Já o Urban', 'vai pro lado do Sauvage'),
 ('p5', 'lionheart_man', 'LIONHEART', 'le_male_elixir', 'LE MALE ELIXIR', 'JEAN PAUL GAULTIER', 'LEMBRA O', ['lavanda', 'mel', 'baunilha', 'tabaco'], 'o Lionheart lembra', 'lembra o Le'),
 ('p6', 'sillage', 'SILLAGE', 'smw', 'SILVER MOUNTAIN WATER', 'CREED', 'LEMBRA O', ['groselha', 'bergamota', 'sandalo', 'limao'], 'o Sillage', 'lembra o Silver'),
 ('p7', 'milestone', 'MILESTONE', 'millesime', 'MILLÉSIME IMPÉRIAL', 'CREED', 'LEMBRA O', ['marinhas', 'frutas_vermelhas', 'bergamota', 'limao'], 'o Milestone', 'lembra o Millésime'),
 ('p8', 'precieux', 'PRÉCIEUX I', 'absolu_aventus', 'ABSOLU AVENTUS', 'CREED', 'LEMBRA O', ['abacaxi', 'pimenta_rosa', 'limao', 'patchouli'], 'o Précieux', 'lembra o Absolu'),
 ('p9', 'cdn_oud', 'OUD', 'erba_pura', 'ERBA PURA', 'XERJOFF', 'PUXA PRO', ['pessego', 'abacaxi', 'baunilha', 'bergamota'], 'o Club de Nuit Oud', 'puxa pro'),
 ('p10', 'cdn_woman', 'WOMAN', 'coco_mlle', 'COCO MADEMOISELLE', 'CHANEL', 'LEMBRA O', ['laranja', 'rosa', 'jasmim', 'patchouli'], 'o Club de Nuit Woman', 'lembra o Coco'),
 ('p11', 'intense_woman', 'INTENSE WOMAN', 'noir_de_noir', 'NOIR DE NOIR', 'TOM FORD', 'LEMBRA O', ['rosa', 'acafrao', 'oud', 'patchouli'], 'o Intense Woman', 'lembra o Noir'),
 ('p12', 'lionheart_woman', 'LIONHEART WOMAN', 'goddess', 'GODDESS', 'BURBERRY', 'LEMBRA O', ['baunilha', 'lavanda', 'cacau', 'gengibre'], 'o Lionheart Woman', 'lembra o Goddess'),
 ('p13', 'untold', 'UNTOLD', 'br540', 'BACCARAT ROUGE 540', 'MAISON FRANCIS KURKDJIAN', 'LEMBRA O', ['acafrao', 'jasmim', 'cedro', 'baunilha'], 'Já o Untold', 'lembra o Baccarat'),
 ('p14', 'white_imperiale', 'WHITE IMPERIALE', 'delina_exclusif', 'DELINA EXCLUSIF', 'PARFUMS DE MARLY', 'VAI PRO LADO DO', ['lichia', 'rosa', 'incenso', 'baunilha'], 'o White Imperiale', 'vai pro lado do Delina'),
]
NOME_NOTA = {'menta': 'MENTA', 'canela': 'CANELA', 'couro': 'COURO', 'toranja': 'TORANJA', 'gengibre': 'GENGIBRE', 'incenso': 'INCENSO',
             'cedro': 'CEDRO', 'lavanda': 'LAVANDA', 'cardamomo': 'CARDAMOMO', 'bergamota': 'BERGAMOTA', 'pimenta_rosa': 'PIMENTA-ROSA',
             'vetiver': 'VETIVER', 'mel': 'MEL', 'baunilha': 'BAUNILHA', 'tabaco': 'TABACO', 'groselha': 'GROSELHA', 'cha_verde': 'CHÁ VERDE',
             'sandalo': 'SÂNDALO', 'marinhas': 'NOTAS DO MAR', 'frutas_vermelhas': 'FRUTAS VERMELHAS', 'limao': 'LIMÃO', 'abacaxi': 'ABACAXI',
             'patchouli': 'PATCHOULI', 'pessego': 'PÊSSEGO', 'laranja': 'LARANJA', 'rosa': 'ROSA', 'jasmim': 'JASMIM', 'acafrao': 'AÇAFRÃO',
             'oud': 'OUD', 'cacau': 'CACAU', 'lichia': 'LICHIA', 'betula': 'BÉTULA', 'maca': 'MAÇÃ'}

# ---------------- âncoras ----------------
S = dict(capa=0, prom=T('Então anota'), masc=T('Começando pelos'), creed=T('E a Creed aparece'), grupo=T('E antes que'),
         fem=T('Só que a linha'), aven=T('Mas o mais copiado'), ponte=T('E se você ficou'), cta=T('Salva esse vídeo'))
for p in PARES:
    S[p[0]] = T(p[8], S['masc'] if p[0] in ('p1',) else 0)
# p9 "o Club de Nuit Oud" e p10 "o Club de Nuit Woman" precisam vir depois das cenas anteriores
S['p9'] = T('o Club de Nuit Oud', S['p8']); S['p10'] = T('o Club de Nuit Woman', S['fem'])
K = dict(dezes=T('dezessete'), quinze=T('quinze'), final=T('fica até o final'), tres=T('três versões'),
         onde=T('onde achar'), orig=T('originais'), preco=T('preço bom'), entra=T('entra no meu grupo'), link=T('link tá na bio'),
         copiado=T('mais copiado'), aventus=T('Aventus, da Creed', S['aven']), tresx=T('três vezes'), classico=T('Intense Man clássico'),
         extrait=T('no Extrait') + 0.08, limited=T('Limited Edition'), comeca=T('começa pelo Aventus'), qual=T('escolher qual'),
         segue=T('segue a Valota'))
for p in PARES: K[p[0] + 'v'] = T(p[9], S[p[0]])

ORD = ['capa', 'prom', 'masc'] + [f'p{i}' for i in range(1, 7)] + ['creed', 'p7', 'p8', 'p9', 'grupo', 'fem'] + [f'p{i}' for i in range(10, 15)] + ['aven', 'ponte', 'cta']
FIMC = {k: (S[ORD[i + 1]] if i + 1 < len(ORD) else END + 1) for i, k in enumerate(ORD)}

# ---------------- fundo de notas: sprites por cena (determinístico) ----------------
NOTAS_CENA = {'capa': ['abacaxi', 'rosa', 'lavanda', 'acafrao', 'baunilha', 'bergamota', 'mel', 'groselha'],
              'prom': ['abacaxi', 'betula', 'groselha', 'maca'], 'masc': ['lavanda', 'menta', 'cedro', 'bergamota'],
              'creed': ['groselha', 'bergamota', 'marinhas', 'abacaxi'], 'grupo': ['rosa', 'baunilha', 'abacaxi', 'lavanda', 'acafrao'],
              'fem': ['rosa', 'jasmim', 'lichia', 'baunilha'], 'aven': ['abacaxi', 'betula', 'groselha', 'maca'],
              'ponte': ['abacaxi', 'betula', 'groselha', 'maca'], 'cta': ['abacaxi', 'rosa', 'lavanda', 'acafrao', 'baunilha', 'bergamota']}
for p in PARES: NOTAS_CENA[p[0]] = p[7]
# slots (centro x, y, tamanho, profundidade): 0 = fundo nítido e pequeno · 1 = meio · 2 = frente grande e desfocada
SLOTS = [(140, 330, 190, 0), (945, 300, 180, 0), (300, 610, 150, 0), (790, 560, 160, 0), (95, 860, 200, 0), (985, 820, 190, 0),
         (160, 1200, 180, 0), (920, 1180, 170, 0), (540, 1700, 210, 0),
         (100, 560, 290, 1), (975, 1040, 270, 1), (120, 1560, 300, 1), (960, 1620, 280, 1),
         (-40, 140, 600, 2), (1120, 1800, 640, 2)]
rng = random.Random(106)
NOTAS = []
for k in ORD:
    lst = NOTAS_CENA[k]; off = rng.randrange(len(lst)); alt = rng.random() < .5
    for j, (x, y, s, d) in enumerate(SLOTS):
        if d == 2 and alt: x = 1080 - x   # alterna o canto da frente (espelha na horizontal)
        NOTAS.append(dict(k=k, img=lst[(j + off) % len(lst)], x=x + rng.randint(-30, 30), y=y + rng.randint(-30, 30),
                          s=round(s * rng.uniform(.88, 1.12)), d=d, r=rng.randint(-25, 25), ph=round(rng.uniform(0, 6.28), 2),
                          t0=S[k], t1=FIMC[k]))

# ---------------- frascos (proporção) ----------------
AR = {}
for f in os.listdir(P + BANCO + PASTA_FR):
    if f.endswith('.png'): AR[f[:-4]] = png_ar(P + BANCO + PASTA_FR + '/' + f)

# ---------------- legenda (texto escrito, nomes em amarelo) ----------------
NOMES = {'club', 'nuit', 'man', 'woman', 'blue', 'iconic', 'urban', 'elixir', 'lionheart', 'sillage', 'milestone', 'precieux', 'oud',
         'intense', 'untold', 'white', 'imperiale', 'extrait', 'limited', 'edition', 'one', 'million', 'bleu', 'chanel', 'mr',
         'burberry', 'sauvage', 'male', 'silver', 'mountain', 'water', 'creed', 'millesime', 'imperial', 'absolu', 'aventus', 'erba',
         'pura', 'xerjoff', 'coco', 'mademoiselle', 'noir', 'tom', 'ford', 'goddess', 'baccarat', 'rouge', '540', 'delina', 'exclusif',
         'armaf', 'valota', 'parfum', 'whatsapp'}
def nome(i):
    w = NW[i]
    if w == 'de': return 0 < i < len(NW) - 1 and ((NW[i - 1] == 'club' and NW[i + 1] == 'nuit') or (NW[i - 1] == 'noir' and NW[i + 1] == 'noir') or (NW[i - 1] == 'bleu'))
    if w == 'le': return i < len(NW) - 1 and NW[i + 1] == 'male'
    return w in NOMES
grupos, cur = [], []
for i, w in enumerate(W):
    cand = ' '.join([W[j]['word'] for j in cur] + [w['word']])
    meio_nome = cur and nome(i) and nome(cur[-1]) and len(cand) <= 30
    comeca_nome = cur and nome(i) and not nome(cur[-1]) and len(cand) > 16
    if cur and not meio_nome and (comeca_nome or len(cand) > 24 or re.search(r'[.?!,]$', W[cur[-1]]['word'])): grupos.append(cur); cur = []
    cur.append(i)
grupos.append(cur)
CON = {'da', 'do', 'de', 'dos', 'o', 'a', 'no', 'na', 'e', 'com', 'pra', 'pro', 'pras', 'um', 'por', 'que', 'em', 'meu', 'qual', 'das', 'pelo', 'pelos', 'esses', 'nao'}
for k in range(len(grupos) - 1):
    while len(grupos[k]) > 1 and NW[grupos[k][-1]] in CON and not nome(grupos[k][-1]) and not re.search(r'[.?!,]$', W[grupos[k][-1]]['word']):
        grupos[k + 1].insert(0, grupos[k].pop())
LEG = [{'t0': round(max(0, W[g[0]]['start'] - ADI), 3), 't1': round((W[g[-1] + 1]['start'] - ADI) if g[-1] + 1 < len(W) else FIM + 0.5, 3),
        'p': [{'w': re.sub(r'[.,?!]', '', W[j]['word']), 'h': nome(j)} for j in g]} for g in grupos]
LEG[0]['t0'] = 0

# ---------------- efeitos (sem música: ela põe no Instagram) ----------------
FX = [(0.0, 'vidro_tilintar', .35), (0.05, 'whoosh_suave', .35)]
for k in ['prom', 'masc', 'creed', 'grupo', 'fem', 'aven', 'cta']: FX.append((S[k], 'whoosh_suave', .32))
for p in PARES: FX += [(S[p[0]], 'whoosh_rapido', .22), (K[p[0] + 'v'], 'pop_leve', .28)]
FX += [(K['dezes'], 'pop_leve', .35), (K['quinze'], 'pop_leve', .35), (K['final'], 'suspense_dun', .3), (K['tres'], 'impact_grave', .3),
       (S['masc'] + .05, 'impact_grave', .25), (S['fem'] + .05, 'impact_grave', .25), (S['creed'] + .05, 'impact_grave', .25),
       (K['orig'], 'click_ui', .3), (K['preco'], 'click_ui', .3), (K['entra'], 'pop_leve', .4), (K['link'], 'ding_notificacao', .35),
       (K['aventus'], 'plim_brilho_magico', .35), (K['tresx'] + .05, 'carimbo', .35), (K['classico'], 'pop_leve', .35),
       (K['extrait'], 'pop_leve', .35), (K['limited'], 'pop_leve', .35), (K['qual'], 'click_ui', .3),
       (S['cta'], 'ding_notificacao', .3), (K['segue'], 'pop_leve', .35)]
FX.sort()
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
for s_ in sfx:
    if not os.path.exists(P + s_['file']): raise SystemExit('efeito não existe: ' + s_['file'])

def linha_notas(lst):   # até 3 notas, sem passar de ~34 letras (não pode cortar na borda)
    out = []
    for x in lst[:3]:
        if len(' · '.join(out + [NOME_NOTA[x]])) > 34: break
        out.append(NOME_NOTA[x])
    return ' · '.join(out)
PJ = [dict(k=p[0], img=p[1], var=p[2], g=p[3], gn=p[4], gm=p[5], verbo=p[6], notas=linha_notas(p[7]),
           num=i + 1, cat='MASCULINO' if i < 9 else 'FEMININO') for i, p in enumerate(PARES)]
D = dict(S=S, K=K, FIMC=FIMC, FIM=FIM, END=END, LEG=LEG, NOTAS=NOTAS, AR=AR, PARES=PJ, BANCO=BANCO, PASTA_FR=PASTA_FR)
html = open(M + 'template.html').read().replace('/*DADOS*/', 'window.D=' + json.dumps(D, ensure_ascii=False) + ';')
open(P + 'index.html', 'w').write(html); json.dump(D, open(P + 'dados.json', 'w'), ensure_ascii=False)
json.dump({'narracao': {'file': 'narracao_175.wav', 'volume': 1}, 'sfx': sfx}, open(P + 'audio_map_175.json', 'w'), indent=1)
print('fim fala', FIM, '| END', END, '| legendas', len(LEG), '| sfx', len(sfx), '| notas', len(NOTAS))
for k in ORD: print(f'  {k:6s} {S[k]:6.2f} → {FIMC[k]:6.2f}  ({FIMC[k] - S[k]:.2f} s)')
