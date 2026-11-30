---
name: molde-notas-guia-fundo
description: "v106 Guia Club de Nuit (30/11) — molde narracao-notas-guia-petroleo, fundo de fotos de notas voando; recortes dark-mode da Fragrantica"
metadata:
  node_type: memory
  type: project
  originSessionId: bf76caa0-2ca7-47ea-9919-8e419c79869f
  modified: 2026-11-30T14:55:36.359Z
---

v106 "Guia rápido da linha Club de Nuit" (30/11/2026) is the first use of molde `squad-editor/moldes/narracao-notas-guia-petroleo/` (gen.py + template.html + LEIA.md). The background of each pair is made of real note photos floating in 3 depths that explode outward when the scene changes.

**Why:** she said "todos os vídeos estão tão iguais que não dá vontade de ver todos, deixa atrativo" and asked for a background of notes. See [[videos-diferentes-entre-si]].

**How to apply:**
- Reuse this molde for any guide or list video with many pairs (Armaf × grife, árabe × grife).
- The bank is in `output/frascos-club-de-nuit/`: `final/` has 32 bottles and `notas/` has 33 note cutouts. Reuse it before scraping again.
- When the Vision cutout bites or holes the glass, use the Fragrantica dark-mode transparent bottle `dark-375x500.ID.2x.webp`. It worked for Goddess and Mr. Burberry.
- Fragrantica scraping works with puppeteer and headless Google Chrome. Note IDs come from `sastojci/t.ID.jpg` alt text; the full note image is `o.ID.jpg`.
- Related: [[carrossel-notas-guia]], [[recortes-lupa-revisao]].

**Carrossel (30/11/2026):** she asked for the same content as a carousel because "no TikTok o que mais vem bem é carrossel". It lives in `carrossel-lista/gerar_guia_linha.py` and is run with `python3 gerar_guia_linha.py carrosseis/2026-11-30-guia-linha-club-de-nuit/carrossel.json`.
- 17 slides at 1080×1350: one pair per slide, a NOTAS EM COMUM row, the Aventus slide with 3 versions, and a final slide with the group print and the profile card (no minis).
- The NOTAS EM COMUM row only lists notes that both perfumes have on Fragrantica. Five of the video's notes were wrong under that test (Sillage chá verde, Milestone limão, Oud pêssego/abacaxi, Untold baunilha), so they were swapped for shared notes or for FRUTADO.

**Fixes on 30/11 (redo):**
- Bottles now come from `final2`. Designer bottles are shown in white cards.
- Inactive note sprites are set to `display:none`. With them left visible, Chrome dropped tiles and the second half of the MP4 came out with no bottles and no caption.
- Always sample frames across the whole final MP4, not only the snap frames.
- See [[jose-verifica-todo-recorte]].
