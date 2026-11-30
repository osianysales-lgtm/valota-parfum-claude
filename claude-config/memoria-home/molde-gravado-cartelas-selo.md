---
name: molde-gravado-cartelas-selo
description: "Molde de vídeo GRAVADO por ela (clipes lattafaN) com cartelas petróleo clean, fotos das notas do Fragrantica e selo VALE O FRASCO quando ela diz \"vale a pena\" (v100, 28/11/2026)"
metadata:
  node_type: memory
  type: project
  originSessionId: 20f08d9f-dee6-40da-9efa-2e77ba221a99
  modified: 2026-11-28T17:24:56.377Z
---

Em 28/11/2026 ela pediu: pegar os vídeos "lattafa1..4" em Downloads, editar na ordem dos números, legendar, abrir o Fragrantica e pôr as notas como ela falou, e **quando ela fala que vale a pena, mostrar o selo VALE O FRASCO** ("o emblema que criamos"). No meio do trabalho ela acrescentou: "não quero um vídeo muito colorido, quero algo clean e bonito, sofisticado". Depois pediu **foto das notas** ("igual os outros vídeos"), mandando o print da pirâmide do Fragrantica.

Molde: `squad-editor/moldes/gravado-cartelas-selo/` (LEIA.md tem o fluxo). 1º vídeo: `output/v100-lattafa/v100 Lattafa Dynasty vale o frasco.mp4`.
- O selo do v22 tinha sido apagado. Refiz em SVG no overlay.html, seguindo o step-04 do brand-squad (amarelo #FFC93C, anéis petróleo noite, −8°, V Bodoni + Anton).
- As fotos das notas ficam dentro da cartela, em quadradinhos com o nome embaixo. São as do Fragrantica em alta: `fimgs.net/mdimg/sastojci/o.<ID>.jpg` (1300 px; o `t.` tem só 120 px). Não usei o print como fundo porque é branco e pequeno.
- Sem pip/PIL no Python: a camada é renderizada em HTML via puppeteer (render.js), com fundo transparente, e composta sobre a base.

Correções dela no v100, que geraram o v100b (`v100b Lattafa Dynasty vale o frasco.mp4`):
- **Selo VALE O FRASCO UMA VEZ SÓ**, no "vale" de "esse aqui vale o frasco", e fica ~7 s na tela. Nunca na capa nem em cada "vale a pena" (pedido 28/11: "deixa o vale o frasco só uma vez… quando eu falo que vale… e deixa por um tempo").
- **Legenda mais baixa:** top 1400 px (no peito). Em 1140 ficou "muito em cima do meu rosto".
- **Nome do perfume na capa discreto e sofisticado.** O Gotham Black grande ficou "muito grande". Agora é Montserrat 300 espaçada, com "vale o frasco?" em itálico fino, e todas as cartelas ficaram menores.
- **Cortar o fim de cada clipe assim que ela para de falar.** Depois ela estica o braço pra pausar a câmera, e isso aparece.
- **Notas no clipe em que ela lista as notas** (o "encaixa"), tirando das outras partes. Cada foto acende quando ela fala aquela nota.
- **Acelerar um pouco, sem mudar a voz:** 1.1x (setpts + atempo).
- **Ela autoriza cortar como espectador:** repetições (caixa, frasco, "especiado" dito duas vezes), gaguejos e "não consigo pensar em outro" repetindo o "não é dupe". Os momentos cheirando e borrifando nunca saem.
- **"Compartilhável" sem citar fonte.** Vira cartela "PERFUME SUPER / COMPARTILHÁVEL", **sem dizer que é opinião do Fragrantica**. Ela também quer isso na legenda do post (legenda-post.txt).

**Why:** ela quer as reviews gravadas com cara sofisticada, mostrando as notas reais e o selo como assinatura do veredito.
**How to apply:** em review gravada de perfume, partir desse molde (montar2.py + overlay.html + render.js). Antes de entregar, transcrever o áudio FINAL pra pegar palavra cortada nas emendas. Ver [[video-nao-cortar-cheirando-perfume]], [[video-sem-espelhar]], [[legenda-desde-o-inicio]] e [[video-estilo-limpo-formal]].
