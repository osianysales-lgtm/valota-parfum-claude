---
name: carrossel-bom-vs-surreal
description: "Carrossel \"Você usa o bom porque não conhece o surreal\" = gerar_surreal.py (21/11 e 03/12); como abrir post do Instagram quando o Playwright MCP está ocupado"
metadata:
  node_type: memory
  type: project
  originSessionId: 8703b15d-2bd1-4890-8a71-3915c4c50ba5
  modified: 2026-12-03T11:11:38.726Z
---

Molde dela "Você usa o bom porque não conhece o surreal" (1º post 21/11/2026, instagram.com/p/DgBezmSmVbL). Script `squads/@valotaparfum/carrossel-lista/gerar_surreal.py` + um `carrossel.json` por projeto (o JSON de 21/11 sumiu da pasta). Capa aceita 5 colunas via `"colunas"`; frasco por slide aceita `h` e `dx`.

Em 03/12/2026 ela pediu outro "igual o meu" (modelo e cor do 21/11), com conteúdo da @belivparfum Dfi1Z0UDRod: projeto `carrosseis/2026-12-03-bom-vs-surreal-2/` (5 pares, ordem embaralhada). Quando ela manda 2 links assim, o post DELA dá o visual e o da referência dá os perfumes.

**Why:** ela não lembrava que eu já tinha feito; o formato está performando.

**How to apply:** frasco largo à direita (≥370 px de largura) cobre o nome/marca da inspiração no meio: usar `"h": 520, "dx": 25`. Para ler post do Instagram quando o Playwright MCP diz "Browser is already in use", abrir com o puppeteer do squad-editor usando o perfil livre `~/Library/Caches/ms-playwright-mcp/mcp-chrome-01ba32b` (logado; não pega o perfil com SingletonLock). Frascos da referência saem bem com `recortar-objeto.swift` (os pequenos do meio: recortar a zona e ampliar 3x antes). Ver [[frasco-buscar-png-pronto]], [[jose-inspetor-frascos]], [[sauvage-edt]].
