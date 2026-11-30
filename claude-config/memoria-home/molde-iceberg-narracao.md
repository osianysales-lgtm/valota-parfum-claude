---
name: molde-iceberg-narracao
description: "Molde ICEBERG petróleo (v98, 27/11/2026): iceberg em SVG, câmera desce 7 níveis, '?' no fundo até a revelação, volta do fundo pro topo; referência de 'parte 2' virou vídeo único resumido"
metadata:
  type: project
---

Em 27/11/2026 ela mandou o reel do iceberg da perfumaria (@albertokouty.perfumes Dfx8z-jjYLQ, só níveis 1–4 + "comenta se quer parte 2") e pediu "com minhas palavras, sem parte dois, um vídeo só, mais resumido". Saiu o v98, com 7 níveis em 58 s (fala de 55,6 s a 1,75x, 256 palavras). A versão A do squad ("termina dentro de uma baleia") foi escolhida, e ela aprovou a voz com "manda bala filho".

Molde: `squad-editor/moldes/narracao-iceberg-petroleo/` (gen.py, template.html, LEIA.md). Vídeo: `output/v98-iceberg-perfumaria/REELS v98 ICEBERG DA PERFUMARIA 175.mp4`.

**Why:** quando a referência promete "parte 2", ela prefere tudo num vídeo só e curto. ~250 palavras é o teto pra ~50–55 s a 1,75x; a 1ª rodada saiu com 330 palavras e foi enxugada.

**How to apply:**
- Reel do Instagram: `node squad-editor/tools/baixar_instagram.js <url> <saida.mp4>` (o yt-dlp falha por certificado).
- Fotos: no Commons, via API dentro do Chrome headless (funciona). O Bing headless em paralelo devolveu imagens erradas, então não confiar nele pra frasco.
- O daphne só renderiza com plano.json aprovado (tools/plano.js).
- Ver [[roteiro-sempre-com-squad]], [[aprovar-voz-antes-do-video]], [[voz-sempre-padrao]] e [[capa-legivel-no-feed]].
