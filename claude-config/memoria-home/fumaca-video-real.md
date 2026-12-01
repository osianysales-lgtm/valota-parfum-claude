---
name: fumaca-video-real
description: Fumaça/névoa no vídeo = vídeo real de fumaça (Mixkit grátis) tingido na paleta; fotos paradas arrastadas foram reprovadas. Molde narracao-infieis-fumaca (v110)
metadata:
  node_type: memory
  type: feedback
  originSessionId: cc599f6f-c74a-4bcc-8b66-146a5e8e7e26
  modified: 2026-11-30T20:55:27.125Z
---

Em 30/11/2026, no v110 ("3 perfumes de infiéis 😈"), fiz a fumaça com fotos do Commons arrastadas e giradas. Ela reprovou: "as fumaças estão ruins melhore e deixa elas se mexendo, faz algo legal e diferente". Com vídeos de fumaça de verdade, ela aprovou com "manda bala".

**Why:** foto parada se arrastando não parece fumaça. Fumaça de verdade enrola e muda de forma.

**How to apply:**
- Efeito natural (fumaça, névoa, água, fogo) vem de vídeo real. O Mixkit funciona por curl: a listagem fica em `mixkit.co/free-stock-video/<tema>/` e o vídeo em `assets.mixkit.co/videos/<id>/<id>-1080.mp4`.
- A busca de vídeo do HeyGen e a geração por IA não funcionam no plano grátis dela.
- Tratar com ffmpeg: gray + curves + colorchannelmixer na cor da paleta, `-g 1`, e colocar como `<video>` com mix-blend screen.
- O efeito "diferente" que agradou: uma nuvem grossa sobe, engole a tela e revela o próximo frasco.
- Ver o molde `squad-editor/moldes/narracao-infieis-fumaca/` (LEIA.md), [[videos-diferentes-entre-si]] e [[referencia-igual-traducao-fiel]].
- Quando ela pedir pra trocar um meme da referência, usar foto + tarja preta + "IDENTIDADE PRESERVADA" + flashes de paparazzi. Nunca usar a pessoa real do meme.
