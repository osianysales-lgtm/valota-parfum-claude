---
name: gravado-comeca-falando-sem-estalo
description: "Vídeo gravado: cada trecho começa NA 1ª sílaba (sem estalo/barulho de boca antes) e o fim corta antes da mão descer pra parar a câmera"
metadata:
  type: feedback
---

No vídeo gravado dela, o vídeo e cada trecho depois de um corte começam exatamente na primeira sílaba da fala. Ela faz um estalo ou barulho com a boca antes de falar, e isso tem que sair. O fim corta antes do primeiro movimento de ir parar a câmera, mesmo que pequeno (mão descendo, inclinar o corpo).

**Why:** em 30/11/2026, no v108, eu comecei os trechos 0,1–0,3 s antes da fala (cortando pelas pausas do whisper) e terminei em 34,2 s. Ela reclamou: "quando voltar os vídeos, eu faço um barulho com a boca, já começa comigo falando… e também tira eu indo parar a câmera… faz tudo que mandei".

**How to apply:**
- Medir o volume em blocos de 10 ms. O trecho começa uns 30 ms antes de passar de ~-35 dB. Estalos curtos de -40 a -30 dB antes disso ficam de fora.
- No fim, olhar uma folha a 10 fps dos últimos 2 s e cortar no último quadro parado, antes da mão começar a descer.
- Conferir os primeiros 0,3 s do base: tem que estar em volume de fala desde t=0.
- Ver [[molde-famoso-x-melhor]] e [[video-nao-cortar-cheirando-perfume]].
