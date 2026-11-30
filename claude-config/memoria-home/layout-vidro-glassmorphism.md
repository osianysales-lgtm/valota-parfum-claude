---
name: layout-vidro-glassmorphism
description: "Ela prefere painéis de VIDRO fosco (glassmorphism) aos cartões sólidos; o layout sólido do v107 foi chamado de amador"
metadata:
  type: feedback
---

Em 30/11/2026, no v107 (pergunta × resposta), ela viu o quadro de horas com colunas sólidas e cartelas petróleo chapadas e disse: "não gostei muito do layout… achei amador… coloca como se fosse um efeito glassial… ficou ruim e feio". A versão em vidro foi feita no molde `squad-editor/moldes/gravado-pergunta-resposta-quadro/`.

**Why:** cartão sólido sobre vídeo parece template barato. O vidro desfocado deixa o visual premium e integrado à cena.

**How to apply:**
- Em overlays sobre vídeo, preferir vidro: backdrop-filter blur ~26px + saturate, tom petróleo translúcido, borda clara de 1,5 px, brilho diagonal e sombra suave.
- O desfoque só existe se o quadro do vídeo estiver na página. Por isso o render.js compõe cada quadro no Chrome, em vez de usar a camada transparente.
- Manter a paleta: petróleo, bege, âmbar e amarelo. Texto branco/bege.
- Ver [[v107-fixacao-pergunta-resposta]] e [[video-estilo-limpo-formal]].
