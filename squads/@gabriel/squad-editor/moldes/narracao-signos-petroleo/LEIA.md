# Molde NARRAÇÃO "PERFUME DE CADA SIGNO" PETRÓLEO (1º uso: v101 parte 1 + v102 parte 2, 28/11/2026)
Ref.: reel @la.utileria Dd2oG7goD5z. Capa: "PARTE N" + SEU PERFUME / ENTREGA O / SEU SIGNO (SIGNO amarelo) + pílula + foto do encontro
em card inclinado + medalhões dos signos (o último "?" amarelo pulsando = o de "cheiro de dinheiro").
1 tela por signo: tira de progresso no topo · medalhão amarelo + NOME DO SIGNO · pílula do traço · frasco real à esquerda ·
tag ÁRABE (amarela) / GRIFE (creme) · notas em pílulas que entram na palavra · LEMBRA O (frasco da grife pequeno) · foto real em card
(centro=True quando entra antes do frasco, ex.: leão) · pílula-resumo amarela. Parte 1 fecha com "OS OUTROS 8 SIGNOS / SAEM NA PARTE 2";
parte 2 tem ponte (4 ✓ + 4 acesos), Capricórnio escondido ("O MAIS PERIGOSO", borrado + "?"), a volta pro encontro (DINHEIRO) e CTA salva + segue.
Símbolos dos signos: Unicode + U+FE0E na fonte 'Apple Symbols' (sai em traço, sem emoji colorido).
Fluxo: roteiro.txt + roteiro_voz.txt (mesmo nº de palavras) → node tools/voz.js → aprovar voz →
VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/ → fontes/ + frascos/ + fotos/ →
VEL=1.75 python3 moldes/narracao-signos-petroleo/gen.py output/vN/ 1|2 → node daphne.js ... --quadros (revisar) → plano.json → daphne com audio_map_175.json.
Frascos: fimgs.net/mdimg/perfume/o.<ID>.jpg (ou perfume-thumbs/375x500.<ID>.2x.jpg quando o "o." vier pequeno) →
direcao-de-arte/ferramentas/recortar-fundo-branco.swift → aparar-recorte.swift (frasco BRANCO, ex.: Silver Mountain Water: recortar-objeto.swift x y).
Banco de frascos e fotos deste vídeo: output/frascos-signos/ e output/fotos-signos/ (Commons, crédito na foto).
Para outro tema de signo: trocar SIGNOS/CAPA/PROX/PONTE/FINAL/CTA no gen.py (âncoras A('palavra','palavra-anterior', off)).
ATUALIZAÇÃO 28/11 (reprovação dos recortes): frascos refeitos pela Lupa (agents/lupa.agent.md) com fonte oficial + tools/recorte_fino.py;
fotos SEM crédito escrito (cr=None; o gen.py grava CREDITOS-FOTOS.txt na pasta). Foto do encontro = Bruce Mars (StockSnap, CC0).
