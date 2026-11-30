---
name: voz-sempre-padrao
description: "Narração SEMPRE pelo tools/voz.js padrão (Osiany Sales v2, ajustes do config, texto inteiro numa chamada); voz que sair com entonação errada é apagada sem backup"
metadata:
  type: feedback
---

A voz de todos os vídeos é a ElevenLabs "Osiany Sales v2" (LajrwgPkHCxzLCvnEwi7), gerada com `node tools/voz.js` do squad-editor: texto inteiro numa chamada, ajustes de `config/elevenlabs.json` (stability 0,5, similarity 0,92, speed 0,95). Nunca mudar os ajustes, nunca gerar em blocos e nunca usar outra voz.

**Why:** em 16/11/2026 (v47, 5 tipos), uma regeração saiu com entonação diferente, mesmo com o ID certo, e ela disse: "essa não é minha voz". Tentei de novo em blocos, com stability 0,65, e ela reprovou: "entonação toda errada… pesquise a minha voz de sempre… retire que não quero backup disso".

**How to apply:** se uma geração sair estranha, apagar o áudio e TODO vídeo feito com ele, sem backup, e gerar de novo pelo voz.js padrão. Evitar "..." e "?" no meio do roteiro_voz, porque mudam a entonação. Quando ela reclamar de pausa, tirar a pausa (o pausa.py insere pausas de propósito). Ver [[video-avatar-formato]].

Atualização em 27/11/2026 (v97): a voz saiu "estranha" porque cortei as pausas com o `cortar_pausas.py` antigo, que come o começo das palavras. Cortar SEMPRE com `moldes/narracao-tipos-petroleo/cortar_pausas_energia.py`. Preço falado vai por extenso com hífen no roteiro_voz. Antes de mandar, transcrever com o Whisper medium (1x e 1,75x) e conferir cada nome e cada preço. Ela disse: "não posso ficar reparando cada detalhe".

Atualização em 29/11/2026 (v105): ela reclamou que no final "parece que ainda vou falar". A última palavra ("todas") terminava SUBINDO, de ~182 pra ~193 Hz, enquanto no v48 o final desce, de ~165 pra ~151 Hz.
- **Correção:** gerar a voz inteira de novo (mesmo texto, voz.js padrão) até sair uma tomada em que o final desce. Das 2 tomadas novas, as 2 desceram.
- **How to apply:** antes de mandar a voz, medir o F0 dos últimos ~2 s com `scratchpad/scripts/f0.py` (autocorrelação em numpy, roda no venv do whisper). Se o final subir, gerar de novo antes de mandar pra ela.
