---
name: carrossel-laudo
description: Molde LAUDO de carrossel (exame olfativo moderno, pouco texto, gerar_laudo.py, 27/11/2026); ela pediu "diferente dos outros, moderno e sem muito textão"
metadata:
  type: project
---

Em 27/11/2026 a Osiany achou o carrossel tweet "O laudo saiu: você é viciado em perfume" com texto demais. Ela pediu algo "com a nossa paleta, mas um pouco diferente dos outros, moderno e sem muito textão". Daí saiu o molde LAUDO.

- Script: `squads/@valotaparfum/carrossel-lista/gerar_laudo.py`.
- Comando: `python3 gerar_laudo.py carrosseis/<nome>/carrossel.json`.
- Saída: 1080×1350 + `01-feed34.png`.
- **JSON:**
  - `capa`: tag, grande, fino, carimbo, apoio;
  - `sintomas`: título, apoio, `n` (de 1 a 5 barras) e nível;
  - `final`: rot, título, apoio, com cartão do perfil + `carrossel-tweet/feed-atual`, sem seguidores.
  - `*palavra*` = destaque.
- **Visual:** barra de laudo no topo ("VALOTA PARFUM · EXAME OLFATIVO · 01/07"), número gigante vazado e medidor de GRAVIDADE com 5 barras. Os slides alternam petróleo (âmbar) e bege (destaque em caixa petróleo com letra amarela).
- **Texto:** no máximo 1 frase grande (até ~6 palavras) + 1 linha curta por slide.

**Why:** ela quer variar o formato e ter menos texto. O tweet ficou com cara de "textão".
**How to apply:** em tema de identificação, comédia ou lista de "sintomas", "níveis" ou "sinais", usar esse molde. Também vale como referência quando ela pedir "moderno e sem textão". Ver [[valota-carrossel-tweet]] e [[capa-legivel-no-feed]].
