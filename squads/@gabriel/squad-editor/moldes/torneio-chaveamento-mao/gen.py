# v112 TORNEIO · monta a linha do tempo (pausas entre duelos), o áudio com respiros, os efeitos e a legenda
# Uso: ../../.venv-whisper/bin/python gen.py   (na pasta do vídeo)
import json, wave, numpy as np

VEL = 1.5
P = json.load(open('palavras_1x.json'))['palavras']
linhas = open('roteiro_map.txt').read().strip().split('\n')
for w in P: w['s'] = w['start'] / VEL; w['e'] = w['end'] / VEL

# palavras por linha
L = []; i = 0
for l in linhas:
    n = len(l.split()); L.append((i, i + n - 1)); i += n
assert i == len(P), (i, len(P))

# take: (nome, entra, pega, sobe, sai, capX, capY, bbox repouso)
TAKES = {
 'A': dict(ent=24.20, pega=25.80, sobe=25.93, sai=26.50, cap=(506, 416), bb=(416, 416, 596, 1112)),
 'C': dict(ent=54.60, pega=55.55, sobe=55.68, sai=56.06, cap=(490, 616), bb=(368, 616, 612, 1112)),
 'D': dict(ent=75.20, pega=76.20, sobe=76.38, sai=76.72, cap=(485, 624), bb=(328, 624, 640, 1112)),
}
# duelos: linha, token em que os frascos entram, token da decisão (vencedor falado), esquerda, direita, vencedor, fase, rótulo
D = [
 (1, 0, 18, 'bleu-de-chanel', 'sauvage', 'L', 'r16', 0),
 (2, 0, 21, 'dylan-blue', 'nishane-hacivat', 'R', 'r16', 1),
 (3, 0, 15, 'absolu-aventus', 'silver-mountain-water', 'L', 'r16', 2),
 (4, 0, 24, 'y-edp', 'myslf', 'R', 'r16', 3),
 (5, 0, 27, 'ultra-male', 'le-beau-le-parfum', 'L', 'r16', 4),
 (6, 0, 20, 'le-male-elixir', 'stronger-with-you-intensely', 'R', 'r16', 5),
 (7, 0, 22, 'bentley-intense', 'bentley-azure', 'L', 'r16', 6),
 (8, 0, 31, 'versace-pour-homme', 'the-one-edp', 'L', 'r16', 7),
 (9, 6, 35, 'bleu-de-chanel', 'nishane-hacivat', 'R', 'qf', 0),
 (10, 0, 11, 'absolu-aventus', 'myslf', 'L', 'qf', 1),
 (11, 0, 13, 'stronger-with-you-intensely', 'ultra-male', 'L', 'qf', 2),
 (12, 0, 23, 'bentley-intense', 'versace-pour-homme', 'R', 'qf', 3),
 (13, 3, 29, 'versace-pour-homme', 'stronger-with-you-intensely', 'L', 'sf', 1),
 (14, 0, 26, 'nishane-hacivat', 'absolu-aventus', 'R', 'sf', 0),
 (15, 5, 32, 'absolu-aventus', 'versace-pour-homme', 'L', 'f', 0),
]
ORDEM_TAKES = ['A', 'C', 'D', 'C', 'A', 'D', 'C', 'A', 'D', 'A', 'C', 'D', 'A', 'C', 'A']

# ---------- respiros (segundos inseridos ANTES da linha k) ----------
GAP = {k: 0.0 for k in range(len(linhas) + 1)}
GAP[1] = 0.9            # vinheta OITAVAS depois da abertura
GAP[9] = 0.5            # antes das quartas
GAP[13] = 0.5           # antes da semi
GAP[15] = 0.6           # antes da final
GAP[16] = 2.2           # comemoração do campeão
GAP[17] = 0.5           # depois do VAR
FIM_EXTRA = 1.6
# depois de cada duelo: a mão precisa sair e a miniatura voar antes da próxima linha
for j, (ln, ta, td, *_r) in enumerate(D):
    tk = TAKES[ORDEM_TAKES[j]]
    t_dec = P[L[ln][0] + td]['s']
    fim_acao = t_dec + (tk['sai'] - tk['pega']) + 0.75
    prox = P[L[ln][1] + 1]['s'] if ln + 1 < len(linhas) else fim_acao
    GAP[ln + 1] = max(GAP[ln + 1], round(fim_acao - prox + 0.15, 2), 0.35)

# deslocamento acumulado por linha
corte = []  # (tempo original do corte, segundos inseridos)
for k in range(1, len(linhas)):
    a = P[L[k - 1][1]]['e']; b = P[L[k][0]]['s']
    corte.append(((a + b) / 2, GAP[k]))
def T(t):
    s = 0
    for c, g in corte:
        if t >= c: s += g
    return t + s
for w in P: w['S'] = round(T(w['s']), 3); w['E'] = round(T(w['e']), 3)

# ---------- áudio com respiros ----------
wv = wave.open('narracao_150.wav'); sr = wv.getframerate(); ch = wv.getnchannels(); sw = wv.getsampwidth()
a = np.frombuffer(wv.readframes(wv.getnframes()), dtype=np.int16).reshape(-1, ch)
pedacos = []; ini = 0
for c, g in corte:
    k = int(round(c * sr)); pedacos.append(a[ini:k]); pedacos.append(np.zeros((int(round(g * sr)), ch), np.int16)); ini = k
pedacos.append(a[ini:]); pedacos.append(np.zeros((int(FIM_EXTRA * sr), ch), np.int16))
out = np.concatenate(pedacos)
o = wave.open('narracao_final.wav', 'wb'); o.setnchannels(ch); o.setsampwidth(sw); o.setframerate(sr); o.writeframes(out.tobytes()); o.close()
DUR = round(len(out) / sr, 3)

