---
name: carrossel-notas-frutas-parte2
description: "Molde NOTAS · FRUTA INTEIRA (01/12/2026): gerar_notas_frutas.py, foto real da fruta em tela cheia + frascos soltos com etiqueta; 2ª versão da ref DgS2ZL0I78W com 30 árabes NOVOS (sem repetir os 30 de 28/11)"
metadata:
  node_type: memory
  type: project
  originSessionId: 26edf964-8dc3-4f0b-9c95-dd87a4a0131a
  modified: 2026-12-01T20:25:04.646Z
---

Em 01/12/2026 ela mandou de novo a ref @aromaderespeito DgS2ZL0I78W. O pedido: "eu fiz uma outra vez, pega os perfumes que tem no outro e substitui… deixa assim, bem amostra as notas e frutas". Ou seja: as mesmas 5 notas, os perfumes TODOS trocados, e a fruta aparecendo bem, como na referência.

- **Onde está AGORA (01/12, depois que ela apagou a ClaudCode):** `~/Documents/Valota Parfum - Carrosseis/`. Lá ficam o `gerar_notas_frutas.py` (independente, usa a pasta `recursos/` com fontes, avatar e feed-atual, e o ffmpeg de `~/.local/bin`) e o projeto `2026-12-01-notas-perfumes-arabes-2/`, com carrossel.json, ids.txt e fundos/CREDITOS.txt.
- Uso: `cd ~/Documents/Valota\ Parfum\ -\ Carrosseis && python3 gerar_notas_frutas.py 2026-12-01-notas-perfumes-arabes-2/carrossel.json [01,04]`.
- **O antigo (28/11):** voltou do backup git com `git checkout HEAD -- <pasta>`. A lista dos 30 perfumes já usados está no ids.txt dele.
- **Visual:**
  - Foto real (Commons) em tela cheia, viva, sem véu.
  - Título da nota em Gotham no meio.
  - 3 frascos em cima e 3 embaixo, soltos sobre a foto, com etiqueta de vidro escuro (nome + marca âmbar).
  - Capa com 5 faixas verticais (uma foto por nota) + 1 frasco por faixa.
  - Final petróleo com o cartão do perfil.
- **Cartões de vidro grandes atrás dos frascos foram descartados:** escondiam a fruta.
- **Fotos finais (versão "faça outro e melhor"):**
  - Bergamota: `Bergamot.jpg`, frutas verdes no pé.
  - Cítrico: `Citrus slices-1002778.jpeg`, fatias, CC0.
  - Frutado: ARS tropical.
  - Maçã: `Granny Smith Apples 002.jpg`, SEM etiqueta. A Granny Smith 2017 A tinha adesivos de mercado.
  - Aquático: coral El Nido.
- Feed-atual: pular os posts FIXADOS (ícone de alfinete). Usar os 3 primeiros não fixados.
- **Frutado com foto de maracujá aberto foi REPROVADO** ("maracujá feio do cão"). Trocado por "ARS tropical fruit no labels.jpg" (Commons, domínio público): manga cortada, goiaba, mamão, abacaxi e laranja, num fundo escuro com flores. Para nota frutada, usar mix tropical colorido e apetitoso, nunca fruta só de miolo/sementes.

**Why:** ela quer a fruta e a nota visíveis, como na referência. Repetir perfume de post anterior não serve.

**How to apply:**
- Antes de repetir um tema, achar a versão anterior (memória + backup git) e listar os perfumes para não repetir.
- Fotos do Commons:
  - A API dá 429 se forem muitos pedidos seguidos. Usar `Special:FilePath/<arquivo>?width=N` com `sleep 2`.
  - Conferir se aparece etiqueta de preço de mercado (o limão tinha "$1.49 per lb") e reenquadrar com `zoom`/`pos`.
- Raspar a Fragrantica com puppeteer usando a flag anti-automação foi BLOQUEADO pelo classificador. Usar WebSearch com `allowed_domains: ["fragrantica.com"]`, que traz o ID e a pirâmide.
- A folha do jose.js sai numa tira ilegível com 30 frascos. Montar a própria folha 6×5 (sharp) e os zooms 2× do slide.

Ver [[carrossel-notas-guia]], [[jose-verifica-todo-recorte]], [[legenda-curta-sem-frasco-menor]].
