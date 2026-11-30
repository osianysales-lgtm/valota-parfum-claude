---
name: titulo-fixo-sempre-legivel
description: "Título/selo fixo no topo do vídeo tem que ser GRANDE e dentro da área visível (y ≥ 250), nunca pílula pequena em y 52"
metadata:
  node_type: memory
  type: feedback
  originSessionId: d68d2049-8c1a-4386-8a68-82c232db2bad
  modified: 2026-11-25T17:09:55.200Z
---

Em 25/11/2026, no v87 ("O cheiro que mais atrai as mulheres"), o selo fixo do topo (Montserrat Black 30 px, pílula amarela em y 52, herdado do molde v80/v81/v82) não dava pra ler no celular. Ela mandou print: "não dá para ler, isso nunca mais pode acontecer, os títulos precisam sempre serem vistos".

**Why:** em y < 240 a interface do Reels e o recorte 3:4 do feed cobrem o texto, e 30 px some no celular. Título que não se lê = vídeo sem contexto pra quem assiste no mudo.

**How to apply:**
- Selo/título fixo: 2 linhas, ~46 px (Montserrat Black), padding largo, começando em **y 250** (dentro da grade 3:4), numa camada fixa (#topo) que não encolhe com o palco.
- O conteúdo da cena desce por baixo dele: no motor do v82 isso é `D.ESC`/`D.TY` (palco encolhido 0,82 + desce 170 px na lista; 0,9 + 110 px no v87) e as fontes base sobem pra o efetivo continuar ≥ 28 px ([[legivel-no-celular]]).
- Conferir o quadro reduzido a ~360–390 px de largura antes de mandar. Vale também pros moldes antigos (v80/v81/v82 tinham o mesmo selo pequeno). Ver [[texto-tela-feed-e-fonte-referencia]] e [[gancho-escrito-fixo-na-tela]].
