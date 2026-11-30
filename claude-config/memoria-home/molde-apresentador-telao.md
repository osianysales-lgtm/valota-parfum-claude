---
name: molde-apresentador-telao
description: "Formato novo de avatar aprovado em 21/11/2026: Osiany no canto de baixo, na frente de um telão que mostra só imagem real (prints das pesquisas, fotos oficiais, fotos reais das notas)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fe5f8568-2023-400e-9140-3c9e6a3ae525
  modified: 2026-11-21T18:14:34.444Z
---

Formato **apresentador de telão** (aprovado pela Osiany em 21/11/2026, vídeo do Stronger With You Extremely):
- avatar osianyreal recortado no canto de baixo à esquerda (~700 px de altura), com o cabelo passando um pouco na frente da borda do telão;
- telão grande (980×900) com moldura fina âmbar, mostrando **só imagem real**: print do site oficial, print do site de pesquisa com marcação amarela + "lupa" ampliada, fotos oficiais da marca e fotos reais (Commons) das notas;
- fonte pequena embaixo do telão ("PRINT · ARMANI.COM · data");
- título Gotham Black em cima, legenda falada à direita do avatar, selo "VALOTA PARFUM · LANÇAMENTOS".

**Why:** ela pediu "nada infantilizado, tudo imagem real, mostrando pesquisas mesmo". Também reprovou o pedaço de cadeira branca no recorte: "corta certinha sem apagar ombro e cabelo".

**1º vídeo (21/11/2026):** v68 Stronger With You Extremely, 56,7 s, −14 LUFS, HeyGen ~29 créditos. O molde completo está em `squad-editor/moldes/apresentador-telao/`: LEIA.md, gen.py, template.html e mascaras_avatar.swift (recorte quadro a quadro + polígonos da cadeira dos dois lados → avatar_175.webm com alfa). No meio do processo ela reprovou a foto do maracujá ("ficou feio"). Para foto de nota, escolher a mais bonita e editorial (Commons "Passion Fruit Breakfast"), não só a mais "correta".

**How to apply:**
- Prévia e material ficam em `squad-editor/output/previa-apresentador-telao/` (previa.html, render_previa.js e limpar_cadeira.js em fontes-material/).
- A cadeira branca do avatar osianyreal sai com uma máscara desenhada à mão (polígonos em limpar_cadeira.js) + corte do alpha abaixo de 150. Conferir em zoom.
- Prints: puppeteer em 1280×900 @2x.
- Copy: [[roteiro-sempre-com-squad]]; com o ritmo atual do avatar, ~250 palavras ≈ 50 s.
- Ver [[video-avatar-formato]], [[video-estilo-limpo-formal]] e [[arte-revisar-antes-de-entregar]].
