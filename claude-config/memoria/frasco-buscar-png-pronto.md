---
name: frasco-buscar-png-pronto
description: "02/12 sugestão dela pra gastar menos: buscar o frasco já em PNG sem fundo antes de recortar; reaproveitar frasco já baixado nas pastas"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9d869bdd-091b-4675-9a0b-b0b6efbe9059
  modified: 2026-12-02T17:39:29.225Z
---

Em 02/12/2026 ela reclamou do gasto de tokens e sugeriu: "ao invés de recortar, quando for buscar já busca por uma imagem em png, assim não gasta tempo recortando".

Ordem para conseguir um frasco:
1. Procurar primeiro em `~/Downloads/ClaudCode/biblioteca-frascos/` (criada em 02/12, 74 frascos recortados, um por perfume, nome-do-perfume.png; `indice.csv` diz de onde veio cada um). Ela vai limpar a pasta output/ sozinha, então NÃO contar com frasco dentro de output/ ou carrosseis/.
2. Se não existir, buscar já como PNG sem fundo, com termos como "<nome> png transparente" ou "<nome> png", em sites de PNG e lojas.
3. Conferir se a transparência é de verdade, olhando o canal alfa (muito "PNG" da internet vem com o xadrez desenhado na imagem ou com fundo branco). Só se não tiver PNG bom, aí sim recortar ([[recorte-frasco-perfeito]]).

**Why:** cada vídeo novo estava pesquisando, baixando e recortando frasco do zero (127 pesquisas na internet em 02/12, contra ~45 por dia antes), e isso gasta muito token e tempo.

**How to apply:** todo frasco novo aprovado pelo José é COPIADO pra biblioteca-frascos/ (nome-do-perfume.png + linha no indice.csv), sem sobrescrever o que já existe.  em toda peça com frasco. O PNG pronto continua passando pelo José ([[jose-inspetor-frascos]]) antes de ir pra ela: a regra de frasco perfeito não muda, só o caminho fica mais curto.

**03/12/2026, reforço dela ("lembra: se não conseguir recortar, busca o PNG"):** no carrossel do calor, o Club de Nuit Iconic recortado por mim saiu errado duas vezes (o da biblioteca vinha pixelado, e o meu recorte deixou vãos na tampa). Ela mesma mandou o PNG certo e pediu pra guardar nos recortados. **Regra:** se o recorte não ficar perfeito na 1ª tentativa, NÃO insistir em recortar de novo. Vou direto buscar um PNG pronto (passo 2). Esse PNG dela é hoje o `biblioteca-frascos/club-de-nuit-iconic.png`, e o antigo ficou como `club-de-nuit-iconic-antigo.png`.
