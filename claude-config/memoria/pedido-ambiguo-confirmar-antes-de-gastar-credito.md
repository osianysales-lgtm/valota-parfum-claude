---
name: pedido-ambiguo-confirmar-antes-de-gastar-credito
description: Pedido que dá pra ler de 2 jeitos = confirmar em 1 linha ANTES de gerar voz; nunca dividir em 2 vídeos sem ela pedir
metadata:
  node_type: memory
  type: feedback
  originSessionId: d68d2049-8c1a-4386-8a68-82c232db2bad
  modified: 2026-11-25T17:41:56.100Z
---

Em 25/11/2026 ela escreveu "fala sobre os perfumes que são inspirados… faz um falando sobre os perfumes e depois outro com o mesmo título falando sobre esses 3, na verdade coloca 5". Eu li como DOIS vídeos (5 grifes + 5 árabes) e gerei voz dos dois (1.199 + 1.211 créditos). Ela queria UM vídeo: os perfumes que mais atraem com a inspiração do lado ("não precisa ser todos árabes, escolhe aí"). Regravar a abertura custou mais 1.204. Reação: "gastando todos os meus créditos… por burrice sua", "em nenhum momento mandei criar dois vídeos de árabes e designer".

**Why:** crédito do ElevenLabs é dinheiro dela e acaba (já acabou em 21/11); interpretação errada vira gasto dobrado.

**How to apply:** quando a frase dela der pra ler de dois jeitos (1 ou 2 vídeos, trocar ou somar, qual perfume), mandar UMA linha de confirmação com a leitura escolhida ANTES de chamar tools/voz.js. Formato padrão de lista = 1 vídeo, perfume + card LEMBRA O ([[sempre-mostrar-inspirado]]). Nunca criar vídeo extra que ela não pediu. Avisar o custo junto ([[narracao-ritmo-uniforme]]).
