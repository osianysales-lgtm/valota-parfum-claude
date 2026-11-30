---
name: carrossel-noir-foto-de-nota
description: "Molde NOIR de carrossel (foto da nota no fundo + frasco + caixa NOTAS) criado em 16/11/2026 no carrossel Batman; onde fica, como gerar e de onde vêm as fotos"
metadata:
  node_type: memory
  type: project
  originSessionId: 6a9bc7b2-ad54-4f32-970c-64640e829ea9
  modified: 2026-11-16T19:00:41.227Z
---

Em 16/11/2026 criei o molde **NOIR** para o carrossel "Perfumes árabes que o Batman usaria". A Osiany pediu a versão árabe de um post de referência (@luisjordao).
- Gerador: `squads/@valotaparfum/carrossel-lista/gerar_noir.py`.
- Comando: `python3 gerar_noir.py carrosseis/<nome>/carrossel.json [01,03]`. O 2º argumento opcional refaz só os slides listados.
- Estrutura: capa com foto inteira, slides de perfume e final com o CTA do grupo.
- Slide de perfume: foto da nota principal no fundo, escurecida em petróleo; papel/momento numa pílula âmbar; marca em Montserrat espaçada; nome em Gotham Black; frasco à esquerda; caixa NOTAS (topo, coração, base + LEMBRA, ou um "extra"); frase de sensação embaixo. O selo "NA FOTO · nota" foi **retirado a pedido dela** (16/11); agora só aparece com `"mostrar_na_foto": true`, e o padrão é não mostrar.
- Ajustes por slide no JSON: `zoom`, `pos`, `brilho` e `sat` (fundo), `altura` (frasco), `tam_nome`.
- Na capa: `zoom` e `pos` da foto, `tam1` e `tam2` do texto.

A copy fica em `copy-viral-perfumes/output/carrosseis/2026-11-16-perfumes-arabes-que-o-batman-usaria-carrossel.md`, com 3 legendas e o QA do Otto.

**Why:** ela pediu o visual da referência (foto com a nota de cada perfume) "sem perder minha identidade visual", com no mínimo 8 perfumes. Na capa, ela pediu o **Batman mais em cima e em evidência, a foto ampliada e o texto um pouco maior**. A versão aceita usa zoom 130%, pos "60% 62%", tam1 58 e tam2 106, com "BATMAN USARIA" numa linha só.

**How to apply:**
- **Capa com personagem ou pessoa:** o sujeito precisa aparecer grande e acima do texto. O degradê escuro só pode cobrir o terço de baixo.
- **Fotos de nota:** o Unsplash é bloqueado (a busca automática foi negada). A fonte é o Wikimedia Commons, buscando com `incategory:Quality_images`. Descartar foto com fundo branco, que estraga o clima escuro. A API dá limite de taxa, então esperar uns segundos entre as buscas. Os créditos ficam em `fundos/CREDITOS.txt`.
- **Python:** o Python do Mac não tem certificado SSL, então fazer o download com curl.
- Ver também [[valota-carrossel-tweet]], [[video-estilo-limpo-formal]] e [[nome-valota-parfum]].
