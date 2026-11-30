---
name: edicao-notas-png-padrao
description: "Osiany's default video edit style (from @matheusueta references): PNG cut-out note images appear when each note is spoken, plus bottle PNGs, title cards, yellow emphasis text and SFX map. Notes are looked up on Fragrantica."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 337fb86f-056e-40ea-bcbe-76d58c883d96
  modified: 2026-11-08T01:19:41.148Z
---

All of Osiany's perfume videos follow the edit pattern described in `squads/@gabriel/squad-editor/docs/referencia_edicao_notas/PADRAO.md`. That file has the full specs and the reference frames are in the same folder.

The core of the pattern:
- When a note is SPOKEN, a realistic cut-out PNG of that note pops in at a top corner, on the side opposite the face. Notes mentioned in a row stack up.
- Other perfumes that get mentioned show up as floating bottle PNGs, upright.
- Title card: a white flash, then the perfume name huge in the bottle's color with the brand below in Figtree 600 creme #F2E8D8 (never thin, per [[valota-legibilidade-visual]]).
- Captions are 1–3 words, white, centered at chest height.
- Emphasis words are in yellow condensed caps: since 09/11/2026 use Amarelo Laudo #FFC93C, not #FFE600 (see [[valota-paleta-oficial]]).
- A soft music bed runs underneath. SFX: pop_leve when a note or bottle enters, whoosh plus shine on the title card, impact_grave on yellow words, spray_perfume on "vamos borrifar".

**Why:** on 2026-11-07 she sent 3 TikToks from @matheusueta (Majesty, X Treme Oud, 1 Million Black). She said "quero meus videos igual aos dele, os efeitos sonoros também" and "sempre seguir esse padrão que estou te treinando". They are a style reference only: never copy that creator's content or identity.

**How to apply:**
- When she names a perfume, get the note pyramid from fragrantica.com.br through the Playwright browser, because curl and WebFetch get a 403. Search with `/busca/?query=`, then read the h4 "NOTAS DE TOPO/CORAÇÃO/BASE" sections and the img alt attributes.
- Note PNGs are real photos from Google with the background removed, per [[perfume-images-from-google]] and [[video-style-real-photos]].
- The voice and SFX library follow [[video-squad-voice-sfx]].
- Animated effects can use [[efeito-skill-video-effects]].
- The SFX were inferred from audio level analysis (Claude can't listen), so adjust if she corrects them.
- FFmpeg is at node_modules/@ffmpeg-installer inside squad-editor. To download TikToks: `pip3 install --user yt-dlp`, then run it with `SSL_CERT_FILE` set to a PEM exported from the macOS keychain.
