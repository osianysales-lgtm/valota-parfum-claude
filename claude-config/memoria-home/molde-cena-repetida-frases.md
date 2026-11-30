---
name: molde-cena-repetida-frases
description: "Molde v66 'Quero um perfume…': clipe de ~1 s repetido com frase trocando a cada corte, Montserrat ExtraBold branca com contorno preto grosso, SEM música"
metadata:
  node_type: memory
  type: project
  originSessionId: 12e5355e-e181-4b1e-9f0d-a909397c5d17
  modified: 2026-11-21T15:30:24.522Z
---

Em 21/11/2026 a Osiany pediu um vídeo no estilo do reel DefjNDYpi_S: uma cena curta (ela levando o frasco até a câmera) se repete, e a cada repetição só muda a frase ("Quero um perfume pra…"), com a piada na última ("…pra usar perfume..."). Não tem narração nem avatar. No fim entra um clipe extra (o cachorro Snow, que aparece no fundo do vídeo dela) com legenda engraçada e de conscientização + emoji 🤭.

Molde: `squad-editor/moldes/cena-repetida-frases/gen.js` + `config-exemplo-v66.json`. A fonte fica na pasta do molde. O texto é branco, sem caixa, em 2 linhas, e toda frase termina em "...". Na cena ele fica a **60% da altura**; no clipe final, a ~15%. Cada repetição dura 1,0 s.

**Why:** ela corrigiu no meio do pedido: "a música não precisa colocar, a gente vai pôr no próprio Instagram". O emoji foi pedido explicitamente, e isso vale como exceção à regra de vídeo sem emojis ([[video-estilo-limpo-formal]]).

**How to apply:** nesse formato, entregar com faixa de áudio muda (sem música, sem SFX). Para usar o molde, rodar `node moldes/cena-repetida-frases/gen.js output/vN/config.json`, sem espelhar o vídeo ([[video-sem-espelhar]]). Como a blusa dela é clara, conferir o contraste do texto em zoom.

Correção de 21/11/2026, depois de várias rodadas: ela reprovou a serifada da inspiração (Instrument Serif), primeiro fina, depois engrossada. A decisão final foi dela: **"a fonte é Montserrat Extra Bold. A cor é branca. Contorno preto, relativamente grosso."** Ficou aprovado assim: Montserrat-ExtraBold 64 px, contorno preto de 5 px de cada lado e o texto a 60% da altura. A 71% ficava baixo demais, perto da UI do Instagram, e ela pediu: "sobe mais a letra… quero que fique legível". Ela também pediu frase curta: "que chegou ficou muito grande".

**How to apply (fonte):** mesmo quando a inspiração usa outra fonte, a legenda desse formato sai em Montserrat ExtraBold com contorno preto. Ver [[tipografia-posts-videos]].
