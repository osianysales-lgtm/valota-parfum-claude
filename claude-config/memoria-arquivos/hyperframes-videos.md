---
name: hyperframes-videos
description: HyperFrames (HeyGen, HTML→MP4) is installed; Osiany asked for SVG motion/animation videos with it. Project at squads/@gabriel/squad-editor/output/v5-top3-comedia (gen.js generates hf/)
metadata:
  type: project
---

On 2026-11-08 Osiany asked for a "leve, bem humorado" video with SVG motion and animations made in HyperFrames. The skills are installed globally in ~/.claude/skills (hyperframes, hyperframes-cli, hyperframes-registry, media-use) and the CLI is pinned to 0.9.25 inside the project.

**Reference project:** `squads/@gabriel/squad-editor/output/v5-top3-comedia/`
- `gen.js` reads `narracao_palavras.json` and writes `hf/index.html` plus `hf/compositions/*.html`, with one scene per perfume, legendas and SFX.
- `npx hyperframes check` passes with no errors.

**Pitfalls already solved:**
- A GSAP fromTo with `opacity:1` in its from-vars needs `immediateRender:false` and `opacity:1` in its to-vars too.
- The initial hide goes in a `gsap.set` before the timeline.
- Every SFX `<audio>` needs a `data-duration`.
- A silhouette style must go in the same `style` attribute as the image.

**Why:** she wants animated comedic edits, not only the PNG-notes style.

**How to apply:** for new motion videos, copy and adapt gen.js. The perfume bottles are still real cutout photos, per [[video-style-real-photos]]; SVG is only for props and icons. Voice and SFX rules: [[video-squad-voice-sfx]].

**Talking-head edits (her own recordings):** reference project `output/v6-vanilla-bidaya/` (2026-11-08). Pipeline: 1080p proxy → transcribe (efeito palavras.py) → `cortes.py` jump-cuts pauses + remaps word times → `gen.js` builds camera comp (punch-ins 1.0/1.22 alternating at cuts), overlay scenes in matheusueta style, captions, SFX → `hyperframes render -q delivery`. Small contact-sheet thumbnails can make labels look mirrored — compare a crop against the source before "fixing".

**Second video (08/11/2026):** `output/v6-fada-gold-plantao/`, the Fada Gold "Plantão policial" comedy for women (48.8s). It is 8 themed scenes, with notes shown as pinned polaroids instead of cutouts; for polaroids a square crop of a Commons photo is enough, no background removal needed. Its gen.js authors coordinates directly inside the 330–1360px band, with captions at 1400. She asked for content vertically centered after the first video.

**Third video (08/11/2026):** `output/v7-homens-perfume-ciencia/`, "Não é frescura, é ciência" (58.5s, script B2). It is mostly SVG characters and infographics (bar chart, podium, brain), with real bottles only on the final shelf. Lesson: give `.ttl` titles `white-space:nowrap` and keep each line to ~0.7·font-size per character within 1000px. Long titles wrapped and overlapped until that was fixed.

Since 09/11/2026: when reusing gen.js from v5/v6/v9, swap the hardcoded colors (#FFE600, #1A110C, gold #D49A4E glow, the v5 comedy palette INK/PINK/TEAL...) for the official Valota palette: Petróleo #0F2E33 bg, creme #F2E8D8 text, Amarelo Laudo #FFC93C emphasis, âmbar #D49A4E details. Comedy illustrations may keep their own colors, but the frames, text and cards follow [[valota-paleta-oficial]].

**v12-checkup-olfato (09/11/2026):** "Não é coleção, é check-up", 134 s, com o Sauvage e o Good Girl como atores fixos em todas as cenas. Os atores são containers `actor()` com adereços SVG presos dentro (capelo, faixa, óculos), que pulam junto. É o primeiro vídeo na paleta oficial: o `gen.js` dele é a base para as próximas comédias. Lições:
- O `check` falha sem `@font-face` para Anton, Figtree e Bodoni Moda. Copie `assets/fonts` do v9 e use `src:url("../assets/fonts/...")` dentro de `compositions/`.
- Nesta máquina, o `fetch` do Node 26 morre em silêncio depois de `r.json()`. Para downloads, use Python ou curl.
- O rodapé ganhou 3 SFX novos: fungada_cheirar, bip_monitor_cardiaco e alarme_despertador.
