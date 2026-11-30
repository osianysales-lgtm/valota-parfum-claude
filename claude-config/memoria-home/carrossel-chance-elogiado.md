---
name: carrossel-chance-elogiado
description: "Molde \"N% de chance de ser elogiado\" (personagem + frascos soltos em volta), gerar_chance.py, criado 16/11/2026 no carrossel do Harvey Specter; como achar fotos/frascos sem o Playwright"
metadata:
  node_type: memory
  type: project
  originSessionId: b3089c12-c701-4d2d-a5e5-128bc097602f
  modified: 2026-11-16T22:25:45.263Z
---

Em 16/11/2026 a Osiany pediu um carrossel igual ao da @ingridrezende_ (Harvey Specter + frascos, 1% → 25% → 50% → 75% → 100%), **com fotos do Harvey diferentes das da referência** e **na paleta dela, sem nada muito colorido, legível**.

- Molde: `squads/@valotaparfum/carrossel-lista/gerar_chance.py`.
- Comando: `python3 gerar_chance.py carrosseis/<nome>/carrossel.json [01,03]`.
- Por slide, no JSON (v3): `pct`, `sub`, `foto` (fundo), `pos`, `brilho`, `pessoa` (PNG recortado), `p_alt`/`p_x`/`p_y`, `frascos`, `h`, `ang`, `cx`/`cy`/`rx`/`ry` e `y_meio`. O último slide é a chave `cta`, que tem prioridade sobre `final` (o CTA do grupo do NOIR):
  - Texto aprovado (16/11): "SALVA PRA NÃO ESQUECER" + "e segue a @valotaparfum pra mais dicas e achados de perfumaria".
  - Embaixo vai o cartão do Instagram (foto de perfil com anel âmbar, valotaparfum / Valota Parfum, botão Seguir e as 3 últimas publicações), **sem número de seguidores**.
  - Campos: `avatar`, `feed` [3 prints], `foto` (fundo).
- **Visual v2 (aprovado no 2º pedido, 16/11):**
  - Personagem RECORTADO (recortar-pessoa.swift), nítido, no centro.
  - Cena de fundo desfocada e escurecida em petróleo.
  - Frascos EM VOLTA dele, num arco de elipse (`frascos` em ordem: esquerda-baixo → topo → direita-baixo), cada um com luz creme/âmbar por trás.
  - **Texto NO MEIO do slide** (`y_meio` 720), pra ser lido na grade do perfil. Ela pediu (16/11): "literalmente no meio... bem legível... um contorno".
  - % grande em Gotham Black âmbar + "de chance de / ser elogiado" em Montserrat 900 creme, ambos com CONTORNO petróleo grosso (text-stroke + paint-order). Subtítulo numa pílula âmbar.
  - Frascos nas duas laterais do personagem (lista: esquerda de cima pra baixo, depois direita; se for ímpar, o último vai embaixo no centro). O rosto fica livre em cima.
  - Foto de personagem com a cabeça cortada no quadro original não serve (fica uma linha reta no cabelo).
- **Ela pediu:**
  - Frascos bem em volta do personagem, claros e realçados ("estavam apagados").
  - Recorte limpo: conferir cada recorte em tamanho grande no fundo escuro. Descartar foto pequena (<700 px), com marca d'água ou versão errada (ex.: Angels' Share "On the Rocks").
  - No slide destaque (100%), o personagem de terno, bonito, em foto oficial de divulgação. Nada de foto de sósia gerada por IA.
- 1º projeto: `carrosseis/harvey-chance-de-ser-elogiado/`, com as listas de perfumes que ela definiu dentro do carrossel.json.

**Como buscar imagens (sem Unsplash, e o Playwright MCP às vezes está preso em outra sessão):**
- Chrome headless via a lib playwright em `~/.npm/_npx/9833c18b2d85bc59/node_modules/playwright`, buscando no Bing Imagens (atributo `m` de `a.iusc` → murl/turl). Abrir um contexto novo por busca, senão volta resultado errado.
- Folha de contato em HTML e screenshot pra escolher (o Python não tem PIL).
- **Foto de perfil em alta (1080 px):** abrir o perfil no headless e capturar a maior URL `t51.82787-19` da rede. A API web_profile_info não funciona. Desde 16/11 a foto é ela segurando o Sospiro verde, e o `carrossel-tweet/avatar.png` já foi trocado por essa.
- **Prints do feed:** screenshot de `a[href*="/p/"], a[href*="/reel/"]` (as 3 primeiras = ordem da grade).
- Para ver post do Instagram com o navegador ocupado: copiar o perfil `~/Library/Caches/ms-playwright-mcp/mcp-chrome-01ba32b` (sem caches) pro scratchpad e abrir headless. O login vem junto.
- Frascos em fundo branco → `direcao-de-arte/ferramentas/recortar-fundo-branco.swift` + `aparar-recorte.swift`.

**Why:** ela quer variar os formatos de carrossel sem perder a identidade Petróleo & Âmbar.

**How to apply:**
- Referência com "porcentagem/nível" → usar esse molde.
- **Recorte de pessoa:** usar `direcao-de-arte/ferramentas/recortar-pessoa-suave.swift` (segmentação de pessoa .accurate + borda esfumada). Ela reprovou o recorte duro do recortar-pessoa.swift no rosto e no cabelo (slides 1 e 2). Em foto de fundo preto, o suave deixa sombra; aí o antigo serve.
- **Frasco escuro/redondo com reflexo** (ex.: Fakhar Black): o recortar-fundo-branco "mordeu" a parte de baixo, e o modo so-cor vaza o rótulo branco. Usar `direcao-de-arte/ferramentas/recortar-por-borda.swift` (preenche só o branco ligado à borda da imagem).
- **Personagem em foto de FUNDO PRETO:** NÃO recortar, porque o recorte come o topo do tupete e deixa um risco reto (ela reprovou no 100%). Usar a foto inteira com `"p_oval": true` (bordas esfumadas em oval) e, se precisar, pôr preto acima da cabeça com `sips -p`.
- **Rótulo cinza em frasco preto** (Armani Code Parfum): o filtro de brilho/contraste deixa o preto cinza e apaga o "A". Usar `direcao-de-arte/ferramentas/realcar-rotulo.swift` (curva que joga os cinzas pro branco) e pôr o frasco no espaço do centro embaixo (`esc` ~2). No recortar-por-borda, usar limiar 250 pra não comer o reflexo branco da lateral.
- **Frasco escuro de rótulo pequeno** (Hawas Black): `{"src":..., "brilho": 1.7, "esc": 1.06}` no JSON.
- **Nomes falados/ditados:** "Facar Black" = Lattafa **Fakhar Black**, que é diferente do Rasasi Hawas Black. Na dúvida entre nomes parecidos, confirmar com ela.
- Ultra Male é o JPG **azul**. Le Male Le Parfum é o **preto**.
- Ver [[carrossel-noir-foto-de-nota]], [[valota-instagram-direcao-de-arte]] e [[tipografia-posts-videos]].
