---
name: video-narracao-fotos-reais
description: "Todo vídeo de narração da Valota Parfum leva 1–2 fotos reais em card inclinado (padrão v37), sem virar vídeo todo em fotos"
metadata:
  type: feedback
---

Em todo vídeo de narração, misturar 1 ou 2 fotos reais de cena (pessoas, momento da fala) num card inclinado, por cima do motion limpo (frasco, nome, notas, legenda), como no v37 "Seu nariz mente" (brinde de vinho e montanha). Não fazer o vídeo inteiro em fotos: isso foi reprovado no v35 por ter "cara de comercial".

**Why:** em 16/11/2026 entreguei o v45 só com motion e ela cobrou: "lembra o que a gente falou esses dias? colocar algumas fotos reais, usa isso também, você fez isso no vídeo seu nariz mente quando vê o frasco".

**How to apply:** escolher as falas mais visuais ou engraçadas (no v45: "acordou arrumado" e "roubar seu moletom") e buscar no banco grátis com `media-use resolve`. Antes, rodar `--candidates` e usar só foto com 1000 px ou mais. O molde `squad-editor/moldes/narracao-limpo-creme/` já tem `FOTOS` no gen.py. Ver [[video-estilo-limpo-formal]] e [[moldes-video-pasta-propria]].

Atualização em 16/11/2026 (v47, 5 tipos): em vídeo de "tipos" ou lista, ela quer uma foto real em MINIATURA lá em cima em CADA item, intercalada com desenho ("não só desenho, não só palavras… a última vez deu bom no meu Instagram"). Também pediu o fundo petróleo como cor principal e duas velocidades pra comparar (1,75x e uma mais lenta, 1,65x). Molde: `squad-editor/moldes/narracao-tipos-petroleo/`.