# ---------- eventos ----------
def W(ln, tk): return P[L[ln][0] + tk]
duelos = []
for j, (ln, ta, td, esq, dir_, ven, fase, jogo) in enumerate(D):
    tk = ORDEM_TAKES[j]; X = TAKES[tk]
    t_ap = W(ln, ta)['S'] - 0.15
    t_dec = W(ln, td)['S'] + 0.05
    fim = T(P[L[ln][1]]['e']) + GAP[ln + 1] - 0.1
    duelos.append(dict(i=j, linha=ln, fase=fase, jogo=jogo, esq=esq, dir=dir_, ven=ven, take=tk,
        ap=round(t_ap, 3), dec=round(t_dec, 3),
        mao_ini=round(t_dec - (X['pega'] - X['ent']), 3),
        sobe=round(t_dec + (X['sobe'] - X['pega']), 3),
        sai=round(t_dec + (X['sai'] - X['pega']), 3), fim=round(fim, 3)))

vin = {
 'oitavas': (W(0, 19)['S'], W(1, 0)['S'] - 0.1),
 'quartas': (W(9, 0)['S'] - 0.35, W(9, 6)['S'] - 0.05),
 'semi': (W(13, 0)['S'] - 0.35, W(13, 3)['S'] - 0.05),
 'final': (W(15, 0)['S'] - 0.45, W(15, 5)['S'] - 0.05),
}
campeao = round(duelos[-1]['sai'] + 0.15, 3)
var = (W(16, 0)['S'] - 0.1, W(17, 0)['S'] - 0.1)
cta = (W(17, 0)['S'] - 0.1, DUR)
seguir = W(17, 1)['S']

# ---------- legenda (grupos de até 6 palavras, quebra em pontuação) ----------
NOMES = ['Bleu', 'Chanel', 'Sauvage', 'Dylan', 'Blue', 'Nishane', 'Absolu', 'Aventus', 'Silver', 'Mountain', 'Water', 'Yves', 'Saint', 'Lau', 'rent', 'Y', 'MYSLF',
         'Jean', 'Paul', 'Gaultier', 'Ultra', 'Male', 'Le', 'Beau', 'Elixir', 'Stronger', 'With', 'You', 'Bentley', 'Intense', 'Azure', 'Versace', 'Pour', 'Homme',
         'The', 'One', 'Creed', 'Creed,', 'VAR', 'oitavas', 'quartas', 'semifinal', 'final', 'campeão', 'campeonato', 'eliminatória', 'semi']
grupos = []; g = []
for k, w in enumerate(P):
    g.append(k)
    txt = w['word']
    if len(g) >= 6 or txt[-1] in ',.:' or k == len(P) - 1:
        grupos.append(g); g = []
LEG = []
for gi, g in enumerate(grupos):
    ws = []
    for k in g:
        t = P[k]['word']
        if t == 'Lau': continue
        if t.startswith('rent'): t = 'Laurent' + t[4:]
        if t == 'Saint' and P[k + 1]['word'] == 'Lau': t = 'Saint'
        base = t.strip(',.:')
        ws.append(dict(t=t, s=P[k]['S'], dest=base in NOMES or base in ('Laurent',)))
    ini = P[g[0]]['S'] - 0.05
    fimg = (P[grupos[gi + 1][0]]['S'] - 0.05) if gi + 1 < len(grupos) else DUR
    fimg = min(fimg, P[g[-1]]['E'] + 0.9)
    LEG.append(dict(a=round(ini, 3), b=round(fimg, 3), w=ws))

# ---------- efeitos ----------
FX = []
for d in duelos:
    FX += [(d['ap'], 'whoosh_rapido', .22), (d['dec'], 'impact_grave', .55), (d['dec'] + .04, 'carimbo', .30)]
for nm, (a_, b_) in vin.items():
    FX += [(a_, 'whoosh_suave', .45)]
FX += [(vin['final'][0] - 1.6, 'riser_curto', .35), (campeao, 'shine_brilho', .55), (campeao + .05, 'impact_grave', .45),
       (var[0] + .05, 'glitch_digital', .30), (var[0] + 1.25, 'ding_acerto', .45), (seguir + .1, 'click_ui', .55)]
FX += [(0.25 + 0.12 * k, 'pop_leve', .10) for k in range(0, 16, 3)]
sfx = [{'file': f'../../biblioteca_audio/efeitos/{f}.mp3', 't': round(t, 3), 'volume': v} for t, f, v in FX]
json.dump({'narracao': {'file': 'narracao_final.wav', 'volume': 1}, 'sfx': sfx}, open('audio_map.json', 'w'), indent=1)

DADOS = dict(DUR=DUR, duelos=duelos, vin={k: [round(a_, 3), round(b_, 3)] for k, (a_, b_) in vin.items()}, campeao=campeao,
             var=[round(var[0], 3), round(var[1], 3)], cta=[round(cta[0], 3), round(cta[1], 3)], seguir=round(seguir, 3), LEG=LEG, TAKES=TAKES,
             abertura_fim=round(W(0, 19)['S'], 3))
json.dump(DADOS, open('dados.json', 'w'), ensure_ascii=False, indent=0)
print('DUR', DUR, '| duelos', len(duelos), '| legendas', len(LEG), '| sfx', len(sfx))
for d in duelos: print(d['fase'], d['jogo'], d['esq'][:10], 'x', d['dir'][:10], 'ven', d['ven'], 'take', d['take'], 'ap', d['ap'], 'mao', d['mao_ini'], 'dec', d['dec'], 'sai', d['sai'], 'fim', d['fim'])
print('vin', DADOS['vin'], 'campeao', campeao, 'var', DADOS['var'], 'cta', DADOS['cta'])
