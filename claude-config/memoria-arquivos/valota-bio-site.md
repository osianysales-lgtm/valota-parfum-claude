---
name: valota-bio-site
description: "Valota Parfum link-in-bio affiliate site lives in site-valota/, deployed on Vercel at valotaparfum.vercel.app"
metadata:
  node_type: memory
  type: project
  originSessionId: 6ae5df55-9882-4cb7-835c-3b00756c9fbc
  modified: 2026-11-08T00:14:51.167Z
---

Link-in-bio affiliate perfume site for Osiany, built 2026-11-07 in `site-valota/` (static: index.html + produtos.js + img/). Products and affiliate links are edited only in `produtos.js`.

Live at https://valotaparfum.vercel.app (Vercel project "valotaparfum", account osiany; CLI already logged in on this Mac). Redeploy: `cd site-valota && npx -y vercel@latest deploy --prod --yes --name valotaparfum`.

**Why:** Osiany wants Claude to publish for them without doing anything themselves.
**How to apply:** After edits, redeploy with the command above and check the URL returns 200. As of launch, affiliate URLs were still "#" placeholders — ask for real links. Images: see [[perfume-images-from-google]].
