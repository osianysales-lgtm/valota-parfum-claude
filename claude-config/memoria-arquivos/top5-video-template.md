---
name: top5-video-template
description: Osiany approved the Top 5 ranking video structure (08/11/2026); always reuse the template at squad-editor/animacoes/modelos/top5_ranking for any Top 5 or ranking video
metadata:
  type: project
---

On 08/11/2026 Osiany approved the "Top 5 árabes que rendem elogio" video ("a estrutura está ótima, e a apresentação também"). She asked to save it as the template for every Top 5 video.

- Template: `squads/@gabriel/squad-editor/animacoes/modelos/top5_ranking/`. Its LEIA.md has the structure and the steps to adapt `cena.html`.
- Reference video: `squads/@gabriel/squad-editor/output/v4-top5arabes/REELS VALOTA TOP 5 ARABES EDITADO.mp4`.
- Structure:
  1. The 5 bottles enter in a numbered line.
  2. The #1 appears as a silhouette with a "?".
  3. Criterion.
  4. Items 5→3, each one: whip-pan → giant yellow (#FFC93C) number → flash + name card → "lembra o ORIGINAL" → note PNGs → occasion emphasis.
  5. Dark "TOP 2" hook.
  6. Item 2.
  7. #1 silhouette + riser.
  8. Flash reveal of #1.
  9. CTA pill over the line of 5.
  10. Signature.
- She asked for the video to be sped up 1.3x. It was rendered at 1x, then sped up with setpts + atempo.

**Why:** she explicitly asked to keep this as the standard for Top 5 videos.

**How to apply:**
- For any Top 5 or ranking video, copy the template folder into `output/vN/` and swap only the data (bottles, notes, texts, times).
- Keep the structure.
- Fetch NEW note images for pineapple and vanilla, never the old v3 PNGs. See [[video-note-images-feedback]].

Related: [[video-style-real-photos]], [[edicao-notas-png-padrao]], [[video-squad-voice-sfx]], [[copy-viral-squad]]
