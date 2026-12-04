---
name: elevenlabs-historico-recupera-voz
description: Voz/narração perdida (pasta apagada) se recupera de graça no histórico da ElevenLabs, com tempos idênticos — nunca regerar gastando crédito
metadata:
  type: reference
---

Se o MP3 de uma narração já aprovada sumir (ex.: a perda da pasta em 01/12, ver [[nunca-apagar-nada]]), baixar do histórico da ElevenLabs: `GET /v1/history?page_size=40` (achar pelo começo do texto) → `GET /v1/history/<id>/audio`, com a chave do .env.local. Não gasta crédito. Salvar como `narracao_1x.mp3`; o `narracao_1x_palavras.json` antigo continua valendo (no v113 o palavras_1x.json saiu byte a byte igual).

**How to apply:** antes de rodar voz.js de novo num vídeo que já teve voz aprovada, olhar o histórico primeiro. Ver [[pedido-ambiguo-confirmar-antes-de-gastar-credito]].
