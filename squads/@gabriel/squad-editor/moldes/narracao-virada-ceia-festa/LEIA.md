# Molde NARRAÇÃO "VIRADA: CEIA OU FESTA" · PETRÓLEO (1º uso: v117, 02/12/2026, aprovado com "manda ve")
Derivado do narracao-cor-da-virada (v116). Estrutura OCASIÃO × GOSTO: capa (🏠 ≠ 🎉, sem entregar perfume) → seção CEIA (cena calma, sem fogos)
→ 3 perfumes (chip "🏠 CEIA · DOCE LEVE") → CTA grupo no meio → seção FESTA (fogos) → 3 perfumes → fim com 6 frascos em 2 grupos.
Cada perfume: nome GB · marca · frasco com brilho da ocasião (ceia #F4F1EA, festa #FFC93C) · card LEMBRA O · etiqueta "E CUSTA QUANTO?" que vira no preço · carimbo.
Dados em gen.py: S/ORD (cenas), SEC (seções), PERF (PF(...)), FILA, NOTAS_CENA. Fluxo = igual ao cor-da-virada (voz → cortar_pausas → filtro ronco → frascos+hull.js → José → notas → gen.py → daphne --quadros → plano → daphne).
Atenção: emoji dentro de .pil span tem que ser <b class="emo">, senão herda a borda da pílula.
