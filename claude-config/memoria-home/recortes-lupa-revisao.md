---
name: recortes-lupa-revisao
description: "Todo frasco recortado e toda foto passam pela Lupa (revisora do squad-editor) antes do vídeo: fonte oficial em alta, recorte_fino.py, checklist em zoom; NUNCA crédito escrito em cima da foto"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b03febd3-c467-424b-bbeb-c320657bdcb8
  modified: 2026-11-28T22:04:53.360Z
---

Em 28/11/2026, no v101/v102 (perfume de cada signo), ela reprovou: "você recortou as fotos igual teu rabo, melhore os recortes… as fotos estão com um link escrito nela, tira isso… coloca uma foto melhor do casal… cadê a pessoa que verifica os recortes". Os problemas eram halo branco em vidro e cromado, borda serrilhada, tampa mordida, foto pequena da Fragrantica, o crédito "FOTO: … CC BY-SA" escrito sobre a foto e um casal de costas.

**Why:** ela vê tudo no celular, em tela cheia. Recorte ruim e texto de licença deixam o vídeo com cara de amador, e ninguém revisava isso.

**How to apply:**
- Seguir `squad-editor/agents/lupa.agent.md` (já registrado no squad.yaml).
- Fonte oficial primeiro: lojas Shopify das marcas (`/search/suggest.json` e `/products/<handle>.json`). Ela também pode mandar a foto pelo chat: pegar da área de transferência com osascript `«class PNGf»` e tirar o link original do HTML.
- Recortar com `recortar-objeto.swift` + `tools/recorte_fino.py` (opção `simetrico`) + `aparar-recorte.swift`.
- Conferir no fundo petróleo a 900 px e em zoom 2× antes de mostrar qualquer coisa.
- Crédito só em `CREDITOS-FOTOS.txt`. Preferir foto CC0 (Openverse → StockSnap ou Rawpixel), com gente bonita e de frente.

Ver [[arte-revisar-antes-de-entregar]], [[serie-perfume-por-signo]] e [[carrossel-chance-elogiado]].

Atualização em 29/11/2026 (v105): ela reprovou o recorte do Liquid Brun ("está recortado errado"), que vinha do banco do v104, com halo branco na tampa e na base.
- **Refeito:** foto oficial da frenchavenue.com (Shopify, `/products/liquid-brun.json`, 1334×2000, fundo branco), recortada com o recorte_fino **SEM `simetrico`**. Com `simetrico`, o defeito da máscara de um lado foi espelhado pro outro e a faixa branca na tampa continuou.
- **How to apply:**
  - Se aparecer halo nos dois lados da tampa, testar sem `simetrico` antes de usar o encolher-borda.
  - Frasco vindo de banco antigo também passa pela Lupa de novo.
