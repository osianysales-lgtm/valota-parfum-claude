---
name: molde-torneio-chaveamento-mao
description: "Molde TORNEIO (v112, 01/12/2026): mata-mata de 16 perfumes, chaveamento Champions + mão REAL dela (TV verde) tirando o vencedor; moldes/torneio-chaveamento-mao"
metadata:
  type: project
---

Molde `squad-editor/moldes/torneio-chaveamento-mao/` (LEIA.md tem o fluxo completo). 1º uso: v112 (ref. @AZIZ DdJ_cAJBGs6).

Ela grava SÓ a mão: na frente da TV com tela verde, segurando o frasco pela tampa, por cima, e repete umas 5 vezes. O guia de gravação ficou em `output/ref-DdJ_cAJBGs6/guia-gravacao/`.

O render tem dois passes Daphne (A opaco com áudio, B --alpha) e a camada da mão gerada pelo make_mao.js; o ffmpeg junta os três.

**Why:** ela quer vídeo de campeonato que pareça real ("não estou tendo views com imagens infantis, sem ser reais"), sem aparecer.

**How to apply:**
- Antes de qualquer coisa, aprovar 5 quadros parados (quadros_aprovacao.html).
- Pronúncias: ver [[pronuncias-perfumes]].
- O rastreio do frasco é pela ponta dos dedos.
- Ver [[ref-torneio-aziz-DdJ_cAJBGs6]] e [[videos-diferentes-entre-si]].

**Recorte da mão v2 (01/12, ela reclamou "aparecendo o verde, amador"):** a TV joga verde na pele → chave = min(verde absoluto 35–130, verde relativo gn 0.22–0.50); frasco dela sai por inundação da região escura ligada ao corpo + "não-tom-de-pele" na área dele (nunca retângulo/linha reta); só a maior região ligada à mão; encolhe 1 px + média 5x5; despill g=min(g,(r+b)/2+4) SEM desmistura (dava contorno roxo). Conferir com zoom na pegada e na subida de cada take.
