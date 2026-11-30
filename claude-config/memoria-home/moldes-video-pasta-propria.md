---
name: moldes-video-pasta-propria
description: "Osiany apaga pastas antigas de output por falta de espaço; moldes de vídeo ficam em squad-editor/moldes/, nunca só dentro de output/vN"
metadata:
  type: project
---

Em 16/11/2026 a Osiany apagou quase todas as pastas de `squads/@gabriel/squad-editor/output/` (v13 a v40, inclusive o molde AV2 do v38) porque o disco estava cheio (sobrou ~7 GB, 97% usado). O molde atual de vídeo de avatar foi refeito do zero e guardado em `squad-editor/moldes/av1-ranking-borrado/` (gen.py + template.html, ranking "afasta x atrai" com frascos borrados, avatar 430×560 + placar, fundo petróleo AV1, Montserrat + Gotham Black). Primeiro vídeo: `output/v42-afastam-x-atraem-avatar-av1/`.

**Why:** moldes guardados só dentro de output/vN somem quando ela libera espaço.

**How to apply:** todo molde novo ou melhorado vai pra `squad-editor/moldes/<nome>/` (arquivos pequenos: gen, template, helpers), separado dos vídeos. Antes de renderizar, conferir espaço livre (`df -h ~`); a renderização manda os quadros direto pro ffmpeg (não grava PNG em disco). Ver [[video-avatar-formato]].
