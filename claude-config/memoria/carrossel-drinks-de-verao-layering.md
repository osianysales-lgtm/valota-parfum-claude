---
name: carrossel-drinks-de-verao-layering
description: "25/11 carrossel layering de verão = conceito BAR DE LAYERING (cardápio de drinks), petróleo, 3 capas A/B/C; pasta, perfumes e lições de recorte (BiRefNet + máscara geométrica pra vidro)"
metadata:
  type: project
---

Em 25/11/2026 ela pediu indicações de layering pro verão e escolheu o formato carrossel. Pasta: `squads/@valotaparfum/carrossel-lista/carrosseis/2026-11-25-layering-verao/` (`node gerar.js` → `saida/01–07.png`; `node gerar.js capas` → `saida/capa-A/B/C.png`).

O conceito é o **BAR DE LAYERING**: a moldura de cardápio âmbar no petróleo, porque o último post do feed era o creme "Presente de Natal". Cada dupla vira um drink: Nº, nome, frase leiga, SABOR com bolinhas da família, selos "1º · O FRESCO" (menta) e "2º · O QUE SEGURA" (âmbar), e LEMBRA O. A lâmina 02 é o cardápio com a regra da casa, e a 07 é a de SEGUIR.

Os drinks são:
- Mergulho de manhã: 9am Dive + CDN Milestone (lembra o Millésime Impérial).
- Noite quente: Fakhar Black (lembra o Y EDP) + Mandarin Sky (lembra o Scandal Pour Homme).
- Drink de praia: 9am Dive + Yara Tous.
- Rosé gelado: Mayar (lembra o Angel Nova, 3 fontes) + CDN Woman (lembra o Coco Mademoiselle).

O 9am Dive e o Yara Tous não têm inspirado confirmado. Ela foi avisada.

**Recorte (o José reprovou 3 rodadas):** o recorte por fundo branco come as laterais de vidro claro (9am) e picota o aro de brilho (Yara Tous). O BiRefNet (`squad-editor/tools/recorte.js`) é melhor, mas abre buraco no brilho do cromo (preencher a linha entre o 1º e o último pixel opaco) e apaga a parede de vidro grosso (CDN Woman: máscara geométrica + alfa de vidro 0,96–1; alfa 0,72 = "vidro encardido"). Halo creme na alça do Mandarin Sky: pintar de 245,163,68 os pixels claros da região da alça. As ferramentas (defringe, alisar, espelhar, cdnw_geom, consertos, grade) estão em `ferramentas/` da pasta. Os originais do v80 foram apagados e trazidos de volta pelo git (commit d6c65bc).

**Capas (25/11):** na v1 ela pediu "melhore nas capas" e depois "melhore ainda mais". O que subiu o nível:
- foto de praia no pôr do sol bem apagada, só na capa, com brilho âmbar no horizonte;
- luz de estúdio e luz de contorno atrás de cada frasco (`frascoL`);
- gelo, hortelã, limão e coco na base;
- lockup fino entre filetes;
- sem clip-art.

Ela gostou da A (cardápio) e da C (neon) e pediu "uma mistura das duas". Entre a D (só "DE VERÃO" em neon) e a E (placa neon inteira dentro da moldura de cardápio), **ESCOLHEU A E** ("vai nessa"), que está no 01.png.

Lições:
- Neon em tubo com `-webkit-text-stroke` na Montserrat VARIÁVEL deixa riscos dentro das letras. Usar a Montserrat-ExtraBold ESTÁTICA (`fontes/`).
- Cubo de gelo com a base esfumada parece "cortado": fechar a base espelhando a quina de cima.
- Ingrediente não pode tapar nome de rótulo nem encostar na moldura. Ver [[jose-inspetor-frascos]], [[recorte-frasco-perfeito]], [[perfumes-que-ela-ja-falou-mal]].
