# Molde NARRAÇÃO "UM LEÃO PRA CADA OCASIÃO" · PETRÓLEO LIMPO (1º uso: v122, 04/12/2026)
Ref.: reel DgS41zQu7Rh (@donperfume.hombre, 4 Asad). Pedido: "igual, mesma copy, sem poluição, bonito e criativo".
Visual: petróleo + HALO grande na cor da família atrás do frasco (âmbar/menta/rosa antigo/pimenta), 1 frasco por cena (500 px),
notas em pílulas (uma por vez, posição fixa), ocasiões em pílulas com emoji, carimbo "O LEÃO DA X". UM detalhe por cena:
estrelas+👀 / ondas+balão QUAL HOTEL? / corações / ondas de projeção+👑. Sem notas flutuando, sem fogos, sem poeira.
Comparativo com o inspirado + preço dos dois (p1). CTA do grupo no meio. Resumo: 4 frascos acendem + pergunta + barra de comentário.
Título fixo y 252 (2 linhas) com pílula "1 DE 4". Legenda ≤ 3 palavras/20 caracteres; legenda_disp.json troca número falado por "R$ 140".
Fluxo: roteiro.txt + roteiro_voz.txt (pronúncias) → tools/voz.js → cortar_pausas_energia.py (VEL=1.75) → filtro de ronco
→ frascos (biblioteca → José) → VEL=1.75 python3 moldes/narracao-leao-por-ocasiao/gen.py output/vN/ → daphne --quadros → plano → aprovar → daphne.
Âncoras por índice de palavra no gen.py (S, K, PERF): imprimir palavras_1x.json com índice antes.
