# Molde NARRAÇÃO "DADOS" · CREME LIMPO (1º uso: v123, 04/12/2026)
Ref.: reel Df0fb3bJnIG (homem ou mulher: quem tem o nariz melhor?). Pedido: "não deixa o layout poluído, faz com a cor creme".
Visual: creme liso, título fixo 2 linhas (46 px, y 250) com tracinho âmbar; UM visual por cena (número gigante, barras, pílula, gráfico, balões de conversa);
frases dentro da cena TROCAM (fases), não empilham; fonte do estudo pequena (30 px, y 1388); legenda ≤3 palavras/20 caracteres, 1 destaque âmbar.
Fluxo: roteiro.txt (falado, números por extenso) + roteiro_voz.txt (mesmo nº de palavras) → tools/voz.js → cortar_pausas_energia.py (VEL=1.75)
→ filtro de ronco → copiar fontes/ → python3 moldes/narracao-dados-creme-limpo/gen.py output/vN/ → daphne --quadros → plano → aprovar → daphne.
DISP no gen.py troca número falado por número na legenda ("cinquenta por cento" → 50%). Cenas = CORTES por índice de palavra.
