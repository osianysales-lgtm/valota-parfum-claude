---
name: molde-melhor-dos-3-mao-mesa
description: "Molde O MELHOR DOS 3 · SURREAL · BOM (v49, 17/11/2026): mão real colocando frascos na mesa, sem música, final com card do perfil; imagens de IA ela gera no Gemini"
metadata:
  node_type: memory
  type: project
  originSessionId: d115cd16-d93d-434b-b0c1-581e97077c4d
  modified: 2026-11-17T04:22:15.204Z
---

Em 17/11/2026 a Osiany pediu um vídeo "igualzinho" ao `Downloads/inspiracao.mp4`: 5 trios, uma mão coloca um frasco por vez numa mesa (BOM à direita → SURREAL no meio → O MELHOR DOS 3 à esquerda), com os mesmos 15 perfumes. **Sem música**, porque ela coloca a música no Instagram (o render sai sem trilha de áudio).

- Molde: `squad-editor/moldes/melhor-dos-3-mao-mesa/` (gen.py + template.html).
- 1º vídeo: `output/v49-melhor-dos-3-mao-mesa/REELS VALOTA PARFUM O MELHOR DOS 3 MAO NA MESA.mp4`.
- A mão é `mao/mao_final.png`: imagem gerada no Gemini de uma mão sobre um bloco verde, recortada com ffmpeg geq (alfa = verde − max(r,b)). O braço foi alongado com espelhamento da textura e escurecido à esquerda.
- O cenário (`mao/cenario_mesa.jpg`) também foi gerado por ela: mesa escura + parede azul-acinzentada.
- Final: pergunta + card do perfil (avatar do carrossel-tweet, @valotaparfum, Valota Parfum, botão Seguir → Seguindo, **sem número de seguidores**) + chamada pro link da bio.

**Why:** gastar créditos da HeyGen precisa da autorização dela, e ela prefere gerar as imagens de IA no próprio Nano Banana (Gemini).

**How to apply:**
- Quando precisar de imagem gerada por IA, mandar o prompt pronto (em inglês) na resposta final, com o nome do arquivo e a pasta onde salvar.
- Texto entre chamadas de ferramenta ela não vê ("cadê o prompt"): o prompt tem que ir na resposta final.
- Ver [[video-estilo-limpo-formal]] (sem emojis: os títulos ficam sem os emojis do original) e [[moldes-video-pasta-propria]].

Atualização em 17/11/2026 (v2, entregue; falta o ok dela):
- Ela reprovou o braço de perfil "esticado lá do outro lado" (não parece natural). Agora a mão é em **primeira pessoa**: o braço vem de baixo e segura o frasco por trás (`mao/mao_pov_final.png`, gerada no Gemini). O frasco vem de baixo, um pouco maior, e pousa na mesa. O braço escurece e some na sombra da frente da mesa.
- Fundo: parede **azul petróleo** (`mao/cenario_petroleo.jpg`). A parede foi recolorida com máscara pela borda da mesa; a madeira ficou original.
- CTA: "ME SEGUE E CLICA NO LINK DA BIO". Ela achou que "me siga e clique" não combina, e "me segue e clique" mistura tu/você. Usar o informal coerente.
- Arquivo: `REELS VALOTA PARFUM O MELHOR DOS 3 MAO NA MESA v2.mp4`.
- v3 (17/11, ela pediu "bem real, como se fosse um humano usando"): ela escolheu melhorar sem gravar. Entraram: câmera com tremor leve (#cam), mão com luz da cena (brightness .8, sepia .1), borrão de movimento pela velocidade, sombra da mão na mesa, tempo/posição levemente diferentes por frasco, e granulado no pós (ffmpeg noise c0s=7, maxrate 12M). Arquivo: `... MAO NA MESA v3.mp4`. Se ela gravar a própria mão (fundo e caixa verdes), trocar a imagem parada pelo vídeo dela.
- 17/11/2026: o molde `arabe-x-grife-mao-mesa` (v50) tinha nascido com "ME SIGA E CLIQUE" e ela pediu de novo a troca. Todo CTA novo já sai "ME SEGUE E CLICA NO LINK DA BIO".
