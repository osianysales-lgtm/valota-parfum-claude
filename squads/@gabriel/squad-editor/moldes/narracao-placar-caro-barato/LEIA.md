# Molde NARRAÇÃO "PLACAR CARO × BARATO" · PETRÓLEO (1º uso: v119 "caro × barato pra cada ocasião", 02/12/2026)
Ref.: reel DfaPRuQuCV_ (talking head, 11 pares caro × barato em ENCONTRO/BALADA/TRABALHO/PRA TUDO). Pedido: "mais legal, mais criativo, chamativo".
Visual: petróleo aveludado + faixa dourada + poeira + notas flutuando (notas/ copiadas do v117). Cada par = 1 cena com corte lateral:
CARO à esquerda (foto da grife em card branco, caros/<k>.jpg, aparada com sharp trim) + nome + marca + preço RISCADO no "vira"
· selo VIRA → no meio · BARATO à direita (frascos/<k>.png recortado, silhueta escura que acende no nome) + preço âmbar (ou "SÓ IMPORTADO")
· PLACAR "ECONOMIA ACUMULADA" (y 1210) rola a cada preço barato e mostra "+ R$ x NO BOLSO".
Título fixo 2 linhas y 252: "O CARO E O BARATO DO SEU DIA" + pílula da ocasião (troca na palavra). Capa = gancho escrito 5,8 s.
CTA do grupo no meio (grupo.png = marcas/valota-parfum/grupo-whatsapp.png). Fim: SÓ NESSES 9 PARES + R$ total rolando + frascos + carimbo.
Dados dos pares no gen.py (PARES: caro img/nome/marca/preço/t nome/t preço · barato idem · t "vira" · carimbo opcional).
Fluxo: roteiro.txt + roteiro_voz.txt → node tools/voz.js → VEL=1.75 cortar_pausas_energia.py → filtro de ronco (narracao_175_limpa.wav, o gen usa se existir)
→ frascos (José) + caros/ → VEL=1.75 python3 moldes/narracao-placar-caro-barato/gen.py output/vN/ → daphne --quadros → plano → daphne.
