---
name: efeito-skill-video-effects
description: Use the /efeito skill creatively on video edits; ranking effect only when the user explicitly asks for it
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1a8bc344-6348-4bfa-8fef-79259c982b00
  modified: 2026-11-08T00:53:34.011Z
---

The user wants the /efeito skill (installed 2026-11-07 at ~/.claude/skills/efeito, deps in ~/.efeito, uv in ~/.local/bin) used in future video edits. I may choose effects creatively on my own: widgets-flutuantes, órbita, mural-de-reels, checklist, interface-de-app, vox, or custom effects described in words.

**Exception:** the `ranking` (tier list) effect is used ONLY when the user specifically asks for it.

**Why:** The user said (2026-11-07) to keep these effects in memory for future edits, use my creativity with them, and that they will request ranking explicitly when they want it.

**How to apply:** On any video edit, consider adding one /efeito effect that fits the content (run `bash ~/.claude/skills/efeito/scripts/efeito setup` first if needed; add `~/.local/bin` to PATH). Never pick ranking unprompted. The skill expects a person on camera (face detection/cutout), so prefer effects that don't need the cutout when there's no person on screen. Combine with [[video-squad-voice-sfx]] and [[video-style-real-photos]].
