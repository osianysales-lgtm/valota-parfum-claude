---
name: molde-melhor-acessivel-original
description: "Molde de vídeo MELHOR · ACESSÍVEL · ORIGINAL (v48, 17/11/2026): narração petróleo, frascos 1 por vez com mãozinha apontando, sem legenda corrida"
metadata:
  type: project
---

Em 17/11/2026 a Osiany pediu um reels igual ao `Downloads/ClaudCode/original. acessivel/inspiracao.mp4` (cara no sofá mostrando trios original → acessível → melhor), mas só com narração e fundo petróleo. Ela pediu: mãozinha apontando, perfumes aparecendo um de cada vez, frascos grandes com recorte ótimo, "sem muita falação e legendas soltas", sem CTA no final (CTA só no meio, como o original), mesma ordem da copy dela.

Molde: `squad-editor/moldes/melhor-acessivel-original/` (gen.py + template.html + LEIA.md). 1º vídeo: `output/v48-melhor-acessivel-original-narracao-petroleo/`. A mãozinha é desenhada em creme/âmbar (não emoji), por causa de [[video-estilo-limpo-formal]].

**Why:** formato novo que ela quer repetir; molde fora do output porque ela apaga outputs ([[moldes-video-pasta-propria]]).

**How to apply:** frascos brancos (Supremacy, Italia) estragam no recorte por fundo branco: usar `recortar-objeto.swift`. Frasco preto apagado some no petróleo: brilho mínimo 0,66. Voz segue [[aprovar-voz-antes-do-video]] e [[voz-sempre-padrao]].

Entregue em 17/11/2026: `REELS VALOTA PARFUM MELHOR ACESSIVEL ORIGINAL 150.mp4` (32,6 s, só 1,5x — ela pediu "só na 1.50"). CTA do meio aprovado: "Se você gostou desse formato de vídeo, curte aqui e salva pra consultar depois. Vamos lá." Na tela só o ícone SALVAR tocado pela mãozinha (sem SEGUE). "Simbora"/"Simbórá" reprovados na voz → usar "Vamos lá".

Atualização em 29/11/2026: o v48 virou **vencedor**, com 425 curtidas e 156 envios (reel Df2GK4LGWSq), e já está em vencedores.md. Ela pediu a parte 2 com perfumes hypados, aceitando os que já falou, e pediu que nada contradiga os vídeos anteriores. O roteiro está em `copy-viral-perfumes/output/videos/2026-11-29-melhor-acessivel-original-2-hypados-SQUAD.md`. Os trios são Cedar Chic, MYSLF, Le Male Elixir e Althaïr, com o Liquid Brun por último. O output do v48 foi apagado, mas dá pra baixar o reel dela com o perfil logado: copiar o perfil do Playwright e abrir com o puppeteer, já que o baixar_instagram.js sem login não acha o vídeo.
- **v105 entregue em 29/11:** `output/v105-melhor-acessivel-original-hypados/REELS v105 MELHOR ACESSIVEL ORIGINAL HYPADOS 150.mp4` (28 s, −14 LUFS). Foi feito com a versão A do roteiro: mesma fala do v48, 107 palavras e os MESMOS índices de palavra, então o gen.py serve só trocando frascos e nomes.
- **Template corrigido:** a marca agora sai sempre numa linha só (nowrap). Quando passa de 16 letras, fica com espaçamento 2 px e fonte 20. Quebrava em "YVES SAINT LAURENT" e "JEAN PAUL GAULTIER" e desalinhava os nomes.
- **Banco de frascos:** `output/frascos-hypados/`, todos aprovados pela Lupa. A foto do Rayhaan Elixir tinha o reflexo branco do frasco na mesa: cortei a base.
