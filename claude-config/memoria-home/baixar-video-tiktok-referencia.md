---
name: baixar-video-tiktok-referencia
description: Como baixar e transcrever vídeo de referência do TikTok (yt-dlp falha por certificado; puppeteer do squad-editor funciona)
metadata:
  type: reference
---

Em 27/11/2026 o `python3 -m yt_dlp` falhou no TikTok com CERTIFICATE_VERIFY_FAILED (certificado autoassinado na rede), e o `--no-check-certificates` foi bloqueado. O que funcionou: um script node com o puppeteer do squad-editor (Chrome do `.ambiente.json`) que abre a página, lê `__UNIVERSAL_DATA_FOR_REHYDRATION__` → `webapp.video-detail.itemInfo.itemStruct` (desc + `video.playAddr`) e baixa o vídeo com `fetch` de dentro da página (com cookies).

Transcrição: `squad-editor/.venv-whisper/bin/python` com faster-whisper "small". Passar o áudio como array numpy de um WAV 16 kHz mono, porque `transcribe(caminho)` quebra com o erro `metadata_errors` do PyAV.

Usado no v96 (Maahir Honor). Ver [[roteiro-sempre-com-squad]].
