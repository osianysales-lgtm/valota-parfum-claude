---
name: letras-zona-segura-reels
description: "Todo texto do vídeo dentro da zona segura do Reels (largura útil ~860 px, fora dos botões da direita e da base) e nada de letra pequena"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 05e40563-1f10-43b3-8434-0f81b03f7095
  modified: 2026-11-30T01:15:26.013Z
---

Em 29/11/2026 (v104), ela pediu pra "arrumar as letras". O motivo: quem assiste pode ter dificuldade de ler, e as bordas do celular comem um pouco das letras.

**Why:** os títulos usavam data-fit de 980 px e iam de ponta a ponta da tela. O "LEMBRA O" ficava em x 740–1030, embaixo dos botões do Instagram. Marcas e rótulos tinham entre 21 e 30 px, e a legenda ia até y 1608.

**How to apply:**
- Texto centralizado com no máximo 860 px de largura (data-fit 860).
- Abaixo de y 900, nada passa de x ≈ 930, porque ali ficam os botões de curtir e comentar.
- Topo: nada antes de y 200. Base: nada depois de y ≈ 1530; a legenda fica em top 1372, altura 150.
- Tamanho mínimo de letra: uns 30 px pra marca pequena e 34 px ou mais pra rótulos e pílulas.
- Frase longa quebra em 2 linhas, em vez de encolher.
- Revisar os quadros com as zonas pintadas de vermelho antes do render. O script fica no scratchpad da sessão, como zona.sh: drawbox no topo 0–200, na base 1540+ e na direita 930–1080 entre y 900 e 1540.
- Molde já corrigido: narracao-ranking-creme. Ver [[capa-legivel-no-feed]] e [[legenda-desde-o-inicio]].
