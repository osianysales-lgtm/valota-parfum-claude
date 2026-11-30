---
name: jose-verifica-todo-recorte
description: "OBRIGATÓRIO — todo frasco recortado (vídeo, carrossel, capa, storyboard) passa pelo José (tools/jose.js + olhar folha e zooms) ANTES de mostrar qualquer coisa pra ela"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bf76caa0-2ca7-47ea-9919-8e419c79869f
  modified: 2026-11-30T17:40:03.290Z
---

Before showing her ANY piece with cut-out bottles (video, carousel, cover, storyboard, preview), run José and approve every bottle one by one. This includes storyboards shown for plan approval, not just the final render.

- **Tool:** `cd squads/@gabriel/squad-editor && node tools/jose.js --fundo <cor> --out <pasta> frascos...`
- **Look, don't trust the report:** open `jose-folha.png` and every `jose-zoom-*.png`, then check the rendered frame or slide at 1080 px. Problems to look for: halo, jagged edges, bites, leftover plates or shelves under the cap, glass base cut straight, low resolution, wrong bottle.
- **Bottles (all, Arab and designer):** ready transparent PNG (see update below); a white card only as a last resort.
- **Message to her:** add one line saying "o José conferiu os frascos".
- **Agent:** `ClaudCode/.claude/agents/jose.md`.

**Why:** cutout scoldings on 18/11, 19/11, 23/11 and 24/11. On 30/11 (v106 video + Club de Nuit carousel) she said "os recortes ficou igual a sua cara, horrível, cadê o José… você é burro? em vez de memorizar isso e fazer direito, toda vez preciso brigar". The José rule lived only in `claude-config/memoria` and never reached this index, so it was skipped. She refuses to be the one who finds defects.

**How to apply:** treat this as a hard gate, like plano.js before rendering. No José means nothing gets sent. See [[recortes-lupa-revisao]], [[arte-revisar-antes-de-entregar]], [[molde-notas-guia-fundo]].

**Update 30/11, later:**
- My own cutouts kept getting rejected for "linhas brancas" (white lines). She said: "pesquisa imagens png dos perfumes… já que você é burro e não consegue recortar".
- **New rule:** don't cut out bottles myself. Use READY PNGs first: the Fragrantica dark-mode transparent images, fetched with `curl -A "Mozilla/5.0" https://fimgs.net/mdimg/perfume-thumbs/dark-375x500.<ID>.2x.webp`. They come at 750×1000 and are already clean on a dark background.
- **Measure the white edge before showing:** `node squads/@gabriel/squad-editor/tools/borda_branca.js *.png`. It reports the % of light, colorless pixels in the 2 px edge ring. The rejected cutouts scored 20–84%; ready PNGs score 0–6%.
- **Known issues with the Fragrantica images:**
  - Some colors are off. The Milestone came out pink when the real bottle is gold, so I used the official Armaf photo instead. Always compare the color with the real product.
  - Clear glass can come through see-through. On Club de Nuit Woman this showed as a smear on the dark background. Fill it with the white-background photo, aligned by best-fit scale.
