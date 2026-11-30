# Molde NARRAÇÃO GUIA COM FUNDO DE NOTAS · PETRÓLEO (1º uso: v106 "Guia rápido da linha Club de Nuit", 30/11/2026)
Ref.: carrossel @aromaderespeito DfmaKkAleyf (18 pares Armaf × grife; Maleka × BDK Impadia caiu por não ter conferência).
Pedido dela: "deixa o fundo com notas, dá uma diferenciada, todos os vídeos estão tão iguais" → fundo = FOTOS REAIS DAS NOTAS do par voando em 3 profundidades
(15 sprites/cena: trás nítidas, meio, frente grandes e desfocadas; frente espelhada em cenas alternadas; sorteio fixo random.Random(106)).
Na troca de par as notas explodem pra fora e as novas vêm do fundo + flash leve. Zoom de câmera sutil.
Capa (estática em t=0): 1 LINHA,<br><em>15</em> GRIFES (15 amarelo sólido, gradiente âmbar ficou escuro) + ESCONDIDAS amarelo em caixa petróleo + leque de 7 frascos.
Promessa: contadores 17 FRASCOS / 15 GRIFES + 3 silhuetas com "?" + carimbo 3 VERSÕES DO MESMO. Cartelas MASCULINOS / A CREED APARECE DE NOVO / FEMININOS.
Par (~1,6–2 s): chip "MASCULINO · 01/17" · CLUB DE NUIT · variante (fit 860 px) · linha de notas em y 466 (linha_notas: até 3 notas, ≤34 caracteres)
· frasco Armaf cx 330 base 1290 h 640 · no verbo ("lembra o…") a grife entra pela direita cx 770 base 1180 h 400 + chip do verbo + nome/marca em (590,1196).
Meio: CTA do grupo (ONDE ACHAR? + print do grupo + pílulas). Fim: O MAIS COPIADO (Aventus + 3X + trio) → ponte QUAL DAS 3? (trio balançando) → CTA salva + segue.
Camadas: #nt z0 (notas) · #stage z1 · #leg top 1372 (caixa escura só na capa, grupo e do Aventus em diante; nomes em amarelo; linha nunca termina em conectivo).
Fluxo: roteiro.txt + roteiro_voz.txt → node tools/voz.js → aprovar voz → VEL=1.75 python3 moldes/narracao-tipos-petroleo/cortar_pausas_energia.py output/vN/
→ banco (BANCO= no gen.py: final/ frascos + notas/ recortes) → editar PARES/ORD/T(frase, depois) no gen.py
→ VEL=1.75 python3 moldes/narracao-notas-guia-petroleo/gen.py output/vN/ (gera index.html, audio_map_175.json, dados.json com os tempos)
→ plano.json (plano.js preparar → mostrar storyboard → aprovar) → node daphne.js output/vN/index.html DUR output/vN/audio_map_175.json --workers 2.
Contagem de palavras da voz tem que bater com roteiro.txt: juntar tokens (Láion+Rárt, cinco+quarenta) no _palavras.json.
Banco do v106: output/frascos-club-de-nuit/ (final/ 32 frascos, notas/ 33 recortes). Frascos Fragrantica perfume-thumbs/375x500.ID.2x.jpg;
quando o recorte morde/fura o vidro, usar o recorte transparente do modo escuro dark-375x500.ID.2x.webp (Goddess, Mr. Burberry).
Notas: fimgs.net/mdimg/sastojci/o.ID.jpg (1100 px). Laranja = alpha por saturação + tapar buracos; vetiver = alpha por brancura; incenso = fumaça creme com alpha da escuridão.

## Correções de 30/11 (refação pedida por ela)
- FRASCOS: banco em output/frascos-club-de-nuit/final2 (PASTA_FR no gen.py). Árabes: foto oficial (Shopify) ou Fragrantica 750x1000 → recortar-fundo-branco.swift → defringe 4 → alisar 2; tampa prateada/branca ou vidro claro → BiRefNet (tools/recorte.js) + limpar_alfa (maior peça + tapar buracos) + encolher 2 px. GRIFES = foto original em CARD BRANCO (cls 'fr card', border-radius 18), sem recorte.
- JOSÉ obrigatório antes de mostrar: node tools/jose.js --fundo 0F2E33 … + olhar folha, zooms e quadro 1080.
- RENDER: as ~345 notas com blur faziam o Chrome perder tiles (metade do vídeo saía sem frascos/legenda). Sprite fora da cena = display:none; notas em notas640/ (640 px). Sempre conferir quadros do MP4 final do começo ao fim (não só o snap).
