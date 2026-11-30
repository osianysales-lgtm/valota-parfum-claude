---
name: carrossel-notas-guia
description: "Molde NOTAS de carrossel (guia de notas olfativas: foto real da nota + 6 frascos reais com nome), gerar_notas.py, 28/11/2026; versão \"profissional\" do post @aromaderespeito"
metadata:
  node_type: memory
  type: project
  originSessionId: 073b5107-ba27-4053-92f8-86bb24e2c0f9
  modified: 2026-11-28T21:48:26.109Z
---

Em 28/11/2026 a Osiany mandou o carrossel da @aromaderespeito (DgS2ZL0I78W): 5 notas (Bergamota, Cítrico, Frutado, Maçã, Aquático) com 12 frascos de IA, rótulos deformados e sem nome. Ela pediu "os mesmos perfumes, só que melhor, mais profissional e elegante". Daí saiu o molde NOTAS.

- Script: `squads/@valotaparfum/carrossel-lista/gerar_notas.py`.
- Comando: `python3 gerar_notas.py carrosseis/<nome>/carrossel.json [02,05]`.
- Visual: capa bege ("ESCOLHA SEU ÁRABE / PELA / NOTA" com NOTA em caixa petróleo e letra amarela, 5 círculos com fotos das notas e uma fileira de frascos). Cada nota tem foto real no topo, selo petróleo com "NOTA 0N" e o nome, 1 linha de descrição e uma grade 3×2 de frascos com nome e marca. O final é petróleo, com o cartão do perfil.
- 1º projeto: `carrosseis/2026-11-28-notas-perfumes-arabes/`. Os IDs da Fragrantica estão em `ids.txt`.
- Escolhi 6 frascos por nota (dos 12 da referência), sem repetir perfume entre as notas.

**Why:** 12 frascos sem nome viram uma montagem ilegível. Com 6 frascos reais e o nome escrito, o post fica salvável e elegante.

**How to apply:**
- **Frascos:** buscar com WebSearch usando `allowed_domains: ["fragrantica.com"]`, que devolve a URL com o ID. A busca sem filtro não traz a Fragrantica, e o curl na busca da Fragrantica é bloqueado pelo classificador.
- **Recorte:** usar o recortar-fundo-branco. Ele vaza estampa e rótulo de vidro: foi o que aconteceu com o Odyssey Bahamas (capa colorida) e com o Aether (rótulo). Nesses casos, refazer com recortar-por-borda. Conferir cada slide em tamanho real.
- **Fotos das notas:** usar o Commons (créditos em `fundos/CREDITOS.txt`). Natureza-morta em fundo preto (limão, maçã) é o que fica mais elegante.
- **Círculo da capa:** `zoom_bola`/`pos_bola` no JSON, pra tirar pessoa ou objeto do enquadramento.
- `feed-atual/` foi atualizado em 28/11, e os antigos estão em `antigos-2026-11-27/`.

Ver [[carrossel-noir-foto-de-nota]], [[molde-fala-que-e]] e [[capa-legivel-no-feed]].

Ajuste em 28/11/2026: ela achou a 1ª versão "muito básica" e pediu "mais fotos das coisas, mais vivo... até na parte do fundo, mas mesclado".
- Agora cada nota tem 2 fotos. Uma foto viva no topo, com saturação maior, que se dissolve com máscara. A outra é uma foto de textura (fruta amontoada, água) que cobre o resto do slide sob um véu bege de 74–78%.
- A capa tem a banca de frutas ao fundo, com véu de 86–90%.
- No JSON: `fundo`, `pos_fundo`, `zoom_fundo`, e `zoom` na foto do topo.
- Pra esse molde, prefira foto de monte de frutas cheia de cor (como a referência) a uma fruta sozinha.
- Versão com fundo mesclado APROVADA por ela em 28/11/2026 ("boa, agora sim"): é o padrão do molde.
