---
name: anuncio-cliente-voz-masculina
description: Anúncios para clientes (ex. barco Hiperfort/Náutica & Negócios) podem usar voz masculina da biblioteca ElevenLabs via voz_masculina.js; modelo HyperFrames em output/v10-barco-hiperfort
metadata:
  type: project
---

Em 09/11/2026 a Osiany pediu um vídeo de venda para um cliente que não é a Valota: a Náutica & Negócios, de Fátima do Sul - MS, vendendo o barco semi-chato Hiperfort de 5 a 6 m a partir de R$ 8.990. Ela pediu "voz masculina, não precisa usar minha voz", sem avatar, motion design, SFX e nada cômico.

**Exceção à [[video-squad-voice-sfx]]:** quando ela pedir voz masculina, use `output/v10-barco-hiperfort/voz_masculina.js --voz <id>`. Ele chama o ElevenLabs direto e grava no mesmo formato do `tools/voz.js`. Vozes da biblioteca compartilhada funcionam sem adicionar à conta. Usei a do Leonardo Hamaral (UaeEQHfiDI8l58WWXiwS, varejo, PT-BR) na velocidade 1.05. Testes da Diego Announcer e da Gabriel Ad ficaram em `testes_voz/`.

**Modelo:** o `gen.js` do v10 tem 8 cenas e faz o flood revelar a cena inteira (`#k-all`), não só o fundo. Também tem a contagem do preço, ondas SVG em loop, barco recortado "flutuando" com a onda da frente escondendo o casco cortado, cards de vidro, pôr do sol, urgência laranja, CTA do WhatsApp com os dígitos sincronizados com a fala e assinatura com a logo. SFX novos na biblioteca: agua_splash, motor_popa, agua_ondas, relogio_tique. Trilha nova: trilhas/trilha_aventura_rio.mp3.

**How to apply:** para outros anúncios de produto/cliente, copie e adapte o gen.js do v10. Ver também [[hyperframes-videos]] e [[video-formato-avatar-heygen]].

**2º vídeo, 09/11/2026:** `output/v11-conjunto-loja/`, sobre o conjunto completo, sem preço, com chamada para ir até a loja. É do mesmo cliente, que na verdade se chama **MV** Náutica & Negócios (logo branca em v11/fonte/logo_branca.png).
- A estrutura é: abertura em motion com narração, depois o vídeo gravado pelo cliente (marco1.mp4, com a fala original do vendedor e legendas), e por fim o fechamento em motion com o CTA do WhatsApp.
- No fim do vídeo há um quadro congelado da placa da loja, que vira fundo com zoom e blur.
- Lição: o botão do WhatsApp deve ser #128C4A com texto branco. O verde #25D366 com branco não passa no contraste.
