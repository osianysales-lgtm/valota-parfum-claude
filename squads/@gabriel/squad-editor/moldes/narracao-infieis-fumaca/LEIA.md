# Molde NARRAÇÃO "INFIÉIS" · FUMAÇA (1º uso: v110 "3 perfumes de infiéis 😈", 30/11/2026)
Cópia fiel de reel curto (~13 s): chamada fixa → inserção de "meme" (foto do flagra + tarja preta + IDENTIDADE PRESERVADA +
flashes de paparazzi + sirene âmbar/petróleo) → 1 frasco por fala → selo/coroa no último.
FUMAÇA = VÍDEO REAL (Mixkit, grátis, sem crédito): fotos paradas de fumaça foram REPROVADAS ("as fumaças estão ruins, deixa se mexendo").
 - fumaca/neblina.mp4 (Mixkit 1968, creme, fundo) · swirl_amb.mp4 (50951 girado 90° = sobe, 1,5x mais lento, âmbar, máscara radial atrás do frasco)
 - nuvem.mp4 (1966, nuvem grossa: sobe, engole a tela e revela o próximo frasco) · fio.mp4 (50956, fio na frente do frasco)
 - preparar com ffmpeg: gray + curves (esmaga o preto) + colorchannelmixer na cor; -g 1 (todo quadro chave) pro seek do daphne.
 - legenda ganha caixinha escura só quando a nuvem passa (senão some no branco).
Frascos: PNG dark-mode Fragrantica (dark-375x500.ID.2x.webp) + José.
Fluxo: voz.js → cortar_pausas_energia.py → VEL=1.75 python3 moldes/narracao-infieis-fumaca/gen.py output/vN/ (abre respiro GAP depois do meme)
→ daphne --quadros → plano.js preparar/aprovar → daphne com audio_map_175.json (bgm trap_luxo com ducking).
