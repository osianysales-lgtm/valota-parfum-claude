---
name: molde-bom-vs-surreal
description: Molde de carrossel "Você usa o bom porque não conhece o surreal" (gerar_surreal.py, 21/11/2026), comparações bom × surreal com a inspiração no meio
metadata:
  type: project
---

Em 21/11/2026 a Osiany pediu um carrossel "bem parecido" com o da @belivparfum (instagram.com/p/DfPo_0hFMW_), que viralizou. Ela disse que "essas comparações estão dando muito bom". Pediu a paleta dela e os mesmos perfumes.

- Script: `squads/@valotaparfum/carrossel-lista/gerar_surreal.py`.
- Comando: `python3 gerar_surreal.py carrosseis/<nome>/carrossel.json [01,03]`.
- Formato 1080×1350. Gera também `01-feed34.png`, a prévia da grade.
- Estrutura:
  - Capa com 8 frascos: em cima os bons, embaixo os surreais.
  - 1 slide por comparação: bom à esquerda, inspiração pequena no meio (pílula INSPIRAÇÃO), surreal à direita.
  - Final "Gostou? Salva e *segue* a Valota Parfum." + cartão + botões. Ela pediu pra tirar o "a gente" (21/11).
- Visual: fundo bege, texto petróleo, cabeçalho com avatar e @, sem selo de verificado. O destaque com `*palavra*` vira caixa petróleo com letra amarela, porque âmbar sobre bege é proibido. Títulos em Gotham Black e o resto em Montserrat.
- Frascos: recortados do próprio post de referência com `recortar-objeto.swift` + `aparar-recorte.swift`. Ficaram nítidos no tamanho do slide.
- 1º projeto: `carrosseis/2026-11-21-bom-vs-surreal/` (Maktub La Vie×Vulcan Feu, CDN Precieux×Supremacy Collector's, Al Dana×Hawas Black, Attar Al Wesal Gold×Amazonica).

**Why:** o feed estava 75% escuro e o proxima-capa.py pedia um Light Bege. Esse formato de comparação está performando.
**How to apply:** pra nova versão, trocar só os frascos e os nomes no JSON. Ver [[valota-instagram-direcao-de-arte]] e [[arte-revisar-antes-de-entregar]].
