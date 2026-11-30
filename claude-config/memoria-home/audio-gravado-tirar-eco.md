---
name: audio-gravado-tirar-eco
description: "Áudio de vídeo gravado (quarto dela tem eco): sempre passar limpar_audio.sh (ruído por perfil + eco por expansor + EQ) antes de montar"
metadata:
  type: feedback
---

O quarto onde ela grava tem eco. Em 30/11/2026, no v108, ela pediu: "consegue tirar um pouco do eco do fundo, melhora o audio, tira os ruidos". Só a cadeia antiga (afftdn leve) não bastava.

**Why:** o eco deixa a voz com cara de amadora. Rodar programa baixado (DeepFilterNet) foi bloqueado pela permissão, então a solução ficou só no ffmpeg.

**How to apply:**
- Rodar `squad-editor/moldes/gravado-famoso-x-melhor/limpar_audio.sh <video> audio/limpo.wav <silêncio_ini> <silêncio_fim>` no áudio inteiro. O silêncio tem que ser um trecho em que ela está parada e calada, pra servir de perfil do ruído.
- Ligar no pares.json com `"audio": "audio/limpo.wav"`.
- Resultado no v108: o eco depois da palavra caiu ~20 dB, o ruído ~22 dB, e nenhuma palavra se perdeu.
- A versão mais forte (threshold 0.028, ratio 6) come sílaba ("Esse é mais famoso", sem o "o"). Sempre retranscrever pra conferir.
- Ver [[gravado-comeca-falando-sem-estalo]] e [[molde-famoso-x-melhor]].
