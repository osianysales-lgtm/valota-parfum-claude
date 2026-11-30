# Molde NARRAÇÃO RANKING 4 → 1 CREME (1º uso: v104 "4 árabes que não saem nem depois do banho", 29/11/2026)
Ref.: reel @tidaleperfumaria DeAUeFZiI_8 (talking head). Ela pediu narração igual, mesmo gancho, cor vista no feed (estava todo petróleo → CREME).
Capa: 4 PERFUMES ÁRABES / QUE NÃO SAEM NEM / [TOMANDO BANHO em caixa petróleo, letra amarela] + pílula contorno "e o último não sai da cabeça"
+ foto do chuveiro em card inclinado + 4 frascos borrados com "?" (Nº 4…Nº 1) e gotas caindo; no "último" o Nº 1 ganha anel amarelo. Prévia feed34.png OK.
1 tela por perfume: tira 4·3·2·1 no topo · NÚMERO + círculo petróleo com número amarelo · notas em medalhão com foto real (rótulo quebra em 2 linhas)
· frasco oficial grande com halo âmbar · LEMBRA O (frasco da grife à direita) · nome GB + marca · pílulas petróleo/amarelo no rodapé que entram na palavra
· foto real opcional (abraço) entra GRANDE no centro e esconde frasco/notas/lembra · "pre" em caixa (AGORA FICA PERIGOSO) antes do número; se vier depois
do número (nº 1, "o que eu não tiro da cabeça"), entra no lugar das notas · nº 1 borrado com "?" até o nome.
Ponte: 2 linhas + "O CONSELHO É SIMPLES" + 4 frascos que ficam cinza + carimbo NÃO PASSA + "NENHUM DESSES 4". CTA do grupo do WhatsApp + segue + assinatura.
Regra da paleta: nada de texto âmbar/amarelo direto no bege (amarelo só dentro de caixa petróleo).
Fluxo: roteiro.txt + roteiro_voz.txt → node tools/voz.js → aprovar voz → VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/
→ fontes/ frascos/ notas/ (420 px quadradas) fotos/ → VEL=1.75 python3 moldes/narracao-ranking-creme/gen.py output/vN/ → node daphne.js … --quadros (revisar)
→ plano.json (plano.js preparar/aprovar) → daphne com audio_map_175.json --workers 2.
Cuidado nas âncoras A(): palavra repetida pega a 1ª ocorrência ("Quer" do CTA virou o "quer" de "homem que quer" → A('Quer', 'desses')).
Banco deste vídeo: output/frascos-banho/ (frascos Lupa + notas musgo/açafrão/pralinê + foto do chuveiro). Efeito novo: biblioteca_audio/efeitos/agua_chuveiro.mp3.
Frascos: Shopify oficial lattafa-usa.com e frenchavenue.com; Hawas Black (fundo branco, frasco preto) saiu melhor no recortar-fundo-branco.swift
(o Vision deixou halo branco grosso na tampa); God of Fire sem "simetrico" (tampa assimétrica).
