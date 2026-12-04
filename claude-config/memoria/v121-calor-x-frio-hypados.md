---
name: v121-calor-x-frio-hypados
description: "03/12 v121 = repeteco do viral calor×frio (Dfwl1HEzmxH, 57,9 mil) com 8 hypados novos; cenário limpo no Gemini + frascos da biblioteca deslizando; molde reaproveitável"
metadata:
  type: project
---

Em 03/12/2026 ela mandou o viral calor × frio (Dfwl1HEzmxH, de 15/11, com 57,9 mil views e a música "Call Out My Name") e pediu outro igual: a mesma quantidade (4 duplas, 8 perfumes), mas com perfumes hypados que chamam atenção.

- O viral original era filmagem de verdade, com mãos empurrando os frascos e a cidade à noite.
- No v121:
  - O cenário é um quadro do viral limpo no Gemini, no navegador do Playwright e na conta dela ("tira mãos, frascos e textos, não muda nada"). Ficou em `cenario/gemini-mesa-vazia-768.png`.
  - Os frascos vêm da biblioteca e entram deslizando pelos lados em 0,42 s, com sombra e reflexo na mesa.
  - Cada dupla dura 2,25 s, e o vídeo tem 9 s. A câmera balança de leve e tem grão de filme.
  - Em cima de cada frasco ficam a temperatura, o nome e o "lembra o…".
- O resultado está em `squad-editor/output/v121-calor-x-frio-hypados/final/REELS v121 CALOR X FRIO HYPADOS sem som.mp4`. O molde é o `template.html` + `gerar.js` da pasta (`node gerar.js previa 1.2,3.5`).
- As duplas:
  - 30°C Turathi Blue (Tygar) × 0°C Liquid Brun (Althaïr)
  - 35°C CDN Sillage (Silver Mountain Water) × 12°C Odyssey White (Stronger With You)
  - 32°C Urban Elixir (Sauvage EDT) × 8°C Asad Elixir (Boss Bottled Absolu)
  - 28°C Khamrah Waha (Le Beau Le Parfum) × 6°C Intenso Fuego (MYSLF)
- Frascos da biblioteca com problema:
  - `hawas.png` tem a base serrilhada.
  - `hawas-elixir.png` (480 px) e `club-de-nuit-urban-man-elixir.png` (587 px) estão em resolução baixa.
  - `asad-elixir.png` tem um fio branco, e o defringe de 2 px resolveu. O consertado está só na pasta do v121.
- No Gemini também existe "Criar vídeo" (Veo), que não foi usado.
- **03/12, ajuste dela:** "os perfumes entrando de forma lenta igual ao vídeo + uma mão empurrando" e "sem gastar muitos tokens e que fique perfeito". Ficou assim:
  - A dupla inteira, com os textos, desliza 360 px das bordas pro centro durante os 2,25 s, freando com (1-p)^2,2. Os frascos param em CX 335/745.
  - Mão gerada 1x no Gemini sobre fundo verde, recortada com chroma.py e espelhada pro lado direito (`mao/mao-esquerda.png` e `mao/mao-direita.png`).
  - O dedo fica na frente, encostado na borda REAL do frasco a 38% da altura. Essa borda foi medida no alfa e está em `tmp/bordas.json`; sem isso ficava um vão.
  - A v1, que entrava rápido e sem mão, está em descartados/.
