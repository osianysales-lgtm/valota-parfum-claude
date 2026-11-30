---
name: video-squad-voice-sfx
description: "Video squad (squads/@gabriel/squad-editor) must always narrate with Osiany's ElevenLabs cloned voice (v2, speed 0.95) and use SFX from biblioteca_audio/"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 39000be1-beb2-44d8-8613-e97d131d5512
  modified: 2026-11-08T03:40:44.292Z
---

Every narration made by the video squad uses Osiany's cloned ElevenLabs voice through `tools/voz.js`, and every motion video uses sound effects from `biblioteca_audio/efeitos/` (new effects come from `tools/sfx.js`).

**Rule (08/11/2026): the voice ID always comes from the root `.env`, variable `Elevenlabs_voz_id`.** Never hardcode a voice_id or pass `--voz`. `tools/elevenlabs.js` injects it into `config().voz.voice_id`, and the config voice_id is only a fallback. To change the voice, change the `.env`.

**Current voice (since 08/11/2026):** "Osiany Sales v2", voice_id LajrwgPkHCxzLCvnEwi7, speed **0.95** (she found the default too fast), similarity 0.92, style 0, stability 0.5. It was cloned from her 3-min iPhone Voice Memo (~/Downloads/audio1.mp4) with "remove background noise" on.

**Old voice:** "Osiany Sales" (GuuntRfY6J2EeSBkavod) — don't use it. It was cloned from a WhatsApp-compressed copy and she said it sounded muffled/metallic and not like her.

**Why:** On 07/11/2026 Osiany asked for her own voice plus an SFX library. On 08/11 she rejected the first voice (muffled, not her) and asked for it slower.

**How to apply:**
- Don't ask whether there is a narration, and don't use generic TTS voices. The config lives in `config/elevenlabs.json`.
- The API key lacks `voices_write`, so she creates new voice clones herself in the ElevenLabs UI. Give her an MP3 under ~10 MB; a 17 MB WAV was rejected.
- Her recordings have a constant background-noise floor (~−38 dB). Suggest a quiet room for future clones.
- If the narration changes, remap the scene times word by word from the old to the new narration.

Related: [[check-expxagents-memory-first]], [[video-style-real-photos]]

**Update 08/11/2026:** for the comedy Top 3 video she asked for "aceleração 1.3x na voz". Generate at the config speed (0.95), then speed up with ffmpeg `atempo=1.3` (the ElevenLabs speed parameter tops out at 1.2), and divide the word timestamps by 1.3. Use this when she asks for faster narration. The comedy SFX kit (buzzer, ding, grilos, badum_tss, boing, disco_arranhado, caixa_registradora, plim, passo_squish) and `trilhas/trilha_comedia_leve.mp3` (ElevenLabs Music) now live in biblioteca_audio.
