---
name: narracao-ronco-e-efeitos-abaixo-da-voz
description: 01/12 v113: "barulho de avião no fundo" = ronco ~91 Hz da voz clonada ElevenLabs; e "efeitos mais altos que minha voz" — limpar a narração e deixar todo SFX ≥12 dB abaixo da voz em TODO vídeo narrado
metadata:
  type: feedback
---

Em 01/12/2026, no v113 (Maison Asrar), ela disse que o vídeo tinha "barulho de avião no fundo, não parece que minha voz está limpa" e que "os efeitos sonoros estão mais altos que minha voz".

Medição:
- A voz clonada ("Osiany Sales v2", ElevenLabs) vem com um ronco constante de cerca de 91 Hz, a −30 dB, com 97% da energia entre 80 e 200 Hz.
- O whoosh ficava 6 dB ACIMA da voz. O "suspense_dun", o riser e o "plim" ficavam de 1 a 3 dB acima.

**Why:** ela percebe o ronco no celular e acha que a voz dela está suja. Efeito por cima da fala atrapalha entender.

**How to apply:** em TODA narração nova, antes do render:
- Na `narracao_175.wav`, aplicar `bandreject=f=91:width_type=h:w=30,highpass=f=125:poles=2,highpass=f=125:poles=2,acrossover=split=1200[lo][hi];[lo]afftdn=nr=12:nf=-50:tn=1[l];[hi]afftdn=nr=6:nf=-60[h];[l][h]amix=inputs=2:normalize=0` e salvar como `narracao_175_limpa.wav`. O ruído puro cai de −30 para −52 dB, e as faixas da voz e o "s" ficam iguais. O ronco é de ~91 Hz e a voz dela fica acima de 150 Hz.
- Medir o pico de cada SFX (janela de 100 ms × volume) contra a mediana da voz e baixar o volume até ficar ≤ −12 dB da voz.
- Os scripts usados estão no histórico do v113. Os arquivos ficam como `audio_map_175_limpo.json` em output/v113* e output/v113b*.
- Ver [[video-ruido-e-legenda-sem-cortar-palavra]] (aquele é o ruído do quarto, em vídeo gravado).
