---
name: carrossel-estranhos
description: "Molde ESTRANHOS de carrossel (ficha bege: frasco + barras de acordes da Fragrantica + fotos das notas), gerar_estranhos.py, 30/11/2026; ref @lafeeperfumes"
metadata:
  type: project
---

Em 30/11/2026 ela mandou o carrossel @lafeeperfumes DgBMxslli2s ("Perfumes estranhos com as notas mais inusitadas") e pediu "igual, com a minha identidade". Mantive os 7 perfumes da referência (Soft Lawn 2.0, Lucky Boy, Molotov Cocktail, Spinal Fluid, Fantomas, Élysée Liminaire, Anarchist A-).

- Script: `squads/@valotaparfum/carrossel-lista/gerar_estranhos.py` · `python3 gerar_estranhos.py carrosseis/<nome>/carrossel.json [01,03]`
- Projeto: `carrosseis/2026-11-30-perfumes-estranhos/` · copy em `copy-viral-perfumes/output/carrosseis/2026-11-30-perfumes-estranhos-carrossel.md`
- Visual: capa bege "PERFUMES" fino + "ESTRANHOS" Gotham amarelo em caixa petróleo, 5 bolas com as notas, 7 frascos. Ficha: nome Gotham + marca espaçada, frasco à esquerda, ACORDES PRINCIPAIS em barras (largura = força; acorde estranho `true` = caixa petróleo com letra amarela), fileira de até 6 fotos de nota, 1 frase. Final petróleo com cartão do perfil.
- Dados: Playwright na página da Fragrantica (barras = `div[style*=width]` com %, pirâmide = imgs `sastojci/t.<ID>` depois de cada h4). Frasco `fimgs.net/mdimg/perfume-thumbs/375x500.<ID>.2x.jpg`, nota `fimgs.net/mdimg/sastojci/o.<ID>.jpg`, ambos por curl.
- Recorte: recortar-objeto + recorte_fino.py (sem simetrico) + aparar: saíram limpos nos 7.
- Baixar carrossel do IG: puppeteer sem login pega o JSON; as imagens 512×640 estão em `scontent…_n.jpg` (descartar as `c216`).

**Why:** pedido "igual à referência" = mesmos perfumes e estrutura, com a paleta e as fontes dela.
**How to apply:** pra ficha de perfume com acordes/notas, usar esse molde. Ver [[carrossel-notas-guia]], [[capa-legivel-no-feed]] e [[recortes-lupa-revisao]].
