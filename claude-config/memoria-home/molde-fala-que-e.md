---
name: molde-fala-que-e
description: "Molde FALA QUE É petróleo (v99, 28/11/2026): 'não fala que é o árabe, fala que é a grife', 3º perfume escondido até o nome; frascos da Fragrantica por curl"
metadata:
  node_type: memory
  type: project
  originSessionId: 4f5322fc-7cfe-458a-a6f1-46734db2b00e
  modified: 2026-11-28T21:14:00.634Z
---

Em 28/11/2026 ela mandou o reel DfInJb3gYZ_ ("nunca fale o nome desses perfumes": Shiyaaka Snow → Météore LV, Pacific Aura → Pacific Chill LV, Grow = "me segue") e pediu: igual, trocando o que ela já usou recentemente. Pacific Aura (v59, 19/11) e Pacific Chill (23/11) saíram, e entrou Art of Arabia I → Imagination. Ela escolheu a versão A do squad com "só muda algumas coisinhas": troquei só o que estava quase igual à fala da referência. Aprovou a voz com "manda bala".

Molde: `squad-editor/moldes/narracao-fala-que-e-petroleo/` (gen.py, template.html, LEIA.md). Vídeo: `output/v99-nunca-fale-o-nome/REELS v99 NUNCA FALE O NOME 175.mp4` (36,7 s).

**Why:** registrar o que funcionou pra buscar frasco e pra pronunciar marca, porque o Bing headless devolveu resultado aleatório e o curl na LV e nas lojas Shopify dá 403.

**How to apply:**
- Frasco: o curl direto na Fragrantica funciona (`https://fimgs.net/mdimg/perfume-thumbs/375x500.<ID>.2x.jpg`, ID tirado da URL que a WebSearch acha). Recortar com recortar-fundo-branco.swift; frasco branco vai com recortar-objeto.swift.
- Foto real: a API do Commons também funciona por curl.
- Pronúncia que deu certo no roteiro_voz: Xiyáca Snôu, Kadláj, Meteór, Luí Vitôn, Art óf Arábia Uãn, Latáfa, Imagineixon, Grôu, Frêntchi Évenu. "Frenx Ávenu" saiu "Frank Zaveno".
- Preço da LV em R$ não dá pra conferir (o site bloqueia). Não falar valor sem print dela.
- Ver [[molde-iceberg-narracao]], [[aprovar-voz-antes-do-video]] e [[voz-sempre-padrao]].
