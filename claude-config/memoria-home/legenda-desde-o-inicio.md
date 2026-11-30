---
name: legenda-desde-o-inicio
description: "Legenda de vídeo narrado começa no PRIMEIRO quadro, inclusive em cima da capa/gancho, nunca só depois do gancho"
metadata:
  type: feedback
---

A legenda tem que aparecer desde o primeiro quadro do vídeo, já em cima da capa e do gancho falado. Ela disse em 21/11/2026, no v67: "A legenda precisa começar no início, desde a primeira imagem… porque senão a pessoa pula o vídeo quem não escuta". Eu tinha escondido a legenda durante a capa, que ia de 0 a 8 s.

**Why:** muita gente assiste sem som. Sem legenda no gancho, essa pessoa não entende a fala e pula o vídeo.

**How to apply:**
- Em cima da capa/foto, a legenda vai numa caixinha escura opaca, só do tamanho do texto, com filete âmbar. No v67 foi `#leg.nacapa .cx`, rgba(4,12,14,.93). A legenda fica na mesma altura do resto do vídeo e entra sem fade enquanto dura a capa.
- Nas cenas de fundo escuro, ela segue discreta, sem caixa.
- O primeiro grupo da legenda começa em t=0.

Ver [[capa-legivel-no-feed]] e [[video-estilo-limpo-formal]].
