---
name: cliente-barcos-mj-nautica
description: "Cliente de barcos MV Náutica & Negócios (é MV, NÃO MJ; Fátima do Sul-MS): barco chegando em PNG recortado, cenário realista, sem cara de IA; logo dele no final; sem preço"
metadata:
  type: feedback
---

Cliente de barcos da Osiany: **MV Náutica & Negócios** (Fátima do Sul - MS, WhatsApp (67) 99923-3636). Em 02/12/2026 eu li "MJ" na arte e ela corrigiu: "é MV não MJ". Na voz: "Eme Vê". Logo oficial branca: `squad-editor/output/cliente-mj-nautica-conjunto/v3/logo_mv_branco.png` (ela mandou "mv branco.png").

Histórico do vídeo do conjunto completo (barco Hiperfort + motor Mercury 15 + carreta):
- v1 (flyer como card com zoom) → "horrível". Ela quer o barco CHEGANDO, em PNG, nada da foto dela como card.
- v2 (palco escuro, raios e partículas, rodas girando) → "rodas recortadas ruins", "muita cara de IA".
- v3: cenário realista (céu com nuvens, mata no horizonte, rio com ondulação, rampa molhada), granulado fino, flare sutil, poeira e tremida na freada, textos subindo suave, logo com revelação e brilho.

**Why:** ela quer peça de cliente com cara de comercial de verdade, não template de IA.

**How to apply:**
- Hiperfort não tem PNG na internet: recortar o produto da foto ORIGINAL com `tools/recorte.js` (BiRefNet). Nunca recortar de versão com inpaint, que estraga as rodas.
- Nada de raios girando, partículas flutuando ou rodas girando por recorte.
- Sem preço. CTA = loja + WhatsApp.
- Voz masculina Felipe Leão (ZgmYvdcrNoefQ4HErYZN); velocidade calculada pra ~8 sílabas/s (deu 1,6x e 1,53x).
- Molde: `v3/render_v3.py` (tempos puxados das palavras) + `v3/mixar_v3.py`.
- Ver [[frasco-buscar-png-pronto]] e [[video-com-fala-legenda-obrigatoria]].

**02/12, v3 → v4:** ela reclamou: "a roda ainda está saindo recortada, não prestou atenção? não me manda um vídeo sem estar tudo ok".
- O recorte da foto original ainda tinha uma "mordida" no pneu traseiro, onde a caixa do flyer cobria.
- Consertei com `v3/consertar_rodas.py`: uma elipse ajustada às bordas reais e a textura do próprio pneu girada ao longo da curva.
- No zoom, o cenário não acompanhava a câmera e as rodas flutuavam sobre a água. Agora ele amplia junto.

**Regra:** antes de mandar, conferir NO VÍDEO FINAL, ampliado, cada parte recortada (rodas, bordas) em todos os planos (aberto, zooms, freada, saída), igual ao José com frasco. Só manda com tudo certo.
