---
name: perfume-images-from-google
description: "When perfume product images are needed, fetch real photos via Google Images or an MCP (e.g. Playwright browser) instead of drawing placeholders"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6ae5df55-9882-4cb7-835c-3b00756c9fbc
  modified: 2026-11-08T00:00:33.604Z
---

Whenever a perfume image is needed (site, posts, videos), get a real product photo from Google Images or by using an available MCP (e.g. Playwright browser) — don't settle for drawn/SVG placeholder bottles.

**Why:** Osiany set this as a standing rule on 2026-11-07 after the bio-link site ([[valota-bio-site]]) shipped with drawn SVG bottles.
**How to apply:** Search "<marca> <nome> perfume" on Google Images, prefer clean product shots (transparent/plain background), save into the project (e.g. site-valota/img/) and reference the local file. If the Playwright browser is busy/unavailable, try another browser MCP or fetch the image URL directly.

**Atalho que funcionou (09/11/2026, v12):** quando o Playwright está ocupado, use a API VTEX da Época Cosméticos: `curl --compressed "https://www.epocacosmeticos.com.br/api/catalog_system/pub/products/search?ft=<nome>"` → `items[0].images[].imageUrl`. Para 1200 px, troque `/ids/<id>/` por `/ids/<id>-1200-1200/`. As fotos vêm frontais e em fundo branco, e recortam limpo. Sem `--compressed` a resposta vem binária. Bing e DuckDuckGo via curl não funcionaram. Para notas, o Wikimedia Commons serve (API generator=search com licença em extmetadata). As URLs vêm com `?utm_...` no fim, e buscas em paralelo dão rate limit.
