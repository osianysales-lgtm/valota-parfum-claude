---
name: video-style-real-photos
description: "Osiany wants perfume videos made from REAL product photos (background removed), not cartoon/drawn bottles"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 39000be1-beb2-44d8-8613-e97d131d5512
  modified: 2026-11-08T00:54:35.664Z
---

Perfume videos must use real photos of the bottles with the background removed (`tools/recorte.js`), animated as "characters" in the 3D stage (`animacoes/modelos/fotos3d.html`). Do not use drawn or cartoon bottles with faces.

**Why:** on 07/11/2026 she stopped the render of the cartoon version (`frascos3d.html`) and said: "não quero que seja o perfume em desenho, quero que seja foto". Her style references were AI-generated talking-bottle videos from another profile (@olfactbr), which are inspiration only and must not be copied.

**Bottles must always be UPRIGHT (standing).** Never use a photo of a perfume lying down/on its side. On 2026-11-07 she complained that a Sauvage photo was lying down. Before using any photo, check it visually and discard non-upright shots, and don't rotate a bottle to horizontal in animations either.

**How to apply:** look for photos with a CC license that allows editing (BY or BY-SA; avoid ND, and flag NC for monetized posts), or ask her to send her own photos. Credit the authors in `fotos/CREDITOS.md`. Copy comes from the content-creator agent, and she asked for a copy agent to write the scripts. Dialogue: characters use extra ElevenLabs voices and Osiany is the narrator or judge with her own voice. Related: [[video-squad-voice-sfx]]

**Update 08/11/2026:**
- Opening: she disliked the animated "bottle coming out of the box" ("ficou péssimo"). Use **only the bottle**: it emerges from the dark as the light comes on.
- Cutouts: she disliked a 3/4-view cutout where the clear side glass came out wrong. Prefer the **official frontal product shot** (medias.rabanne.com `/cdn-cgi/image/width=.../` URLs; retailer images with the same media ID lead there). Zoom into every cutout before using it.
- White box on white background: the BiRefNet model fails.
- Foliage photos (e.g. patchouli): they don't cut out, so use a rounded card.

**Update 08/11/2026 (Top 5 árabes):** she asked for perfume images "não cropadas e sim recortadas", meaning the whole bottle with the background removed and never a framing crop that cuts the bottle. Official frontal shots from the brands' Shopify stores (`/products/<handle>.json`) recut cleanly with BiRefNet.
