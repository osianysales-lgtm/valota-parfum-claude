---
name: legivel-no-celular
description: "25/11: TODO vídeo tem legenda E todo texto da tela tem que ser lido no celular; nada abaixo de ~28 px em 1080 de largura (rótulo de nota, marca, chip); conferir num quadro reduzido a tamanho de celular antes de mandar"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0d49717b-2edf-40ea-beb1-be408cbbebaa
  modified: 2026-11-25T10:33:16.946Z
---

Em 25/11/2026, no v86 ("4 importados que mereciam mais hype"), ela pediu: "tudo precisa ter legenda, e todo vídeo que você criar tem que pensar se as pessoas que estão no celular vão conseguir ler".

**Why:** a maioria assiste no celular (e no mudo, ver [[video-com-fala-legenda-obrigatoria]]). Texto que fica bonito na tela de 1080 vira um risco ilegível num celular de ~390 pt de largura. No template do v81/v82 os rótulos das notas tinham 21 px, a marca do card de comparação tinha 20 px e o chip tinha 23 px, tudo pequeno demais.

**How to apply:**
- Legenda sincronizada do começo ao fim, sempre.
- Em vídeo de 1080×1920: texto corrido ≥ 40 px, rótulos (nota, marca, chip, selo) ≥ 28 px em fonte grossa (Montserrat 800–900). Nada abaixo de 28 px.
- Contraste forte: no creme, texto Petróleo Noite; no petróleo, creme. Nada fino nem claro sobre claro.
- Antes de mandar o storyboard, reduzir 1 quadro de cada cena pra ~390 px de largura e ler. Se tiver que forçar a vista, aumentar.
- Vale também pra capa, carrossel e estático. Ver [[video-narracao-fundo-creme]] e [[tipografia-posts-videos]].

**01/12/2026 (carrossel notas parte 2, sobre foto de fruta):** ela achou "não dá pra ler direito, principalmente as letras brancas". Tinha topo com 21 px, marca com 14 px e título branco só com sombra em cima da foto. Agora vale também pra CARROSSEL: texto ≥ 26–28 px e SEMPRE em placa escura firme (petróleo ~.90 + filete âmbar), nunca branco direto na foto. Testar reduzindo a 390 px antes de mandar. Molde: gerar_notas_frutas.py (o antigo ficou em gerar_notas_frutas.antes-legibilidade.py).

**02/12/2026 (carrossel "sentir antes × sem medo", capa):** o sobretítulo "11 ÁRABES FAMOSOS" em âmbar, 32 px, peso 700 e letras bem espaçadas, solto em cima do fundo com notas: ela disse "quase não dá pra ler, as letras precisam ficar bonitas e visíveis". **Rótulo fino espaçado colorido (estilo "lockup") só funciona em fundo liso;** sobre fundo de notas/foto ele vira faixa SÓLIDA (Amarelo Laudo com texto Petróleo Noite, Montserrat 900, ≥ 40 px, pouco espaçamento) + véu escuro atrás do bloco do título. Vale pra todo rótulo pequeno (LEMBRA O, POR QUÊ?): ≥ 30 px, peso 900, espaçamento ≤ 2 px.
